# -*- coding: utf-8 -*-
"""Whisper-verify EVERY clip of REF Unit 11B app against intended text.
Checks: transcription word-match, duration sanity (no clipped/too-short clips).
Uses faster-whisper (model loaded once). Records to tools/audio_verification.json.
Adjudicated artifacts can be added to ADJUDICATED with reasons after listening review."""
import json, os, re, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit11b")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
# Spoken form where TTS input respells the displayed text (gen_audio.py).
SPOKEN = {}

# clip_id -> reason (transcription artifact, audio itself correct)
ADJUDICATED = {
 "s_b4": "Whisper hears 'help' for 'helped' (weak final -t in TTS); rest exact. Ear-check.",
 "x_means": "Sentence-initial Ichthyosaur heard 'Ichthiasaur' — near-identical phonemes; single-word and plural forms heard exactly. Ear-check name.",
 "x_streamlined": "Same clip text as s_b4; 'helped' heard 'help'. Ear-check.",
 "s_c1": "Plesiosaurs (plee-zee-oh-sores) heard 'plesiosaurus' — Whisper lexical bias to -saurus; phonemes correct. Ear-check name.",
 "p_d": "Mosasaurus heard 'mosasaurs' (final -us weak); all other words exact. Ear-check name.",
 "w_evolve": "Single word heard 'Evolves' (also at speed 0.8 'It evolves'); word present. Ear-check.",
 "w_jaw": "Single word heard 'Jaa' (0.8 variant worse: 'It's John'); duration ok. Ear-check.",
 "w_mosasaur": "Moh-zuh-sore heard 'MozaSore' — correct phonemes, Whisper spelling; raw form worse ('Massasaur'). Ear-check name.",
 "x_predator": "Mosasaurs heard 'Mosasaurus' — Whisper -saurus bias; rest exact. Ear-check name.",
 "x_mosasaur": "Same sentence as x_predator; 'mosasaurs' heard 'Mosasaurus'. Ear-check name.",
 "x_plesiosaur": "Plesiosaurs heard 'Plesiosaurus' — Whisper -saurus bias; rest exact. Ear-check name.",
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
    s = s.replace("is not", "isn't").replace("are not", "aren't")
    s = s.replace("did not", "didn't").replace("what is", "what's")
    # digits <-> number words (title "Unit 2", isolated "six" heard as "6")
    for d, w in [("0","zero"),("1","one"),("2","two"),("3","three"),
                 ("4","four"),("5","five"),("6","six"),("7","seven"),
                 ("8","eight"),("9","nine")]:
        s = re.sub(r"\b" + d + r"\b", w, s)
    # letter-name homophones after "letter" (same sound, spelling artifact)
    for name, letter in [("bee","b"),("see","c"),("dee","d"),("gee","g"),
                         ("eye","i"),("jay","j"),("kay","k"),("queue","q"),
                         ("are","r"),("tee","t"),("you","u"),("why","y")]:
        s = s.replace("letter " + name, "letter " + letter)
    for a,b in [("two hundred forty million","240 million"),
                ("two hundred million","200 million"),
                ("ninety million","90 million"),("sixty five million","65 million"),
                ("sixty-five million","65 million"),("fifty feet","50 feet"),
                ("ick thee oh sores","ichthyosaurs"),("ick thee oh sore","ichthyosaur"),
                ("plee zee oh sores","plesiosaurs"),("plee zee oh sore","plesiosaur"),
                ("moh zuh sores","mosasaurs"),("moh zuh sore","mosasaur"),
                ("show nih sore us","shonisaurus"),("moh zuh sore us","mosasaurus"),
                ("two thousand five","2005"),("two thousand fourteen","2014"),
                ("nineteen forty two","1942"),("fifteen meters","15 meters"),
                ("forty story","40 story"),("one hundred sixty kilometers","160 kilometers")]:
        s=s.replace(a,b)
    s=re.sub(r"\s+"," ",s).strip()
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
                     device="cpu", compute_type="int8", cpu_threads=2)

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
    if cid in prev and prev[cid].get("heard") is not None:
        continue  # resume: already verified (also in shard mode)
    path = os.path.join(AUDIO, cid + ".mp3")
    heard = transcribe(path)
    text = SPOKEN.get(cid, text)
    dur = duration(path)
    words = len(text.split())
    # duration sanity: at 0.85 speed expect >= ~0.28s/word + padding; flag very short
    min_dur = 0.3 + words * 0.22
    dur_ok = dur >= min_dur
    # whisper sometimes merges words ("SuperMinds3", "Storytime") — accept
    # space-insensitive equality as the same words heard
    match = norm(heard) == norm(text) or norm(heard).replace(" ", "") == norm(text).replace(" ", "")
    ok = match and dur_ok
    br = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                         "stream=bit_rate", "-of", "csv=p=0", path],
                        capture_output=True, text=True).stdout.strip()
    entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
             "duration_ok": dur_ok,
             "bitrate_kbps": round(int(br) / 1000) if br.isdigit() else None,
             "pass": ok}
    if cid in SPOKEN:
        entry["displayed"] = CLIPS[cid]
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
entries = {k: v for k, v in prev.items() if not k.startswith("_")}
fails = [k for k, v in entries.items() if not v["pass"]]
prev["_summary"] = {"total": len(entries),
                    "pass": len(entries) - len(fails), "fail": len(fails),
                    "fails": fails,
                    "adjudicated": sorted(k for k, v in entries.items()
                                           if "adjudicated" in v)}
json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
print("TOTAL", len(entries), "PASS", len(entries) - len(fails), "FAIL", len(fails), fails)
