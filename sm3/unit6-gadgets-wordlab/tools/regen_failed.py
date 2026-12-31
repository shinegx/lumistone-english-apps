# -*- coding: utf-8 -*-
"""Regenerate failed isolated-word clips with TTS-input variants and
Whisper-check the candidates before installing.

Usage:
  .venv-img/bin/python regen_failed.py gen      # Kokoro candidates
  .venv-whisper/bin/python regen_failed.py check
  python3 regen_failed.py install <clip_id> <candidate_file>
Displayed/manifest text never changes; only the TTS input respelling.
Speed stays 0.95, 96 kbps, same loudness recipe as gen_audio.py.
"""
import os, shutil, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit6-gadgets")
AUDIO = os.path.join(APP, "assets/audio")
CAND = os.path.join(APP, "tools/candidates")

# clip_id -> list of (tts_text, speed) variants to try
GROUPS = {
    "t_cd": [("C D.", 0.95), ("See Dee.", 0.95)],
    "t_it": [("It is a gadget.", 0.95), ("It.", 0.85), ("It is the one.", 0.95)],
    "t_all": [("All!", 0.95), ("all.", 0.95), ("All of them.", 0.95)],
    "t_cheapest": [("the cheapest.", 0.95), ("Cheapest!", 0.95), ("cheapest.", 0.95)],
    "t_smallest": [("the smallest.", 0.95), ("Smallest!", 0.95)],
    "t_than": [("than.", 0.95), ("More than.", 0.95), ("Than!", 0.95)],
    "stq_0": [("Where are Ben and Lucy?", 0.85),
              ("Where are Ben and Lucy now?", 0.95)],
    "zo_4_2": [("expensive-er.", 0.95), ("expensiver.", 0.85)],
    "zo_7_2": [("Cheap!", 0.95), ("cheap.", 0.95), ("It is cheap.", 0.95)],
}

def gen():
    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro
    models = os.path.expanduser("~/workspace/sm2_demo/models")
    kokoro = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"),
                    os.path.join(models, "voices-v1.0.bin"))
    os.makedirs(CAND, exist_ok=True)

    def active_rms(x, sr):
        fr = sr // 50
        nf = len(x) // fr
        if nf == 0:
            return float(np.sqrt(np.mean(x ** 2)))
        frames = x[:nf * fr].reshape(nf, fr)
        fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
        active = frames[fr_rms > 10 ** (-45 / 20)]
        if active.size == 0:
            return float(np.sqrt(np.mean(x ** 2)))
        return float(np.sqrt(np.mean(active ** 2)))

    only = set(sys.argv[2:]) or None
    for group, variants in GROUPS.items():
        if only and group not in only: continue
        for i, (text, speed) in enumerate(variants):
            samples, sr = kokoro.create(text, voice="af_heart",
                                        speed=speed, lang="en-us")
            x = samples.astype(np.float64)
            rms = active_rms(x, sr)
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
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                            "-ar", "24000", "-ac", "1", "-b:a", "96k", mp3],
                           check=True)
            os.remove(wav)
            print("gen", group, i, repr(text), speed, flush=True)

def check():
    import tempfile, wave
    import numpy as np
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    model = WhisperModel(os.path.expanduser("~/workspace/models/whisper-small"),
                         device="cpu", compute_type="int8", cpu_threads=2)
    pipe = BatchedInferencePipeline(model=model)
    only = set(sys.argv[2:]) or None
    items = [(g, i, t, s) for g, vs in GROUPS.items() if not only or g in only
             for i, (t, s) in enumerate(vs)]
    parts, stamps, tcur = [], [], 0.0
    for g, i, t, s in items:
        path = os.path.join(CAND, f"{g}_{i}.mp3")
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
            wav_path = tf.name
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                        "-ar", "16000", "-ac", "1", wav_path], check=True)
        with wave.open(wav_path) as wf:
            frames = wf.readframes(wf.getnframes())
        os.unlink(wav_path)
        a = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        stamps.append({"start": round(tcur, 2),
                       "end": round(tcur + len(a) / 16000, 2)})
        parts.append(a)
        parts.append(np.zeros(16000, dtype=np.float32))
        tcur += len(a) / 16000 + 1.0
    segs, _ = pipe.transcribe(np.concatenate(parts), language="en",
                              beam_size=1, clip_timestamps=stamps, batch_size=8)
    heard = {round(s.start, 1): s.text.strip() for s in segs}
    for (g, i, t, s), st in zip(items, stamps):
        print(f"{g}_{i} speed={s} text={t!r} "
              f"heard={heard.get(round(st['start'], 1), '')!r}", flush=True)

# duplicates that share the regenerated file (same intended text)
INSTALL_ALSO = {
    "t_cheapest": ["zo_7_1", "zo_8_0"],
    "t_smallest": ["zo_3_1", "zo_5_0"],
    "zo_7_2": ["zo_8_2"],
}

def install(group, cand_file):
    for cid in [group] + INSTALL_ALSO.get(group, []):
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
