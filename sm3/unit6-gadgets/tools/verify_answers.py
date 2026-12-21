# -*- coding: utf-8 -*-
"""Programmatic answer-word verification for SM3 Unit 6.
Checks the answer WORD itself (never a letter): every answer is in its options
exactly once, options are unique, story answer_word is locatable in the page
lines/options, builder tiles rebuild the sentence, distractor not in sentence,
vocab-check/listen targets exist and are among options, scramble/memory ids
resolve, every icon id exists in build_app.py, every audio id referenced by
content exists in build_clips(). Writes tools/answer_verification.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TASKS, TIME, ACTIONS, PHONICS, TIME_BUILDER, ADVERB_BUILDER,
                     SPELLING, STORY, VOCAB_CHECK, SCRAMBLE, MEMORY_TASKS,
                     LISTEN_GAME, QUIZ, tiles_of, build_clips)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit6-gadgets")
checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": detail})
    if not ok:
        print("FAIL", name, detail)

all_vocab = TASKS + TIME + ACTIONS + PHONICS
ids = [v["id"] for v in all_vocab]
chk("vocab ids unique", len(ids) == len(set(ids)))
by_id = {v["id"]: v for v in all_vocab}
chk("core vocab = textbook 10 gadgets",
    [v["word"] for v in TASKS] == ["lift", "walkie-talkie", "torch", "CD player",
                                   "mp3 player", "mobile phone", "electric fan",
                                   "laptop", "electric toothbrush", "games console"])

build_src = open(os.path.join(APP, "tools/build_app.py")).read()
for v in all_vocab:
    chk(f"icon exists {v['icon']}", f"  {v['icon']}:" in build_src)
for p in STORY:
    chk(f"scene icon scene_{p['scene']}", f"  scene_{p['scene']}:" in build_src)
for b in TIME_BUILDER + ADVERB_BUILDER:
    chk(f"builder pic {b['pic']}", f"  {b['pic']}:" in build_src)
for q in QUIZ:
    if q.get("pic"):
        chk(f"quiz pic {q['pic']}", f"  {q['pic']}:" in build_src)

for i, q in enumerate(QUIZ):
    chk(f"quiz[{i}] answer word in options once",
        q["options"].count(q["answer"]) == 1, q["answer"])
    chk(f"quiz[{i}] options unique", len(set(q["options"])) == len(q["options"]))
    chk(f"quiz[{i}] answer_word matches answer",
        q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
for i, p in enumerate(STORY):
    chk(f"story[{i}] answer in options once", p["options"].count(p["answer"]) == 1)
    chk(f"story[{i}] options unique", len(set(p["options"])) == len(p["options"]))
    hay = " ".join(p["lines"] + [p["answer"]]).lower()
    chk(f"story[{i}] answer_word locatable", p["answer_word"].lower() in hay,
        p["answer_word"])
for i, sp in enumerate(SPELLING):
    chk(f"spelling[{i}] word in options once", sp["options"].count(sp["word"]) == 1)
    chk(f"spelling[{i}] options unique", len(set(sp["options"])) == len(sp["options"]))
for name, group in [("timeBuilder", TIME_BUILDER), ("adverbBuilder", ADVERB_BUILDER)]:
    for i, b in enumerate(group):
        tiles = tiles_of(b["sent"])
        rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?").replace(" ,", ",")
        chk(f"{name}[{i}] tiles rebuild sentence", rebuilt == b["sent"], rebuilt)
        chk(f"{name}[{i}] distractor not a tile",
            b["distractor"] not in [t.strip(",") for t in tiles], b["distractor"])
for name, group in [("vocabCheck", VOCAB_CHECK), ("listenGame", LISTEN_GAME)]:
    for i, r in enumerate(group):
        chk(f"{name}[{i}] target in options once", r["options"].count(r["target"]) == 1)
        chk(f"{name}[{i}] options unique", len(set(r["options"])) == len(r["options"]))
        for o in r["options"]:
            chk(f"{name}[{i}] option id {o} resolves", o in by_id)
for w in SCRAMBLE:
    chk(f"scramble {w} resolves + spells", w in by_id and by_id[w]["word"] == w)
for w in MEMORY_TASKS:
    chk(f"memory {w} resolves", w in by_id)

clips = build_clips()
for r in VOCAB_CHECK + LISTEN_GAME:
    chk(f"audio {r['audio']} in clips", r["audio"] in clips)
for q in QUIZ:
    if q.get("audio"):
        chk(f"audio {q['audio']} in clips", q["audio"] in clips)

# grammar coverage
blob = json.dumps([TIME_BUILDER, ADVERB_BUILDER, QUIZ, STORY], ensure_ascii=False)
for token in ["bigger", "smaller", "cheaper", "more expensive", "the biggest", "the most expensive", "the smallest", "the cheapest"]:
    chk(f"grammar coverage: {token}", token in blob)

fails = [c for c in checks if not c["pass"]]
out = {"total": len(checks), "pass": len(checks) - len(fails),
       "fail": len(fails), "fails": fails, "checks": checks}
json.dump(out, open(os.path.join(APP, "tools/answer_verification.json"), "w"),
          indent=1, ensure_ascii=False)
print("TOTAL", len(checks), "PASS", len(checks) - len(fails), "FAIL", len(fails))
sys.exit(1 if fails else 0)
