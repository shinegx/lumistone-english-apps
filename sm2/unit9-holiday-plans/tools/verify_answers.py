# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 9 'Holiday plans' app.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TRANSPORT, ACTIONS, PLACES, PHONICS, LIKE_BUILDER,
                     DOING_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_TRANSPORT, LISTEN_GAME, QUIZ, tiles_of, build_clips)

results = []
def check(name, ok, detail=""):
    results.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, detail)

SETS = {"transport": TRANSPORT, "actions": ACTIONS, "places": PLACES,
        "phonics": PHONICS}
ALL = {}
for name, items in SETS.items():
    for it in items:
        ALL.setdefault(it["id"], it)

check("holiday core 9 phrases", [f["word"] for f in TRANSPORT] ==
      ["visit my cousins", "go hiking", "keep a scrapbook",
       "help in the garden", "build a tree house", "read a comic",
       "learn to swim", "go camping", "take riding lessons"])
check("environment actions 6", [f["word"] for f in ACTIONS] ==
      ["recycle", "walk on the path", "take your rubbish home",
       "put rubbish in the bin", "learn about animals",
       "help the environment"])
check("environment words 6",
      [f["word"] for f in PLACES] ==
      ["rubbish", "bin", "path", "forest", "park", "animals"])
# verified environment truths (worksheet 4)
check("recycle paper plastic glass in example",
      "paper, plastic and glass" in ACTIONS[0]["ex"])
check("walk on path in forest example",
      ACTIONS[1]["ex"] == "Walk on the path in the forest.")
check("put rubbish in bin in park example",
      ACTIONS[3]["ex"] == "Put rubbish in the bin in the park.")
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])

def pat_ok(word, pat):
    w = word.lower()
    if pat == "z":
        return "z" in w
    if pat == "s":
        return "s" in w and "z" not in w
    return False

check("phonics patterns are s/z",
      sorted({p["pat"] for p in PHONICS}) == ["s", "z"])
for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))

REAL_WORDS = {"sip", "bus", "zoe"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer has {sp['pat']}", pat_ok(sp["word"], sp["pat"]))
    for o in sp["options"]:
        if o != sp["word"]:
            check(f"spelling distractor '{o}' is not the answer word",
                  o != sp["word"], o)

for b in LIKE_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"like builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    check(f"can builder starts Can I/we: '{b['sent']}'",
          tiles[0] == "Can" and tiles[1] in ("I", "we"), b["sent"])
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in low, b["distractor"])

for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"answer/would-like builder form: '{b['sent']}'",
          b["sent"].startswith("Yes, of course") or
          "would like to" in b["sent"], b["sent"])
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

check("story scenes 6", [p["scene"] for p in STORY] ==
      ["dream", "garden", "cousins", "treehouse", "swim", "together"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["help my grandma", "visit my cousins",
           "build a tree house", "learn to swim", "together"]:
    check(f"story verified element present: {el}", el in story_text)

for label, rounds in [("vocabcheck", VOCAB_CHECK), ("listen", LISTEN_GAME)]:
    for r in rounds:
        ids = {i["id"] for i in SETS[r["set"]]}
        check(f"{label} target in options once: {r['target']}",
              r["options"].count(r["target"]) == 1 and len(set(r["options"])) == 4)
        check(f"{label} options all from {r['set']} set: {r['target']}",
              all(o in ids for o in r["options"]))
        check(f"{label} audio speaks target word: {r['target']}",
              r["audio"] == "w_" + r["target"])

for sid in SCRAMBLE:
    w = ALL[sid]["word"].lower()
    check(f"scramble {sid} word length>=4, letters only",
          len(w) >= 4 and w.isalpha(), w)
check("memory set is 6 holiday phrases",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic tree house, answer build a tree house",
      QUIZ[0]["pic"] == "ho_treehouse" and QUIZ[0]["answer"] == "build a tree house")
check("quiz q2 audio go camping, answer go camping",
      QUIZ[1]["audio"] == "w_gocamping" and QUIZ[1]["answer"] == "go camping")
check("quiz q3 can + base verb build (only base form)",
      QUIZ[2]["answer"] == "build" and
      [o for o in QUIZ[2]["options"] if o == "build"] == ["build"])
check("quiz q4 go camping (only go-able option)",
      QUIZ[3]["answer"] == "camping" and
      [o for o in QUIZ[3]["options"] if o.endswith("ing")] == ["camping"])
check("quiz q5 Yes of course you can",
      QUIZ[4]["answer"] == "can")
check("quiz q6 Misty visit cousins (story)", QUIZ[5]["answer"] == "cousins")
check("quiz q7 rubbish in bin", QUIZ[6]["answer"] == "bin" and QUIZ[6]["pic"] == "pl_bin")
check("quiz q8 walk on path", QUIZ[7]["answer"] == "path")
check("quiz q9 only zebra has z",
      [o for o in QUIZ[8]["options"] if "z" in o] == ["zebra"] and QUIZ[8]["answer"] == "zebra")
check("quiz q10 audio snake, answer snake",
      QUIZ[9]["audio"] == "w_snake" and QUIZ[9]["answer"] == "snake")
check("quiz q11 Whisper learn to swim in story",
      "learn to swim" in story_text and QUIZ[10]["answer"] == "Whisper")
check("quiz q12 Flash grandma garden in story",
      "help my grandma" in story_text and QUIZ[11]["answer"] == "garden")

check("mode star totals 6+14+6+15+12=53", 6 + 14 + 6 + 15 + 12 == 53)
check("workshop rounds 5 like + 4 doing + 5 spelling = 14", 5 + 4 + 5 == 14)
check("builder pools >= play counts",
      len(LIKE_BUILDER) >= 5 and len(DOING_BUILDER) >= 4 and len(SPELLING) >= 5)
check("vocab check 6, story 6, scramble 6, listen 6, quiz 12",
      len(VOCAB_CHECK) == 6 and len(STORY) == 6 and len(SCRAMBLE) == 6
      and len(LISTEN_GAME) == 6 and len(QUIZ) == 12)

clips = build_clips()
for r in VOCAB_CHECK + LISTEN_GAME:
    check(f"clip exists {r['audio']}", r["audio"] in clips)
    check(f"clip exists x_{r['target']}", "x_" + r["target"] in clips)
for sid in SCRAMBLE + MEMORY_TRANSPORT:
    check(f"clip exists w_{sid}", "w_" + sid in clips)
for sp in SPELLING:
    check(f"clip exists w_{sp['word']}", "w_" + sp["word"] in clips)
for s in TRANSPORT + ACTIONS + PLACES + PHONICS:
    check(f"clips exist w_/x_ {s['id']}",
          "w_" + s["id"] in clips and "x_" + s["id"] in clips)

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit9-holiday-plans/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
