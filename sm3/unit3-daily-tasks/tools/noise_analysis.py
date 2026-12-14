# -*- coding: utf-8 -*-
"""Programmatic noise/artifact analysis of every clip in assets/audio.
Metrics: peak, clipping, DC offset, silence noise floor (pad regions),
clicks/pops (sample jumps), loudness (active RMS), duration, HF energy in silence.
Writes tools/noise_metrics.json and prints ranked worst clips."""
import json, os, subprocess, sys
import numpy as np

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit3-daily-tasks")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))
SR = 24000

def decode(path):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR),
                          "-ac", "1", "-f", "f32le", "-"],
                         capture_output=True, check=True)
    return np.frombuffer(out.stdout, dtype=np.float32).astype(np.float64)

def db(x):
    return 20 * np.log10(max(x, 1e-12))

results = {}
for cid, text in CLIPS.items():
    x = decode(os.path.join(AUDIO, cid + ".mp3"))
    n = len(x)
    dur = n / SR
    peak = np.max(np.abs(x)) if n else 0
    clip_count = int(np.sum(np.abs(x) >= 0.999))
    near_clip = int(np.sum(np.abs(x) >= 0.98))
    dc = float(np.mean(x)) if n else 0
    # silence pads: first/last 0.12s (clips padded 0.15-0.2s)
    pad = int(SR * 0.12)
    sil = np.concatenate([x[:pad], x[-pad:]]) if n > 2 * pad else x
    sil_rms = float(np.sqrt(np.mean(sil ** 2))) if len(sil) else 0
    sil_peak = float(np.max(np.abs(sil))) if len(sil) else 0
    # active RMS: 20ms frames, take frames above -45 dBFS, RMS of those samples
    fr = SR // 50
    nf = n // fr
    frames = x[:nf * fr].reshape(nf, fr) if nf else np.zeros((1, fr))
    fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
    active = frames[fr_rms > 10 ** (-45 / 20)]
    act_rms = float(np.sqrt(np.mean(active ** 2))) if active.size else 0
    # clicks: sample-to-sample jumps (speech at 24k rarely >0.30 except plosive onsets)
    d = np.abs(np.diff(x))
    max_jump = float(np.max(d)) if len(d) else 0
    jumps_035 = int(np.sum(d > 0.35))
    jumps_05 = int(np.sum(d > 0.5))
    # HF (>7kHz) energy ratio in silence pads via FFT
    if len(sil) >= 1024:
        spec = np.abs(np.fft.rfft(sil * np.hanning(len(sil)))) ** 2
        freqs = np.fft.rfftfreq(len(sil), 1 / SR)
        hf_ratio = float(spec[freqs > 7000].sum() / max(spec.sum(), 1e-20))
    else:
        hf_ratio = 0.0
    results[cid] = {
        "text": text, "duration": round(dur, 3),
        "peak_db": round(db(peak), 2), "clip_count": clip_count,
        "near_clip_count": near_clip, "dc_offset": round(dc, 6),
        "silence_rms_db": round(db(sil_rms), 2),
        "silence_peak_db": round(db(sil_peak), 2),
        "active_rms_db": round(db(act_rms), 2),
        "snr_db": round(db(act_rms) - db(sil_rms), 2) if sil_rms > 0 else 99,
        "max_jump": round(max_jump, 4), "jumps_gt_035": jumps_035,
        "jumps_gt_05": jumps_05, "silence_hf_ratio": round(hf_ratio, 4),
    }

act_all = np.array([m["active_rms_db"] for m in results.values()])
word_m = {c: m for c, m in results.items() if len(m["text"].split()) <= 2}
wa_all = np.array([m["active_rms_db"] for m in word_m.values()])
results["_summary"] = {
    "clips": len(results), "word_clips": len(word_m),
    "active_rms_min": float(act_all.min()), "active_rms_max": float(act_all.max()),
    "active_rms_spread": round(float(act_all.max() - act_all.min()), 2),
    "word_rms_min": float(wa_all.min()), "word_rms_max": float(wa_all.max()),
    "word_rms_spread": round(float(wa_all.max() - wa_all.min()), 2),
    "clipping_clips": [c for c, m in results.items() if m["clip_count"] > 0],
    "silence_rms_max": float(max(m["silence_rms_db"] for m in results.values())),
    "silence_over_minus55": [c for c, m in results.items()
                             if m["silence_rms_db"] > -55],
    "peak_max_db": float(max(m["peak_db"] for m in results.values())),
    "jumps_gt_035": [c for c, m in results.items() if m["jumps_gt_035"] > 0],
}
out = os.path.join(APP, "tools/noise_metrics.json")
json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)
results.pop("_summary")

def show(title, key, reverse=True, k=15):
    print("\n== " + title)
    for cid, m in sorted(results.items(), key=lambda kv: kv[1][key], reverse=reverse)[:k]:
        print(f"{cid:14s} {key}={m[key]}  peak={m['peak_db']}dB actRMS={m['active_rms_db']}dB "
              f"silRMS={m['silence_rms_db']}dB jump={m['max_jump']} clip={m['clip_count']} | {m['text']!r}")

print("clips analyzed:", len(results))
show("highest silence noise floor", "silence_rms_db")
show("largest sample jumps (clicks)", "max_jump")
show("loudest active RMS", "active_rms_db")
show("quietest active RMS", "active_rms_db", reverse=False)
show("highest peak", "peak_db")
act = np.array([m["active_rms_db"] for m in results.values()])
print("\nactive RMS dB: min %.2f max %.2f median %.2f spread %.2f" %
      (act.min(), act.max(), np.median(act), act.max() - act.min()))
words = {c: m for c, m in results.items() if len(m["text"].split()) <= 2}
wa = np.array([m["active_rms_db"] for m in words.values()])
print("word/short clips (%d) active RMS: min %.2f max %.2f median %.2f spread %.2f" %
      (len(words), wa.min(), wa.max(), np.median(wa), wa.max() - wa.min()))
print("clipping clips:", [c for c, m in results.items() if m["clip_count"] > 0])
print("near-clip clips:", [(c, m["near_clip_count"]) for c, m in results.items() if m["near_clip_count"] > 20])
print("jumps>0.35 clips:", [(c, m["jumps_gt_035"]) for c, m in results.items() if m["jumps_gt_035"] > 0])
print("silence RMS > -55dB:", [(c, m["silence_rms_db"]) for c, m in results.items() if m["silence_rms_db"] > -55])
print("DC offset |x|>0.005:", [(c, m["dc_offset"]) for c, m in results.items() if abs(m["dc_offset"]) > 0.005])
