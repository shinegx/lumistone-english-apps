# -*- coding: utf-8 -*-
"""Generate + Whisper-check re-record variants for isolated words that
failed transcription (fish/he/I/she/the/to/up/Lucy). Variants go to
/tmp/u3var; the chosen variant is copied over the clip(s) sharing that
text and recorded in tools/rerecord_report.json."""
import json, os, subprocess, sys
import numpy as np

WORDS = {"fish": "fish", "he": "He", "i": "I", "she": "She",
         "the": "the", "to": "to", "up": "up", "lucy": "Lucy."}
OUT = "/tmp/u3var"

def active_rms(x, sr):
    fr = sr // 50
    nf = len(x) // fr
    frames = x[:nf * fr].reshape(nf, fr)
    r = np.sqrt(np.mean(frames ** 2, axis=1))
    act = frames[r > 10 ** (-45 / 20)]
    return float(np.sqrt(np.mean(act ** 2)))

if sys.argv[1:] == ["gen"]:
    import soundfile as sf
    from kokoro_onnx import Kokoro
    M = os.path.expanduser("~/workspace/sm2_demo/models")
    k = Kokoro(os.path.join(M, "kokoro-v1.0.onnx"),
               os.path.join(M, "voices-v1.0.bin"))
    os.makedirs(OUT, exist_ok=True)
    meta = {}
    for wid, text in WORDS.items():
        cands = [(text, 0.76), (text.rstrip(".") + ".", 0.85), (text, 0.95)]
        for i, (t, speed) in enumerate(cands):
            samples, sr = k.create(t, voice="af_heart", speed=speed,
                                   lang="en-us")
            x = samples.astype(np.float64)
            gain = 10 ** (-20.5 / 20) / active_rms(x, sr)
            peak = np.max(np.abs(x)) * gain
            ceil = 10 ** (-1.5 / 20)
            if peak > ceil:
                gain *= ceil / peak
            x = x * gain
            pad = np.zeros(int(sr * 0.18))
            x = np.concatenate([pad, x, pad])
            wav = f"{OUT}/{wid}_{i}.wav"
            mp3 = f"{OUT}/{wid}_{i}.mp3"
            sf.write(wav, x.astype(np.float32), sr)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                            "-ar", "24000", "-ac", "1", "-b:a", "96k", mp3],
                           check=True)
            os.remove(wav)
            meta[f"{wid}_{i}"] = {"word": wid, "tts": t, "speed": speed}
            print(wid, i, t, speed, flush=True)
    json.dump(meta, open(f"{OUT}/meta.json", "w"), indent=1)
elif sys.argv[1:] == ["verify"]:
    import tempfile, wave
    from faster_whisper import WhisperModel
    model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                         device="cpu", compute_type="int8", cpu_threads=1)
    meta = json.load(open(f"{OUT}/meta.json"))
    for cid in sorted(meta):
        path = f"{OUT}/{cid}.mp3"
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
            w = tf.name
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                        "-ar", "16000", "-ac", "1", w], check=True)
        with wave.open(w) as wf:
            audio = np.frombuffer(wf.readframes(wf.getnframes()),
                                  dtype=np.int16).astype(np.float32) / 32768
        os.unlink(w)
        segs, _ = model.transcribe(audio, language="en", beam_size=1,
                                   vad_filter=False)
        heard = " ".join(s.text for s in segs).strip()
        print(cid, meta[cid], "| heard:", heard, flush=True)
else:
    print("usage: rerecord_variants.py gen|verify")
