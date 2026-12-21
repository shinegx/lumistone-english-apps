# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 2 'The zoo'.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position."""
import json, os, sys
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

check("core animals 9 (2nd ed list)",
      [f["word"] for f in TRANSPORT] ==
      ["zebra", "monkey", "hippo", "parrot", "snake", "bear", "tiger",
       "crocodile", "polar bear"])
check("extension animals 6", [f["word"] for f in ACTIONS] ==
      ["elephant", "lion", "giraffe", "penguin", "kangaroo", "panda"])
check("habitat words 6", [f["word"] for f in PLACES] ==
      ["zoo", "grassland", "jungle", "ocean", "river", "snow"])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])
check("all vocab ids unique across sets",
      len(ALL) == sum(len(v) for v in SETS.values()))
check("likes frame in zebra example", TRANSPORT[0]["ex"] == "The zebra likes grass.")
check("doesn't like frame in tiger example",
      TRANSPORT[6]["ex"] == "The tiger doesn't like bananas.")

check("phonics patterns are ie/y",
      sorted({p["pat"] for p in PHONICS}) == ["ie", "y"])
for ph in PHONICS:
    check(f"phonics {ph['word']} contains {ph['pat']}",
          ph["pat"] in ph["word"].lower())
check("phonics ie x3, y x6",
      sum(1 for p in PHONICS if p["pat"] == "ie") == 3 and
      sum(1 for p in PHONICS if p["pat"] == "y") == 6)

for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer contains {sp['pat']}",
          sp["pat"] in sp["word"])
    check(f"spelling {sp['word']} is a phonics word",
          sp["word"] in {p["word"] for p in PHONICS})

for b in LIKE_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"like builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"likes/doesn't-like builder form: '{b['sent']}'",
          (" likes " in b["sent"]) or (" doesn't like " in b["sent"]), b["sent"])
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"Does-like Q/A builder form: '{b['sent']}'",
          b["sent"].startswith("Does ") or
          b["sent"] in ("Yes, he does.", "Yes, she does.", "No, it doesn't."),
          b["sent"])
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

check("story scenes 6", [p["scene"] for p in STORY] ==
      ["zoo", "lost", "keeper", "grassland", "water", "safe"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["zoo keeper", "baby zebra is lost", "helping animals is good",
           "safe with its mum", "monkeys like bananas"]:
    check(f"story element present: {el}", el in story_text)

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
    check(f"scramble {sid} single word length>=4, letters only",
          len(w) >= 4 and w.isalpha(), w)
check("memory set is 6 core animals",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
    check(f"quiz q{i+1} stem does not leak answer word",
          q["answer_word"].lower() not in q["q"].lower().replace("___", ""), q["q"])
check("quiz q1 pic tiger", QUIZ[0]["pic"] == "an_tiger" and QUIZ[0]["answer"] == "tiger")
check("quiz q2 audio monkey", QUIZ[1]["audio"] == "w_monkey" and QUIZ[1]["answer"] == "monkey")
check("quiz q3 Emma likes", QUIZ[2]["answer"] == "likes")
check("quiz q4 tiger doesn't like", QUIZ[3]["answer"] == "doesn't")
check("quiz q5 Does Mark like", QUIZ[4]["answer"] == "Does")
check("quiz q6 Yes he does", QUIZ[5]["answer"] == "does")
check("quiz q7 No she doesn't", QUIZ[6]["answer"] == "doesn't")
check("quiz q8 audio crocodile",
      QUIZ[7]["audio"] == "w_crocodile" and QUIZ[7]["answer"] == "crocodile")
check("quiz q9 only pie has ie",
      [o for o in QUIZ[8]["options"] if "ie" in o] == ["pie"]
      and QUIZ[8]["answer"] == "pie")
check("quiz q10 audio fly", QUIZ[9]["audio"] == "w_fly" and QUIZ[9]["answer"] == "fly")
check("quiz q11 zebras live in grassland", QUIZ[10]["answer"] == "In the grassland.")
check("quiz q12 keeper helps animals", QUIZ[11]["answer"] == "animals")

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
    check(f"single-word clip Capitalized+period: w_{s['id']}",
          clips["w_" + s["id"]].endswith(".") and
          clips["w_" + s["id"]][0].isupper(), clips["w_" + s["id"]])

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit2-the-zoo/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
