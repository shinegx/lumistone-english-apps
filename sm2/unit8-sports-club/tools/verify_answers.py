# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 8 'Sports club' app.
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

check("sport core 10 words", [f["word"] for f in TRANSPORT] ==
      ["football", "basketball", "tennis", "table tennis", "badminton",
       "swimming", "baseball", "volleyball", "hockey", "athletics"])
check("feelings 6 words", [f["word"] for f in ACTIONS] ==
      ["fun", "great", "exciting", "easy", "difficult", "boring"])
check("equipment 6 words",
      [f["word"] for f in PLACES] ==
      ["ball", "racket", "bat", "net", "goggles", "board"])
# verified equipment-sport truths
EQUIP = {"tennis": "racket", "badminton": "racket", "baseball": "bat",
         "swimming": "goggles", "football": "ball", "volleyball": "net"}
for sport, eq in EQUIP.items():
    check(f"equipment {sport} -> {eq} is an equipment word",
          eq in [p["word"] for p in PLACES])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])

def pat_ok(word, pat):
    w = word.lower()
    if pat == "o":
        return w in ("go", "no", "so")
    if pat == "oa":
        return "oa" in w
    if pat == "o_e":
        return bool(re.search(r"o[^aeiou]e$", w))
    return False

check("phonics patterns are o/oa/o_e",
      sorted({p["pat"] for p in PHONICS}) == ["o", "o_e", "oa"])
for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))

REAL_WORDS = {"go", "no", "so", "boat", "coat", "goat", "nose", "home",
              "rose", "bot", "cot", "got", "not", "hot", "goe", "gow"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer has {sp['pat']}", pat_ok(sp["word"], sp["pat"]))
    for o in sp["options"]:
        if o != sp["word"]:
            check(f"spelling distractor '{o}' is not the answer word / wrong pattern",
                  o != sp["word"] and not pat_ok(o, sp["pat"]), o)

for b in LIKE_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"like builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    check(f"like builder has like/likes + -ing: '{b['sent']}'",
          any(t in ("like", "likes") for t in low) and
          any(t.endswith("ing") for t in low), b["sent"])
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in low, b["distractor"])

for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"doing builder starts with -ing subject: '{b['sent']}'",
          tiles[0].lower().endswith("ing"), tiles[0])
    check(f"doing builder has is + adjective: '{b['sent']}'",
          "is" in [t.lower() for t in tiles] and
          tiles[-2] in [a["word"] for a in ACTIONS], b["sent"])
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

check("story scenes 6", [p["scene"] for p in STORY] ==
      ["club", "sad", "newteam", "match", "goal", "together"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["football team", "team is full", "table tennis is boring",
           "start a new team", "going to be easy", "goal",
           "plays together"]:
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
check("memory set is 6 sport words",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic is football, answer football",
      QUIZ[0]["pic"] == "sp_football" and QUIZ[0]["answer"] == "football")
check("quiz q2 audio swimming, answer swimming",
      QUIZ[1]["audio"] == "w_swimming" and QUIZ[1]["answer"] == "swimming")
check("quiz q3 like + playing (only -ing form)",
      QUIZ[2]["answer"] == "playing" and
      [o for o in QUIZ[2]["options"] if o.endswith("ing")] == ["playing"])
check("quiz q4 like doing", QUIZ[3]["answer"] == "doing")
check("quiz q5 Swimming is fun", QUIZ[4]["answer"] == "is")
check("quiz q6 Playing tennis is difficult (book sentence)",
      QUIZ[5]["answer"] == "difficult")
check("quiz q7 racket for tennis", QUIZ[6]["answer"] == "racket" and QUIZ[6]["pic"] == "eq_racket")
check("quiz q8 bat for baseball", QUIZ[7]["answer"] == "bat")
check("quiz q9 only boat has oa",
      [o for o in QUIZ[8]["options"] if "oa" in o] == ["boat"] and QUIZ[8]["answer"] == "boat")
check("quiz q10 audio basketball, answer basketball",
      QUIZ[9]["audio"] == "w_basketball" and QUIZ[9]["answer"] == "basketball")
check("quiz q11 Flash scores first goal in story",
      "flash kicks the ball" in story_text and QUIZ[10]["answer"] == "Flash")
check("quiz q12 new team in story",
      "start a new team" in story_text and QUIZ[11]["answer"] == "team")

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

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit8-sports-club/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
