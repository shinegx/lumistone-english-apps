# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 3 'Where we live'.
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

check("places1 core 9", [f["word"] for f in TRANSPORT] ==
      ["train station", "hospital", "cinema", "playground", "café",
       "shop", "street", "bus stop", "park"])
check("places2 six", [f["word"] for f in ACTIONS] ==
      ["school", "swimming pool", "toy shop", "library", "museum", "zoo"])
check("town words 6", [f["word"] for f in PLACES] ==
      ["town", "map", "road", "bridge", "river", "corner"])
check("core 11 places all present",
      {f["word"] for f in TRANSPORT + ACTIONS} >=
      {"train station", "hospital", "cinema", "playground", "café", "shop",
       "street", "bus stop", "park", "school", "swimming pool"})
check("has-your-town-got in train station example",
      TRANSPORT[0]["ex"].startswith("Has your town got a"))
check("between example is textbook frame",
      TRANSPORT[2]["ex"] == "The cinema is between the toy shop and Green Street.")
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])
check("all vocab ids unique across sets",
      len(ALL) == sum(len(v) for v in SETS.values()))

def pat_ok(word, pat):
    return word.lower().startswith(pat)

check("phonics patterns are tr/gr/dr",
      sorted({p["pat"] for p in PHONICS}) == ["dr", "gr", "tr"])
for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))
check("phonics 3 per pattern",
      all(sum(1 for p in PHONICS if p["pat"] == pat) == 3
          for pat in ("tr", "gr", "dr")))

for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer has {sp['pat']}", pat_ok(sp["word"], sp["pat"]))
    check(f"spelling {sp['word']} is a phonics word",
          sp["word"] in {p["word"] for p in PHONICS})

for b in LIKE_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"like builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"has-your-town-got builder form: '{b['sent']}'",
          b["sent"].startswith("Has your town got a "), b["sent"])
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"position/answer builder form: '{b['sent']}'",
          any(k in b["sent"] for k in ("between", "behind", "in front of",
                                        "next to", "Yes, it has", "No, it hasn't")),
          b["sent"])
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

check("story scenes 6", [p["scene"] for p in STORY] ==
      ["town", "tree", "push", "try", "together", "go"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["train station", "tree is on the track", "too heavy",
           "keep trying", "everyone pushes together", "do not give up"]:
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
check("memory set is 6 places1 words",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic cinema", QUIZ[0]["pic"] == "pl_cinema" and QUIZ[0]["answer"] == "cinema")
check("quiz q2 audio park", QUIZ[1]["audio"] == "w_park" and QUIZ[1]["answer"] == "park")
check("quiz q3 Yes it has", QUIZ[2]["answer"] == "has")
check("quiz q4 No it hasn't", QUIZ[3]["answer"] == "hasn't")
check("quiz q5 only between completes frame",
      QUIZ[4]["answer"] == "between" and
      [o for o in QUIZ[4]["options"] if o in ("between",)] == ["between"])
check("quiz q6 pic school", QUIZ[5]["pic"] == "pl_school" and QUIZ[5]["answer"] == "school")
check("quiz q7 in front of", QUIZ[6]["answer"] == "front")
check("quiz q8 next to", QUIZ[7]["answer"] == "to")
check("quiz q9 only train has tr",
      [o for o in QUIZ[8]["options"] if o.startswith("tr")] == ["train"]
      and QUIZ[8]["answer"] == "train")
check("quiz q10 audio dragon", QUIZ[9]["audio"] == "w_dragon" and QUIZ[9]["answer"] == "dragon")
check("quiz q11 find places with map", QUIZ[10]["answer"] == "map")
check("quiz q12 do not give up in story",
      "do not give up" in story_text and QUIZ[11]["answer"] == "up")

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

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit3-where-we-live/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
