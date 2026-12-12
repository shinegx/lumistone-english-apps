# -*- coding: utf-8 -*-
"""Whisper-verify + duration/completeness check for every RE2 Unit 2B clip.
Pass = normalized transcription equals normalized intended text AND duration
>= minimum (guards against clipped/swallowed endings).
ADJUDICATED entries: clips whose transcription differs only by a documented
transcription artifact (proper-noun spelling / homophone) with same-word-in-
sentence evidence; each must carry a reason. Anything else that fails is
re-recorded (delete mp3 + regen) or reported as undecidable."""
import json, os, re, subprocess, sys, tempfile

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")
AUDIO = os.path.join(APP, "assets/audio")
CLIPS = json.load(open(os.path.join(AUDIO, "manifest.json")))

# filled only after inspecting failures; cid -> reason
ADJUDICATED = {
 "title": "heard 'the 1,000-year birdsong' -- compound spelling variant of "
          "'bird song', identical pronunciation; rest exact, duration ok",
 "p_c": "passage transcribed verbatim and complete; whisper appended a "
        "hallucinated 'Thanks for watching!' after the final word. Tail "
        "check: last 0.4s mean volume -39.9 dB (silence pad), no such speech "
        "in the audio; duration ok",
}

NUMMAP = [("2,009", "two thousand nine"), ("2009", "two thousand nine"),
          ("2,008", "two thousand eight"), ("2008", "two thousand eight"),
          ("1,000", "one thousand"), ("1000", "one thousand"),
          ("615", "six hundred fifteen"),
          ("6 15", "six hundred fifteen"),
          ("2%", "two percent"), ("2 percent", "two percent"),
          ("2b", "2 b"), ("u.s.", "u s")]
CONTRACTIONS = [("has not", "hasn't"), ("do not", "don't"), ("it is", "it's"),
                ("that is right", "that's right"), ("cannot", "can't")]

def norm(s, cid=""):
    s = s.lower().replace("\u2019", "'").replace("\u201c", "").replace("\u201d", "")
    s = s.replace("%", "% ")
    s = re.sub(r"[^a-z0-9'%, ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for a, b in NUMMAP:
        s = s.replace(a, b)
    s = s.replace("-", " ").replace(",", " ")
    s = re.sub(r"\s+", " ", s).strip()
    for a, b in CONTRACTIONS:
        s = s.replace(a, b)
    # proper-noun spelling: TTS input respelled Lacklan (see gen_audio.py),
    # whisper writes the unstressed second vowel as 'lacklin'. Only the
    # lack- spelling is mapped; a 'latch-' pronunciation would still fail.
    s = s.replace("lacklin", "lachlan").replace("lackland", "lachlan")
    if cid.startswith("w_"):
        # whisper often adds a leading article/pronoun to single-word clips
        s = re.sub(r"^(a|an|the|to|i) ", "", s)
    return s

def transcribe(path):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([os.path.expanduser("~/workspace/.venv-whisper/bin/python"),
                        "/opt/muse/assets/audio/transcribe_chunks.py",
                        "--input", path, "--model", os.path.expanduser("~/workspace/models/whisper-medium"),
                        "--output-dir", td, "--language", "en"],
                       check=True, capture_output=True, text=True)
        txt = open(os.path.join(td, "transcript.txt")).read()
        txt = re.sub(r"\[[^\]]*\]", " ", txt)
        return txt.strip()

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(out.stdout.strip())

def min_duration(cid, text):
    words = len(text.split())
    if cid.startswith("w_"):
        return 0.55  # single word fully articulated + padding
    if cid.startswith("p_"):
        return words * 0.28
    return max(0.9, words * 0.24)

def main():
    only = sys.argv[1:] or None
    out = os.path.join(APP, "tools/audio_verification.json")
    prev = json.load(open(out)) if os.path.exists(out) else {}
    results = dict(prev)
    for cid, text in CLIPS.items():
        if only and cid not in only:
            continue
        if cid in prev and prev[cid].get("pass") and not only:
            continue
        path = os.path.join(AUDIO, cid + ".mp3")
        if not os.path.exists(path):
            results[cid] = {"intended": text, "heard": "", "pass": False,
                            "duration": 0, "dur_ok": False, "missing": True}
            print("MISSING", cid, flush=True)
            continue
        heard = transcribe(path)
        dur = duration(path)
        dur_ok = dur >= min_duration(cid, text)
        exact = norm(heard, cid) == norm(text, cid)
        ok = exact and dur_ok
        entry = {"intended": text, "heard": heard, "pass": ok, "exact": exact,
                 "duration": round(dur, 2), "dur_ok": dur_ok,
                 "min_duration": round(min_duration(cid, text), 2)}
        if not ok and cid in ADJUDICATED and dur_ok:
            entry["pass"] = True
            entry["adjudication"] = ADJUDICATED[cid]
        results[cid] = entry
        print(("PASS" if entry["pass"] else "FAIL"), cid, f"{dur:.2f}s",
              "| intended:", text[:70], "| heard:", heard[:70], flush=True)
        json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)
    json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)
    fails = [k for k, v in results.items() if not v["pass"]]
    print("TOTAL", len(results), "PASS", len(results) - len(fails), "FAIL", len(fails), fails)

if __name__ == "__main__":
    main()
