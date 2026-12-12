# -*- coding: utf-8 -*-
"""Option-position audit: load the page N times (default 32), record the
rendered position of the correct answer for every question type, and confirm
the distribution is roughly uniform (Fisher-Yates shuffle at render time).
Expected answers are imported from build_app data; positions are found by
exact option-text match in the DOM. Saves tools/option_position_verification.json.
Run with ~/workspace/.venv-img/bin/python (has playwright)."""
import json, os, sys
from collections import Counter

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")
sys.path.insert(0, os.path.join(APP, "tools"))
import build_app as B  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

LOADS = int(sys.argv[1]) if len(sys.argv) > 1 else 32
URL = "file://" + os.path.join(APP, "index.html")

def fmt(v):
    return str(v) if 2000 <= v <= 2099 else f"{v:,}"

EXPECTED = {
 "main_idea": [B.MAIN_IDEAS[p][1] for p in "ABCDEFG"],
 "voc_meaning": [v[2] for v in B.VOC_MEANING],
 "voc_fill_bank": [v[1] for v in B.VOC_FILL],
 "voc_match_defs": [d for _, d in B.VOC_MATCH],
 "chunk_first_chunk": [c[1][0] for c in B.CHUNKS],
 "read_q": [v[3] for v in B.READ_Q],
 "numbers_options": [fmt(v) for _, v, _ in B.NUMBERS],
 "number_ranking_first": [min(B.NUMBERS, key=lambda x: x[1])[0]],
 "skill_scan": [v[2] for v in B.SCAN_Q],
 "skill_timed_scan": [v[2] for v in B.TIMED_Q],
 "self_q": [v[2] for v in B.SELF_Q],
}
JS_COLLECT = """() => {
 const texts = (sel, inner) => Array.from(document.querySelectorAll(sel)).map(
   c => Array.from(c.querySelectorAll(inner)).map(b => b.textContent));
 return {
  main_idea: texts('.check', '.opt'),
  voc_meaning: texts('#vocmeaning .card', '.opt'),
  voc_fill_bank: texts('#vocfill .card', 'button.chip'),
  voc_match_defs: [Array.from(document.querySelectorAll('#vocmatch .match-def')).map(b => b.textContent)],
  chunk_first_chunk: texts('#chunks .card', '.pool button.chip'),
  read_q: texts('#readq .card', '.opt'),
  numbers_options: texts('#numbers .food', '.grams button'),
  number_ranking_first: [Array.from(document.querySelectorAll('#numrank button')).map(b => b.textContent)],
  skill_scan: texts('#scanq .card', '.opt'),
  skill_timed_scan: texts('#timedscan .card', '.timedopts .opt'),
  self_q: texts('#selfq .card', '.opt'),
 };
}"""

counts = {k: Counter() for k in EXPECTED}
widths = {}
missing = []
# matching definitions share ONE shuffled list, so positions aggregated over
# all 6 definitions are a permutation (trivially uniform). Track each word's
# definition position across loads instead -- that is the real shuffle check.
match_per_word = {w: Counter() for w, _ in B.VOC_MATCH}
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    for load in range(LOADS):
        page.goto(URL)
        page.wait_for_timeout(250)
        dom = page.evaluate(JS_COLLECT)
        for qtype, expected in EXPECTED.items():
            cards = dom[qtype]
            if qtype == "voc_match_defs":
                opts = cards[0]
                widths[qtype] = len(opts)
                for word, definition in B.VOC_MATCH:
                    if definition in opts:
                        match_per_word[word][opts.index(definition)] += 1
                    else:
                        missing.append((load, qtype, definition))
            elif qtype == "number_ranking_first":
                opts = cards[0]
                widths[qtype] = len(opts)
                for ans in expected:
                    if ans in opts:
                        counts[qtype][opts.index(ans)] += 1
                    else:
                        missing.append((load, qtype, ans))
            else:
                assert len(cards) == len(expected), (qtype, len(cards), len(expected))
                for opts, ans in zip(cards, expected):
                    widths[qtype] = len(opts)
                    if ans in opts:
                        counts[qtype][opts.index(ans)] += 1
                    else:
                        missing.append((load, qtype, ans))
    b.close()

CHI2_CRIT = {1: 6.63, 2: 9.21, 3: 11.34, 4: 13.28, 5: 15.09, 6: 16.81, 7: 18.48}  # p=0.01
def chi2(dist):
    e = sum(dist) / len(dist)
    return sum((d - e) ** 2 / e for d in dist) if e else 999.0

report = {"loads": LOADS, "missing": missing, "types": {},
          "uniformity_criterion": "chi-square vs uniform, p>0.01 critical values"}
all_uniform = True
# matching: per-word definition positions across loads
mw = {}
for word, counter in match_per_word.items():
    w = widths["voc_match_defs"]
    dist = [counter.get(i, 0) for i in range(w)]
    mw[word] = dist
    print("voc_match_def[" + word + "]", "dist", dist)
report["types"]["voc_match_defs"] = {
    "options_per_item": widths["voc_match_defs"],
    "samples_per_word": LOADS,
    "per_word_correct_position_distribution": mw,
    "note": "shared shuffled list; per-word positions across loads are the "
            "meaningful check (aggregate over all definitions is a permutation)",
    "roughly_uniform": all(chi2(d) <= CHI2_CRIT[len(d) - 1] for d in mw.values()),
    "per_word_chi2": {w: round(chi2(d), 2) for w, d in mw.items()},
}
all_uniform = all_uniform and report["types"]["voc_match_defs"]["roughly_uniform"]
for qtype, counter in counts.items():
    if qtype == "voc_match_defs":
        continue
    w = widths[qtype]
    total = sum(counter.values())
    dist = [counter.get(i, 0) for i in range(w)]
    expected_each = total / w
    uniform = total > 0 and chi2(dist) <= CHI2_CRIT[w - 1]
    all_uniform = all_uniform and uniform
    report["types"][qtype] = {
        "options_per_item": w, "samples": total,
        "correct_position_distribution": dist,
        "expected_per_position": round(expected_each, 1),
        "roughly_uniform": uniform,
        "chi2": round(chi2(dist), 2), "chi2_critical_p0.01": CHI2_CRIT[w - 1],
    }
    print(qtype, "width", w, "samples", total, "dist", dist,
          "expected~", round(expected_each, 1), "uniform" if uniform else "NOT-UNIFORM")
report["all_roughly_uniform"] = all_uniform
json.dump(report, open(os.path.join(APP, "tools/option_position_verification.json"), "w"),
          indent=1, ensure_ascii=False)
print("LOADS", LOADS, "ALL UNIFORM", all_uniform, "missing", len(missing))
sys.exit(0 if all_uniform and not missing else 1)
