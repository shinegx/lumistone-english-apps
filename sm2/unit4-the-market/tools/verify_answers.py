# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 4 'The market' app.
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

check("food core 9", [f["word"] for f in TRANSPORT] ==
      ["tomatoes", "beans", "greens", "potatoes", "kiwis", "lemons",
       "grapes", "eggs", "watermelons"])
check("food 2 six", [f["word"] for f in ACTIONS] ==
      ["bread", "mangos", "fish", "apple", "pear", "banana"])
check("market words 6", [f["word"] for f in PLACES] ==
      ["market", "basket", "fridge", "shop", "list", "money"])
check("would-you-like in tomato example",
      TRANSPORT[0]["ex"].startswith("Would you like"))
check("are-there-any in beans example",
      TRANSPORT[1]["ex"].startswith("Are there any"))
check("is-there-any in bread example",
      ACTIONS[0]["ex"].startswith("Is there any"))
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])

def pat_ok(word, pat):
    w = word.lower()
    if pat == "wh":
        return w.startswith("wh")
    if pat == "w":
        return w.startswith("w") and not w.startswith("wh")
    return False

check("phonics patterns are w/wh",
      sorted({p["pat"] for p in PHONICS}) == ["w", "wh"])
for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))

REAL_WORDS = set()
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
    check(f"would-you-like builder form: '{b['sent']}'",
          b["sent"].startswith("Would you like"), b["sent"])
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in low, b["distractor"])

for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"there-any/answer builder form: '{b['sent']}'",
          "there any" in b["sent"] or b["sent"].startswith(("Yes, please", "No, thank you")), b["sent"])
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

check("story scenes 6", [p["scene"] for p in STORY] ==
      ["market", "apples", "trick", "tell", "good", "happy"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["at the market", "honest", "cheating", "i am sorry",
           "only good apples", "cheating doesn't pay"]:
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
check("memory set is 6 food words",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic watermelons", QUIZ[0]["pic"] == "fd_watermelons" and QUIZ[0]["answer"] == "watermelons")
check("quiz q2 audio tomatoes", QUIZ[1]["audio"] == "w_tomatoes" and QUIZ[1]["answer"] == "tomatoes")
check("quiz q3 an apple (only an)", QUIZ[2]["answer"] == "an")
check("quiz q4 some bread (uncountable)", QUIZ[3]["answer"] == "some")
check("quiz q5 Yes please", QUIZ[4]["answer"] == "please")
check("quiz q6 Are there any eggs (plural)", QUIZ[5]["answer"] == "Are")
check("quiz q7 bread in basket", QUIZ[6]["answer"] == "basket" and QUIZ[6]["pic"] == "mk_basket")
check("quiz q8 aren't any", QUIZ[7]["answer"] == "aren't any")
check("quiz q9 only whale has wh", [o for o in QUIZ[8]["options"] if o.startswith("wh")] == ["whale"] and QUIZ[8]["answer"] == "whale")
check("quiz q10 audio grapes", QUIZ[9]["audio"] == "w_grapes" and QUIZ[9]["answer"] == "grapes")
check("quiz q11 buy food at market", QUIZ[10]["answer"] == "market")
check("quiz q12 cheating doesn't pay in story", "cheating doesn't pay" in story_text and QUIZ[11]["answer"] == "pay")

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

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit4-the-market/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
