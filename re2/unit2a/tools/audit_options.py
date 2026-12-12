# -*- coding: utf-8 -*-
"""Option-position audit: load page 32 times, record correct-answer display
position per question type, save tools/option_position_verification.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from build_app import (MAIN_IDEAS, VOC_MEANING, VOC_FILL, VOC_BANK, VOC_MATCH,
                       CHUNKS, READ_Q, NUMBERS, SKILL_Q, SKILL_TIMED, SELF_Q)

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
URL = "file://" + os.path.join(APP, "index.html")
LOADS = 32

# expected correct texts, in DOM item order
EXPECT = {
 "main_idea": [MAIN_IDEAS[p][1] for p in "ABCDEFG"],
 "voc_meaning": [v[2] for v in VOC_MEANING],
 "voc_fill_first": [VOC_FILL[0][1]],
 "match_def_for_first_word": None,  # special-cased below
 "chunk_first_chip": [c[1][0] for c in CHUNKS],
 "read_q": [v[3] for v in READ_Q],
 "numbers": [str(v[1]) for v in NUMBERS],
 "number_rank_first": [sorted(NUMBERS, key=lambda x: x[1])[0][0]],
 "skill": [v[3] for v in SKILL_Q],
 "skill_timed": [v[3] for v in SKILL_TIMED],
 "self_q": [v[2] for v in SELF_Q],
}
MATCH = dict(VOC_MATCH)

JS = r"""
() => {
  const texts = els => Array.from(els).map(e => e.textContent.trim());
  return {
    main_idea: Array.from(document.querySelectorAll('.check')).map(c => texts(c.querySelectorAll('.opt'))),
    voc_meaning: Array.from(document.querySelectorAll('#vocmeaning .card')).map(c => texts(c.querySelectorAll('.opt'))),
    voc_fill: Array.from(document.querySelectorAll('#vocfill .card')).map(c => texts(c.querySelectorAll('.chip'))),
    match_words: texts(document.querySelectorAll('#matchwords .opt')),
    match_defs: texts(document.querySelectorAll('#matchdefs .opt')),
    chunks: Array.from(document.querySelectorAll('#chunks .card')).map(c => texts(c.querySelectorAll('.pool .chip'))),
    read_q: Array.from(document.querySelectorAll('#readq .card')).map(c => texts(c.querySelectorAll('.opt'))),
    numbers: Array.from(document.querySelectorAll('#numbers .numrow')).map(c => texts(c.querySelectorAll('.grams button'))),
    number_rank: texts(document.querySelectorAll('#numrank button')),
    skill: Array.from(document.querySelectorAll('#skillq .card')).map(c => texts(c.querySelectorAll('.opt'))),
    skill_timed: Array.from(document.querySelectorAll('#skilltimed .card')).map(c => texts(c.querySelectorAll('.timed-opts .opt'))),
    self_q: Array.from(document.querySelectorAll('#selfq .card')).map(c => texts(c.querySelectorAll('.opt'))),
  };
}
"""

counts = {}
def record(kind, pos, n_opts):
    counts.setdefault(kind, {"n_options": n_opts, "positions": {}, "samples": 0})
    counts[kind]["positions"][str(pos)] = counts[kind]["positions"].get(str(pos), 0) + 1
    counts[kind]["samples"] += 1

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
                           args=["--no-sandbox"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    for load in range(LOADS):
        page.goto(URL); page.wait_for_timeout(250)
        d = page.evaluate(JS)
        for kind, key in [("main_idea", "main_idea"), ("voc_meaning", "voc_meaning"),
                          ("read_q", "read_q"), ("numbers", "numbers"),
                          ("skill", "skill"), ("skill_timed", "skill_timed"),
                          ("self_q", "self_q")]:
            for opts, ans in zip(d[key], EXPECT[kind]):
                record(kind, opts.index(ans), len(opts))
        # voc fill: every item, bank of 8
        for opts, (_, ans) in zip(d["voc_fill"], VOC_FILL):
            record("voc_fill_bank", opts.index(ans), len(opts))
        # matching: position of correct definition for first displayed word
        first_word = d["match_words"][0]
        record("match_defs", d["match_defs"].index(MATCH[first_word]), len(d["match_defs"]))
        record("match_words_first_is", 0, len(d["match_words"]))  # placeholder removed below
        counts.pop("match_words_first_is", None)
        for opts, ans in zip(d["chunks"], EXPECT["chunk_first_chip"]):
            record(f"chunk_first_chip_of_{len(opts)}", opts.index(ans), len(opts))
        record("number_rank_first", d["number_rank"].index(EXPECT["number_rank_first"][0]), len(d["number_rank"]))
    b.close()

for kind, v in counts.items():
    exp = v["samples"] / v["n_options"]
    v["expected_per_position"] = round(exp, 1)
    v["max_deviation_ratio"] = round(max(abs(v["positions"].get(str(i), 0) - exp) for i in range(v["n_options"])) / exp, 3) if exp else None

out = {"loads": LOADS, "method": "Playwright reload x32; correct-answer display position per item, aggregated by type",
       "types": counts}
json.dump(out, open(os.path.join(APP, "tools/option_position_verification.json"), "w"), indent=1, ensure_ascii=False)
for kind, v in counts.items():
    print(kind, "n_opts", v["n_options"], "samples", v["samples"],
          "positions", [v["positions"].get(str(i), 0) for i in range(v["n_options"])],
          "expected", v["expected_per_position"])
print("saved tools/option_position_verification.json")
