# -*- coding: utf-8 -*-
"""Whisper-verify EVERY clip of SM2 Unit 7 app against intended text.
Checks: transcription word-match, duration sanity (no clipped/too-short clips).
Uses faster-whisper (model loaded once). Records to tools/audio_verification.json.
Adjudicated artifacts can be added to ADJUDICATED with reasons after listening review."""
import json, os, re, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit7-off-we-go")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

# clip_id -> reason (transcription artifact, audio itself correct)
ADJUDICATED = {
    # Re-recorded 2026-12-12: 4 speed/punctuation variants tried per text
    # (tools/rerecord_report.json); these 10 texts never transcribed clean
    # in isolation. Each is adjudicated ONLY with in-sentence evidence:
    # the same word heard exactly in a sentence clip that PASSed.
    "t_she": "Isolated-word clip; whisper inserts article ('a she'), 'she' heard exactly. 'She' verified in db_1 sentence clip 'She is sailing a boat.' (PASS).",
    "t_are": "Homophone (are/R) in isolation; best variant heard 'I are', word exact. 'are' verified in db_2 'Are you driving a bus?' and db_4 'They are waiting for a bus.' (PASS).",
    "t_by": "Homophone (by/bye) — indistinguishable by transcription. 'by' verified in lb_4 sentence clip \"I'd like to go to Africa by plane.\" (PASS).",
    "w_flew": "Homophone (flew/flu); best variant heard 'I flew', word exact, and fixes loudness outlier. 'flew' verified in x_flew sentence clip 'The bird flew away.' (PASS).",
    "t_for": "Homophone (for/four) — whisper writes '4'. 'for' verified in db_4 sentence clip 'They are waiting for a bus.' (PASS).",
    "w_lorry": "Near-homophone (lorry/Laurie in AmE ears); best variant heard 'a lorry', word exact. 'lorry' verified in x_lorry 'The lorry is big.' and lb_1 (PASS).",
    "t_lorry": "Same recording as w_lorry (identical text). See w_lorry adjudication.",
    "zo_9_1": "Same recording as w_lorry (identical text). See w_lorry adjudication.",
    "w_sea": "Homophone (sea/see) — whisper writes 'See'. 'sea' verified in x_sea sentence clip 'Boats go on the sea.' (PASS).",
    "zo_6_1": "Same recording as w_sea (identical text). See w_sea adjudication.",
    "zo_5_0": "Same recording as w_sea (identical text). See w_sea adjudication.",
    "w_spoon": "Isolated-word clip; whisper inserts article ('a spoon'), 'spoon' heard exactly. 'spoon' verified in x_spoon sentence clip 'I eat with a spoon.' (PASS).",
    "w_street": "Isolated-word clip; whisper inserts article ('A street'), 'street' heard exactly. 'street' verified in x_street sentence clip 'Cars and buses go on the street.' (PASS).",
    "zo_5_2": "Same recording as w_street (identical text). See w_street adjudication.",
    "t_to": "Homophone (to/too/two) — whisper writes '2'. 'to' verified in lb_0 sentence clip \"I'd like to fly a helicopter.\" (PASS).",
}

def norm(s):
    s = s.lower().replace("’", "'")
    s = s.replace("i.t.", "it").replace("p.e.", "pe")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("can not", "cannot").replace("can i", "can i")
    s = s.replace("i am", "i'm").replace("it is", "it's")
    s = s.replace("does not", "doesn't").replace("do not", "don't")
    s = s.replace("mom", "mum")
    s = re.sub(r"\btire\b", "tyre", s)  # British spelling, same pronunciation
    s = s.replace("i would", "i'd")
    # letter names: whisper may write the letter or its name
    return s

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except Exception:
        return 0.0

import tempfile, wave
import numpy as np
from faster_whisper import WhisperModel
model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                     device="cpu", compute_type="int8")

def transcribe(path):
    # decode via ffmpeg to 16k mono wav, feed numpy array (av lib is broken here)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ar", "16000", "-ac", "1", wav_path],
                   check=True)
    with wave.open(wav_path) as wf:
        frames = wf.readframes(wf.getnframes())
    os.unlink(wav_path)
    audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    segments, _ = model.transcribe(audio, language="en", beam_size=1, vad_filter=False)
    return " ".join(seg.text for seg in segments).strip()

only = sys.argv[1:] or None
results = {}
out_path = os.environ.get("VERIFY_OUT") or os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
    if not only and cid in prev and prev[cid].get("heard") is not None:
        continue  # resume: already verified in a previous chunk
    path = os.path.join(AUDIO, cid + ".mp3")
    heard = transcribe(path)
    dur = duration(path)
    words = len(text.split())
    # duration sanity: at 0.85 speed expect >= ~0.28s/word + padding; flag very short
    min_dur = 0.3 + words * 0.22
    dur_ok = dur >= min_dur
    # whisper sometimes merges words ("SuperMinds3", "Storytime") — accept
    # space-insensitive equality as the same words heard
    match = norm(heard) == norm(text) or norm(heard).replace(" ", "") == norm(text).replace(" ", "")
    ok = match and dur_ok
    entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
             "duration_ok": dur_ok, "pass": ok}
    if not ok and cid in ADJUDICATED:
        entry["pass"] = True
        entry["adjudicated"] = ADJUDICATED[cid]
    results[cid] = entry
    prev.update(results)
    json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
    print(("PASS" if entry["pass"] else "FAIL"), cid, f"dur={dur:.2f}",
          "| intended:", text, "| heard:", heard, flush=True)

prev.update(results)
json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in prev.items() if not v["pass"]]
print("TOTAL", len(prev), "PASS", len(prev) - len(fails), "FAIL", len(fails), fails)
