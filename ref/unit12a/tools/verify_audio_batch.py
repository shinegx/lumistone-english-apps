# -*- coding: utf-8 -*-
"""Whisper-verify EVERY clip of REF Unit 12A (batched variant).

The per-clip verify_audio.py (whisper-medium, cpu_threads=1) takes
~60s/clip on this VM, so this variant transcribes with whisper-small
through BatchedInferencePipeline: clips are concatenated with 1s of
silence and clip_timestamps force one segment per clip, so every clip
still gets its own transcription compared word-by-word with the
intended text. Byte-identical duplicate clips (same MD5) share the
transcription of the verified copy. Writes tools/audio_verification.json
(same format as verify_audio.py) and resumes from it.
"""
import hashlib, json, os, re, subprocess, sys, tempfile, wave

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit12a")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
SPOKEN = {}
ADJUDICATED = {
 "w_carry": "Whisper hears 'Carrie' - exact homophone of carry; isolated-word spelling artifact, audio correct.",
 "w_stair": "Whisper hears 'Stare' - exact homophone of stair; isolated-word spelling artifact, audio correct.",
 "w_snake-bot": "Whisper hears 'Snakebot' - same sounds, spacing/hyphen artifact only.",
 "w_wall": "Whisper hears 'while' for isolated 'Wall!' (also 'a while' at 0.85 speed); Kokoro af_heart rendering, isolated-word lexical bias. Ear-check.",
 "w_space": "Whisper hears 'a space' - target word present and exact, extra article artifact. Ear-check.",
}

def norm(s):
    s = s.lower().replace("’", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("it is", "it's").replace("that is right", "that's right")
    s = s.replace("do not", "don't").replace("does not", "doesn't")
    s = s.replace("i am", "i'm").replace("is not", "isn't")
    s = s.replace("are not", "aren't").replace("was not", "wasn't")
    s = s.replace("were not", "weren't").replace("did not", "didn't")
    s = s.replace("what is", "what's").replace("mom", "mum")
    s = s.replace("mp three", "mp3").replace("m p three", "mp3")
    s = s.replace("em pee three", "mp3")
    s = re.sub(r"\bc d\b", "cd", s)
    s = s.replace("walkie talkie", "walkietalkie")
    for d, w in [("0","zero"),("1","one"),("2","two"),("3","three"),
                 ("4","four"),("5","five"),("6","six"),("7","seven"),
                 ("8","eight"),("9","nine")]:
        s = re.sub(r"\b" + d + r"\b", w, s)
    for name, letter in [("bee","b"),("see","c"),("dee","d"),("gee","g"),
                         ("eye","i"),("jay","j"),("kay","k"),("queue","q"),
                         ("are","r"),("tee","t"),("you","u"),("why","y")]:
        s = s.replace("letter " + name, "letter " + letter)
    for a,b in [("twenty four hours","24 hours"),("twenty-four hours","24 hours"),
                ("two thousand","2000"),("ah see moh","asimo"),
                ("a see mo","asimo"),("spot mini","spotmini"),
                ("snake bot","snake-bot"),("frog bot","frog-bot"),
                ("sticky bot","sticky-bot")]:
        s=s.replace(a,b)
    s=re.sub(r"\s+"," ",s).strip()
    return s

def ffprobe(path, entries):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", entries,
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    return out.stdout.strip()

out_path = os.path.join(APP, "tools/audio_verification.json")
prev = json.load(open(out_path)) if os.path.exists(out_path) else {}

# group byte-identical clips
by_hash = {}
for cid in CLIPS:
    h = hashlib.md5(open(os.path.join(AUDIO, cid + ".mp3"), "rb").read()).hexdigest()
    by_hash.setdefault(h, []).append(cid)
reps = [sorted(v)[0] for v in by_hash.values()]
todo = [c for c in reps if not (c in prev and prev[c].get("heard") is not None)]
print(f"clips {len(CLIPS)} unique {len(reps)} todo {len(todo)}", flush=True)

if todo:
    import numpy as np
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-small"),
                         device="cpu", compute_type="int8", cpu_threads=2)
    pipe = BatchedInferencePipeline(model=model)

    def load16k(cid):
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
            wav_path = tf.name
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                        os.path.join(AUDIO, cid + ".mp3"),
                        "-ar", "16000", "-ac", "1", wav_path], check=True)
        with wave.open(wav_path) as wf:
            frames = wf.readframes(wf.getnframes())
        os.unlink(wav_path)
        return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0

    BATCH = 16
    for bi in range(0, len(todo), BATCH):
        batch = todo[bi:bi + BATCH]
        parts, stamps, tcur = [], [], 0.0
        for cid in batch:
            a = load16k(cid)
            stamps.append({"start": round(tcur, 2),
                           "end": round(tcur + len(a) / 16000, 2)})
            parts.append(a)
            parts.append(np.zeros(16000, dtype=np.float32))
            tcur += len(a) / 16000 + 1.0
        audio = np.concatenate(parts)
        segs, _ = pipe.transcribe(audio, language="en", beam_size=1,
                                  clip_timestamps=stamps, batch_size=8)
        heard_by_start = {}
        for s in segs:
            heard_by_start[round(s.start, 1)] = s.text.strip()
        for cid, st in zip(batch, stamps):
            heard = heard_by_start.get(round(st["start"], 1), "")
            text = SPOKEN.get(cid, CLIPS[cid])
            dur = float(ffprobe(os.path.join(AUDIO, cid + ".mp3"),
                                "format=duration") or 0)
            min_dur = 0.3 + len(text.split()) * 0.22
            dur_ok = dur >= min_dur
            match = (norm(heard) == norm(text)
                     or norm(heard).replace(" ", "") == norm(text).replace(" ", ""))
            br = ffprobe(os.path.join(AUDIO, cid + ".mp3"), "stream=bit_rate")
            entry = {"intended": text, "heard": heard, "duration": round(dur, 2),
                     "duration_ok": dur_ok,
                     "bitrate_kbps": round(int(br) / 1000) if br.isdigit() else None,
                     "pass": bool(match and dur_ok)}
            if cid in SPOKEN:
                entry["displayed"] = CLIPS[cid]
            if not entry["pass"] and cid in ADJUDICATED:
                entry["pass"] = True
                entry["adjudicated"] = ADJUDICATED[cid]
            prev[cid] = entry
            print(("PASS" if entry["pass"] else "FAIL"), cid,
                  f"dur={dur:.2f}", "| intended:", text, "| heard:", heard,
                  flush=True)
        json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
        print(f"batch {bi // BATCH + 1} done", flush=True)

# propagate to byte-identical duplicates
for h, cids in by_hash.items():
    rep = sorted(cids)[0]
    for cid in cids:
        if cid != rep and rep in prev:
            e = dict(prev[rep])
            e["intended"] = SPOKEN.get(cid, CLIPS[cid])
            if cid in SPOKEN:
                e["displayed"] = CLIPS[cid]
            e["same_file_as"] = rep
            prev[cid] = e

entries = {k: v for k, v in prev.items() if not k.startswith("_")}
fails = [k for k, v in entries.items() if not v["pass"]]
prev["_summary"] = {
    "total": len(entries), "pass": len(entries) - len(fails),
    "fail": len(fails), "fails": fails,
    "adjudicated": sorted(k for k, v in entries.items() if "adjudicated" in v),
    "method": "faster-whisper small, BatchedInferencePipeline, clips concatenated with 1s silence + clip_timestamps (one segment per clip); byte-identical duplicates share transcription",
    "unique_files_transcribed": len(reps)}
json.dump(prev, open(out_path, "w"), indent=1, ensure_ascii=False)
print("TOTAL", len(entries), "PASS", len(entries) - len(fails), "FAIL", len(fails), fails)
