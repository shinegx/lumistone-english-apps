# -*- coding: utf-8 -*-
"""Paragraph shadowing clips p_a..p_g by concatenating sentence clips
(same voice/speed/normalization), 0.35s gaps, re-encoded 96kbps.
p_a/p_b were generated directly by gen_audio_extra.py; keep if present."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_app import PASSAGE

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4a")
OUT = os.path.join(APP, "assets/audio")
man_path = os.path.join(OUT, "manifest.json")
manifest = json.load(open(man_path))

for p, ss in PASSAGE.items():
    cid = f"p_{p.lower()}"
    manifest[cid] = " ".join(manifest[f"s_{p.lower()}{i+1}"] for i in range(len(ss)))
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        print("keep", cid); continue
    inputs, filt = [], []
    for i in range(len(ss)):
        inputs += ["-i", os.path.join(OUT, f"s_{p.lower()}{i+1}.mp3")]
    n = len(ss)
    parts = []
    for i in range(n):
        parts.append(f"[{i}:a]aresample=24000,apad=pad_dur=0.35[a{i}]")
    concat = "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[out]"
    filt = ";".join(parts + [concat])
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + inputs +
                   ["-filter_complex", filt, "-map", "[out]",
                    "-ar", "24000", "-ac", "1", "-b:a", "96k", mp3], check=True)
    print("done", cid, os.path.getsize(mp3))

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
