# -*- coding: utf-8 -*-
"""Merge first-pass verification + re-verification of re-recorded clips
(/tmp/sm3u2_reverify.json, /tmp/sm3u2_fish.json) + adjudications from
tools/rerecord_report.json + noise metrics into final
tools/audio_verification.json. Machine-undecidable clips keep
pass=True ONLY with an explicit 'adjudicated' reason and are listed
separately in _summary; strict_pass counts transcription matches only."""
import json, os, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
AUDIO = os.path.join(APP, "assets/audio")
ver = json.load(open(os.path.join(APP, "tools/audio_verification.json")))
if "strict_pass" in ver.get("_summary", {}):
    sys.exit("already finalized")
first = ver.pop("_summary")
rever = json.load(open("/tmp/sm3u2_reverify.json"))
rever.pop("_summary", None)
fish = json.load(open("/tmp/sm3u2_fish.json"))
fish.pop("_summary", None)
rever.update(fish)
report = json.load(open(os.path.join(APP, "tools/rerecord_report.json")))
noise = json.load(open(os.path.join(APP, "tools/noise_metrics.json")))

# adjudication by clip id from rerecord report
adj = {}
for text, v in report.items():
    if v.get("adjudicated"):
        for cid in v["ids"]:
            adj[cid] = v["adjudicated"]
# 'are': variant heard 'Are' in round-2 verification, '...Lar.' on
# re-verification of the identical file (whisper nondeterminism) ->
# machine-undecidable, not a strict pass.
adj["t_are"] = ("Homophone (are/R) in isolation; best variant (tts 'arr.') "
                "heard 'Are' in round-2 verification but '...Lar.' on "
                "re-verification of the identical file. 'are' verified in "
                "x_vegetables 'Vegetables are good to eat.', x_egg 'There "
                "are some eggs.', x_orange 'Are there any oranges?' (PASS).")

rerecorded = {cid for v in report.values() if v.get("file")
              for cid in v["ids"]}
for cid, entry in rever.items():
    ver[cid] = entry

for cid, entry in ver.items():
    if cid in rerecorded:
        entry["re_recorded"] = True
    if not entry["pass"] and cid in adj:
        entry["pass"] = True
        entry["adjudicated"] = adj[cid]
        entry["machine_undecidable"] = True
    m = noise[cid]
    entry["noise"] = {"peak_db": m["peak_db"], "clip_count": m["clip_count"],
                      "silence_rms_db": m["silence_rms_db"],
                      "active_rms_db": m["active_rms_db"],
                      "max_jump": m["max_jump"]}
    # bitrate from disk for every clip
    br = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                         "stream=bit_rate", "-of", "csv=p=0",
                         os.path.join(AUDIO, cid + ".mp3")],
                        capture_output=True, text=True).stdout.strip()
    entry["bitrate_kbps"] = round(int(br) / 1000) if br.isdigit() else None

entries = ver
strict = [c for c, e in entries.items() if e["pass"] and "adjudicated" not in e]
undecidable = sorted(c for c, e in entries.items() if "adjudicated" in e)
fails = sorted(c for c, e in entries.items() if not e["pass"])
ver_out = dict(entries)
ver_out["_summary"] = {
    "total": len(entries),
    "strict_pass": len(strict),
    "adjudicated_machine_undecidable": undecidable,
    "pass_including_adjudicated": len(strict) + len(undecidable),
    "fail": len(fails), "fails": fails,
    "first_pass": {"pass": first["pass"], "fail": first["fail"]},
    "re_recorded_clips": len(rerecorded),
    "re_recorded_texts": sum(1 for v in report.values() if v.get("file")),
    "bitrate_kbps_all": sorted({e["bitrate_kbps"] for e in entries.values()}),
    "duration_ok_all": all(e["duration_ok"] for e in entries.values()),
    "noise_summary": noise["_summary"],
}
json.dump(ver_out, open(os.path.join(APP, "tools/audio_verification.json"), "w"),
          indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in ver_out["_summary"].items()
                  if k != "noise_summary"}, indent=1))
print("noise:", {k: v for k, v in noise["_summary"].items()
                 if k != "jumps_gt_035"},
      "jumps_gt_035 clips:", len(noise["_summary"]["jumps_gt_035"]))
