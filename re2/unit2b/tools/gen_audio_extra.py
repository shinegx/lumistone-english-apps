# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio @0.80 (spoken number forms).
Paragraph text = join of the spoken sentence forms in gen_audio.SENT.
Run with ~/workspace/.venv-img/bin/python."""
import json, os, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")
OUT = os.path.join(APP, "assets/audio")
sys.path.insert(0, os.path.join(APP, "tools"))
from gen_audio import SENT, tts_text  # noqa: E402

PARA = {}
for p in "abcdefg":
    PARA[f"p_{p}"] = " ".join(v for k, v in SENT.items() if k.startswith(p))

def main():
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(OUT, exist_ok=True)
    models = os.path.expanduser("~/workspace/sm2_demo/models")
    kokoro = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"),
                    os.path.join(models, "voices-v1.0.bin"))
    man_path = os.path.join(OUT, "manifest.json")
    manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}
    only = sys.argv[1:] or None
    for cid, text in PARA.items():
        manifest[cid] = text
        if only and cid not in only:
            continue
        mp3 = os.path.join(OUT, cid + ".mp3")
        if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
            continue
        samples, sr = kokoro.create(tts_text(cid, text), voice="af_heart", speed=0.80, lang="en-us")
        wav = os.path.join(OUT, cid + ".wav")
        sf.write(wav, samples, sr)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                        "-af", "adelay=180|180,apad=pad_dur=0.25",
                        "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
        os.remove(wav)
        print("done", cid, os.path.getsize(mp3), flush=True)
    json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
    print("MANIFEST", len(manifest))

if __name__ == "__main__":
    main()
