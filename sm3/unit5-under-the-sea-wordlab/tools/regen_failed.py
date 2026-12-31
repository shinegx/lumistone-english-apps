# -*- coding: utf-8 -*-
"""Re-record Whisper-failed clips with slower/clearer variants.
Usage: regen_failed.py gen   (kokoro env: write candidates to /tmp/u5cand)
       regen_failed.py check (whisper env: transcribe candidates)
       regen_failed.py install <group> <candidate-file>  (copy to all clip ids)
Homophone artifacts (I/Aye, week/weak) are adjudicated in verify_audio.py,
not re-recorded."""
import os, shutil, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit5-under-the-sea")
AUDIO = os.path.join(APP, "assets/audio")
CAND = "/tmp/u5cand"
# group -> (clip ids sharing identical text, [(tts_text, speed), ...])
GROUPS = {
    "title": (["title"], [("Super Mindz 3, Unit 5. Under the sea. What can we find under the sea?", 0.95)]),
    "werent": (["w_werent", "t_werent", "zo_4_1", "zo_5_0"],
               [("Weren't.", 0.8), ("Wurrn't.", 0.95), ("Were'nt.", 0.95)]),
    "fish": (["w_fish", "w_fishword"], [("Ffish.", 0.95), ("Fishh.", 0.95)]),
    "ship": (["w_ship"], [("Shship.", 0.95), ("Ship.", 1.0)]),
    "t_the": (["t_the"], [("Thuh.", 0.95), ("Thee.", 0.95)]),
    "stq_5": (["stq_5"], [("When WERE Ben and Lucy at the beach?", 0.95)]),
    "are": (["zo_2_2", "zo_6_2"], [("Arr.", 0.95), ("Are.", 1.0)]),
}

def gen():
    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro
    models = os.path.expanduser("~/workspace/sm2_demo/models")
    kokoro = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"),
                    os.path.join(models, "voices-v1.0.bin"))
    os.makedirs(CAND, exist_ok=True)
    for group, (_, variants) in GROUPS.items():
        for i, (text, speed) in enumerate(variants):
            samples, sr = kokoro.create(text, voice="af_heart", speed=speed, lang="en-us")
            x = samples.astype(np.float64)
            fr = sr // 50
            nf = len(x) // fr
            frames = x[:nf * fr].reshape(nf, fr)
            fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
            active = frames[fr_rms > 10 ** (-45 / 20)]
            rms = float(np.sqrt(np.mean(active ** 2))) if active.size else float(np.sqrt(np.mean(x ** 2)))
            gain = 10 ** (-20.5 / 20) / max(rms, 1e-9)
            peak = np.max(np.abs(x)) * gain
            ceil = 10 ** (-1.5 / 20)
            if peak > ceil:
                gain *= ceil / peak
            x = x * gain
            pad = np.zeros(int(sr * 0.18))
            x = np.concatenate([pad, x, pad])
            wav = os.path.join(CAND, f"{group}_{i}.wav")
            mp3 = os.path.join(CAND, f"{group}_{i}.mp3")
            sf.write(wav, x.astype(np.float32), sr)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "24000",
                            "-ac", "1", "-b:a", "96k", mp3], check=True)
            os.remove(wav)
            print("gen", group, i, repr(text), speed, flush=True)

def check():
    import tempfile, wave
    import numpy as np
    from faster_whisper import WhisperModel
    model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-medium"),
                         device="cpu", compute_type="int8", cpu_threads=1)
    for group, (_, variants) in GROUPS.items():
        for i, (text, speed) in enumerate(variants):
            path = os.path.join(CAND, f"{group}_{i}.mp3")
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
                wav_path = tf.name
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ar", "16000",
                            "-ac", "1", wav_path], check=True)
            with wave.open(wav_path) as wf:
                frames = wf.readframes(wf.getnframes())
            os.unlink(wav_path)
            audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
            segments, _ = model.transcribe(audio, language="en", beam_size=1, vad_filter=False)
            heard = " ".join(seg.text for seg in segments).strip()
            print(f"{group}_{i} speed={speed} text={text!r} heard={heard!r}", flush=True)

def install(group, cand_file):
    ids, _ = GROUPS[group]
    for cid in ids:
        shutil.copyfile(cand_file, os.path.join(AUDIO, cid + ".mp3"))
        print("installed", cand_file, "->", cid)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "gen":
        gen()
    elif cmd == "check":
        check()
    elif cmd == "install":
        install(sys.argv[2], sys.argv[3])
