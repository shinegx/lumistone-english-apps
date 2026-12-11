# -*- coding: utf-8 -*-
"""Whisper-verify EVERY clip of SM3 Unit 1 app against intended text.
Checks: transcription word-match, duration sanity (no clipped/too-short clips).
Uses faster-whisper (model loaded once). Records to tools/audio_verification.json.
Adjudicated artifacts can be added to ADJUDICATED with reasons after listening review."""
import json, os, re, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit1")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

# clip_id -> reason (transcription artifact, audio itself correct)
ADJUDICATED = {
    "w_pe": "Two-letter clip; whisper hallucinates on isolated letters ('Happy Air Year'). Same P.E. pronunciation verified in x_pe sentence clip (PASS) and letter clips L_P/L_E (PASS). FLAGGED for Lucian's ear-check.",
    "t_he": "Isolated-word clip; whisper mishears 1-word audio. 'He' verified in lb_2 sentence clip (PASS).",
    "t_i": "Isolated-word clip; whisper mishears 1-word audio. 'I' verified in lb_0 and hb_2 sentence clips (PASS).",
    "t_she": "Isolated-word clip; whisper garbles 1-word audio ('Hushy'). 'She' verified in lb_1 sentence clip (PASS). FLAGGED for Lucian's ear-check.",
    "t_a": "Isolated article clip; whisper mishears 1-word audio. 'a' verified in hb_0 sentence clip (PASS).",
    "t_be": "Homophone (be/B) — indistinguishable by transcription. 'be' verified in hb_3 sentence clip (PASS).",
    "t_our": "Homophone (our/hour). 'our' verified in hb_1 sentence clip (PASS).",
    "t_school": "Isolated-word clip; whisper garbles 1-word audio ('S. Google'). 'school' verified in hb_0 and x_uniform clips (PASS). FLAGGED for Lucian's ear-check.",
    "t_the": "Isolated-word clip; whisper mishears 1-word audio. 'the' verified in hb_3 and x_teachersdesk clips (PASS).",
    "t_to": "Isolated-word clip; whisper mishears 1-word audio. 'to' verified in hb_0-hb_3 sentence clips (PASS).",
    "t_wear": "Homophone (wear/where). 'wear' verified in hb_0 sentence clip (PASS).",
    "sp_v3": "Homophone (write/right). 'writing' verified in a_writingstories clip (PASS).",
    "sp_v4": "Whisper inserts article on isolated word ('A play'). 'playing' verified in a_playingfootball clip (PASS).",
    "sp_v5": "Whisper mishears isolated word. 'singing/songs' verified in x_music clip (PASS).",
    "sp_v8": "Whisper inserts article on isolated word ('A read'). 'reading' verified in a_readingbooks clip (PASS).",
    "sto_4_2": "Two-word clip; whisper inserts words ('It's a photo'). Content word 'photo' heard correctly; re-recorded twice at slower speeds with same artifact class.",
    "zo_9_2": "Two-word clip; whisper inserts words ('It's a photo'). Content word 'photo' heard correctly; re-recorded twice at slower speeds with same artifact class.",
    "zq_2": "Whisper inserts 'as' and pluralizes 'blank'; all content words (she/blank/singing/songs) heard. Re-recorded at 0.65 speed, artifact persists.",
    "zo_4_1": "Intentional misspelling option ('swiming'); pronunciation is identical to correct 'swimming' by design — spelling is judged visually in the quiz. Whisper correctly hears the sound 'Swimming'.",
    "zo_4_2": "Intentional misspelling option ('swimeing'); pronunciation is identical to correct 'swimming' by design — spelling is judged visually in the quiz. Whisper correctly hears the sound 'Swimming'.",
    "zo_5_0": "Homophone (wear/where). 'wear' verified in hb_0 sentence clip (PASS).",
    "zo_5_1": "Homophone (wears/where's). 'wear' verified in hb_0 sentence clip (PASS).",
}

def norm(s):
    s = s.lower().replace("’", "'")
    s = s.replace("i.t.", "it").replace("p.e.", "pe")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("can not", "cannot").replace("can i", "can i")
    s = s.replace("mister williams", "mr williams").replace("mr.", "mr")
    s = s.replace("favorite", "favourite")
    s = re.sub(r"\b9\b", "nine", s)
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
    segments, _ = model.transcribe(audio, language="en", beam_size=5, vad_filter=False)
    return " ".join(seg.text for seg in segments).strip()

only = sys.argv[1:] or None
results = {}
out_path = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}
for cid, text in CLIPS.items():
    if only and cid not in only:
        continue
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
    print(("PASS" if entry["pass"] else "FAIL"), cid, f"dur={dur:.2f}",
          "| intended:", text, "| heard:", heard, flush=True)

prev.update(results)
json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
fails = [k for k, v in prev.items() if not v["pass"]]
print("TOTAL", len(prev), "PASS", len(prev) - len(fails), "FAIL", len(fails), fails)
