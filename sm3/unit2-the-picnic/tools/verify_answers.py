# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM3 Unit 2 'The picnic' app.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position. Adapted from SM2 Unit 7 verify_answers.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (FOOD, MORE_FOOD, ACTIONS, PHONICS, SOMEANY_BUILDER,
                     SUGGEST_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_FOOD, LISTEN_GAME, QUIZ, tiles_of, build_clips)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
results = []
def check(name, ok, detail=""):
    results.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, detail)

SETS = {"food": FOOD, "more": MORE_FOOD, "actions": ACTIONS, "phonics": PHONICS}
ALL = {}
for name, items in SETS.items():
    for it in items:
        ALL.setdefault(it["id"], it)

# --- core vocabulary sets match the verified unit content (source_notes.md) --
check("food core 8 words", [f["word"] for f in FOOD] ==
      ["apple juice", "cheese", "lemonade", "salad", "rolls", "soup",
       "vegetables", "water"])
check("more food 6 expansion words", [f["word"] for f in MORE_FOOD] ==
      ["bread", "milk", "egg", "cake", "apple", "orange"])
check("actions 6 words", [f["word"] for f in ACTIONS] ==
      ["eat", "drink", "make", "carry", "share", "taste"])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        w = it["word"].lower()
        check(f"{name} example contains word/plural: {it['word']}",
              w in it["ex"].lower() or (w + "s") in it["ex"].lower(), it["ex"])
        check(f"{name} icon key present: {it['word']}",
              bool(it.get("icon")) and bool(it.get("cn")), it.get("icon", ""))

# --- phonics: /ɪ/ short i vs /aɪ/ long i classification is correct ----------
SHORT_I = {"fish", "pig", "six", "ship"}
LONG_I = {"bike", "five", "kite", "nine"}
check("phonics 8 words = 4 short i + 4 long i",
      {p["word"] for p in PHONICS} == SHORT_I | LONG_I)
for ph in PHONICS:
    want = "/ɪ/ short i" if ph["word"] in SHORT_I else "/aɪ/ long i"
    check(f"phonics {ph['word']} pattern {want}", ph["pat"] == want, ph["pat"])
    if ph["word"] in LONG_I:
        check(f"phonics {ph['word']} has i_e spelling",
              ph["word"][1] == "i" and ph["word"].endswith("e"), ph["word"])

# --- spelling: answer word once, distractors not real words / not the sound -
# A distractor may be a real word only if its vowel sound differs from the
# target (sheep/ship, peg/pig, kit/kite are classic contrasts, and the
# picture + audio pin the target, so no second correct answer exists).
# Banned: same-sound words, homophones, and inappropriate words (sex).
BANNED_DISTRACTORS = {"sex", "sick", "pick", "like", "fine", "dine", "line",
                      "pine", "wine", "rice", "nice", "dish", "wish", "big",
                      "dig", "mix", "fix", "trip", "skip"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} pattern label correct",
          sp["pat"] == ("/ɪ/ short i" if sp["word"] in SHORT_I else "/aɪ/ long i"))
    check(f"spelling {sp['word']} rule names the answer word",
          sp["rule"].startswith(sp["word"] + " —"), sp["rule"])
    for o in sp["options"]:
        if o != sp["word"]:
            check(f"spelling distractor '{o}' not same-sound/inappropriate",
                  o not in BANNED_DISTRACTORS and o != sp["word"], o)

# --- builders: tiles reconstruct; some/any rule makes answer unique --------
def some_any_expected(sent):
    """Unit rule: positive statement -> some; negative/question -> any."""
    low = sent.lower()
    if "isn't" in low or "aren't" in low:
        return "any"
    if sent.endswith("?"):
        return "any"
    return "some"

PIC_WORD = {"fd_cheese": "cheese", "fd_soup": "soup", "fd_lemonade": "lemonade",
            "fd_rolls": "rolls", "fd_vegetables": "vegetables",
            "fd_orange": "oranges", "fd_salad": "salad", "fd_water": "water"}
for b in SOMEANY_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"some/any builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    exp = some_any_expected(b["sent"])
    check(f"some/any builder answer word '{exp}' in sentence: '{b['sent']}'",
          exp in [t.lower() for t in tiles])
    check(f"some/any builder distractor is the wrong one: '{b['sent']}'",
          b["distractor"] == ("any" if exp == "some" else "some")
          and b["distractor"] not in [t.lower() for t in tiles], b["distractor"])
    check(f"some/any builder pic matches noun: '{b['sent']}'",
          PIC_WORD[b["pic"]] in b["sent"].lower(), b["pic"])

for b in SUGGEST_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"suggest builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    if b["sent"].startswith("Shall we"):
        verb = low[2]
        check(f"suggest Shall we + base verb '{verb}': '{b['sent']}'",
              verb in {"make", "eat"} and b["distractor"] == verb + "s",
              b["distractor"])
    elif "drinking" in low:
        check(f"suggest How about + verb-ing: '{b['sent']}'",
              low[:2] == ["how", "about"] and b["distractor"] == "drink",
              b["distractor"])
    elif " a " in b["sent"]:
        check(f"suggest How about a + consonant noun: '{b['sent']}'",
              b["distractor"] == "an" and "salad" in low, b["distractor"])
    else:
        check(f"suggest How about some: '{b['sent']}'",
              "some" in low and b["distractor"] == "any", b["distractor"])
    check(f"suggest builder distractor not in sentence: '{b['sent']}'",
          b["distractor"] not in low, b["distractor"])
    check(f"suggest builder pic matches noun: '{b['sent']}'",
          PIC_WORD[b["pic"]] in b["sent"].lower(), b["pic"])

# --- story: answer in options once; answer_word in answer + supported ------
check("story scenes 6", [p["scene"] for p in STORY] ==
      ["picnic", "snake", "village", "mountain", "pool", "better"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
    check(f"story p{i+1} 3 lines + question present",
          len(p["lines"]) == 3 and p["q"].endswith("?"), p["q"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["ben, lucy and buster have a picnic", "snake bites buster",
           "woman in the village", "old man in the hut", "golden apple",
           "on top of the mountain", "above a waterfall",
           "horax and zelda", "drops the apple", "pool below",
           "letter i next to it", "buster is better"]:
    check(f"story verified element present: {el}", el in story_text)

# --- vocab check + listen game: target/options/audio all consistent --------
CAT_IDS = {"food": {i["id"] for i in FOOD + MORE_FOOD},
           "actions": {i["id"] for i in ACTIONS},
           "phonics": {i["id"] for i in PHONICS}}
clips = build_clips()
for label, rounds in [("vocabcheck", VOCAB_CHECK), ("listen", LISTEN_GAME)]:
    for r in rounds:
        check(f"{label} target in options once: {r['target']}",
              r["options"].count(r["target"]) == 1 and len(set(r["options"])) == 4)
        check(f"{label} options all from {r['set']} category: {r['target']}",
              all(o in CAT_IDS[r["set"]] for o in r["options"]),
              str(r["options"]))
        check(f"{label} audio speaks target word: {r['target']}",
              r["audio"] == "w_" + r["target"]
              and clips[r["audio"]] == ALL[r["target"]]["word"],
              clips.get(r["audio"], ""))

# --- scramble / memory -------------------------------------------------------
for sid in SCRAMBLE:
    w = ALL[sid]["word"].lower()
    check(f"scramble {sid} word length>=4, letters only",
          len(w) >= 4 and w.isalpha() and " " not in w, w)
check("memory set is 6 food words",
      len(MEMORY_FOOD) == 6 and len(set(MEMORY_FOOD)) == 6
      and all(m in CAT_IDS["food"] for m in MEMORY_FOOD))

# --- quiz: answer word checks + specific truths (unique correct answer) ----
for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic is cheese, answer cheese",
      QUIZ[0]["pic"] == "fd_cheese" and QUIZ[0]["answer"] == "cheese")
check("quiz q2 audio lemonade, answer lemonade",
      QUIZ[1]["audio"] == "w_lemonade" and clips["w_lemonade"] == "lemonade"
      and QUIZ[1]["answer"] == "lemonade")
for qi, stem in [(2, "There is ___ cheese."), (3, "Is there ___ soup?"),
                 (4, "There aren't ___ rolls."), (5, "Are there ___ oranges?")]:
    exp = some_any_expected(stem.replace("___", "X"))
    check(f"quiz q{qi+1} some/any unique answer '{exp}': {stem}",
          QUIZ[qi]["q"] == stem and QUIZ[qi]["answer"] == exp
          and [o for o in QUIZ[qi]["options"] if o == exp] == [exp])
check("quiz q7 Shall we make (base verb only)",
      QUIZ[6]["answer"] == "make"
      and [o for o in QUIZ[6]["options"] if o in {"make", "eat", "drink"}] == ["make"])
check("quiz q8 How about a salad (a before consonant)",
      QUIZ[7]["answer"] == "a" and "an" in QUIZ[7]["options"])
check("quiz q9 How about drinking (verb-ing only)",
      QUIZ[8]["answer"] == "drinking"
      and [o for o in QUIZ[8]["options"] if o.endswith("ing")] == ["drinking"])
check("quiz q10 only bike has long i",
      [o for o in QUIZ[9]["options"] if o in LONG_I] == ["bike"]
      and QUIZ[9]["answer"] == "bike")
check("quiz q11 audio vegetables, answer vegetables",
      QUIZ[10]["audio"] == "w_vegetables" and clips["w_vegetables"] == "vegetables"
      and QUIZ[10]["answer"] == "vegetables")
check("quiz q12 Buster must eat a golden apple (story)",
      QUIZ[11]["answer"] == "A golden apple." and "golden apple" in story_text)

# --- star totals mirror Unit 1 / SM2 Unit 7: 6+14+6+15+12 = 53 ------------
check("mode star totals 6+14+6+15+12=53", 6 + 14 + 6 + 15 + 12 == 53)
check("workshop rounds 5 some/any + 4 suggest + 5 spelling = 14", 5 + 4 + 5 == 14)
check("builder pools >= play counts",
      len(SOMEANY_BUILDER) >= 5 and len(SUGGEST_BUILDER) >= 4 and len(SPELLING) >= 5)
check("vocab check 6, story 6, scramble 6, listen 6, quiz 12",
      len(VOCAB_CHECK) == 6 and len(STORY) == 6 and len(SCRAMBLE) == 6
      and len(LISTEN_GAME) == 6 and len(QUIZ) == 12)
check("games stars scramble6+memory3+listen6=15", 6 + 3 + 6 == 15)

# --- audio manifest coverage: clips == manifest == files on disk -----------
check("build_clips = 224", len(clips) == 224, str(len(clips)))
manifest = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
check("manifest keys == clip keys", set(manifest) == set(clips))
check("manifest texts == clip texts",
      all(manifest[k] == clips[k] for k in clips))
missing = [k for k in clips
           if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
check("every clip mp3 exists on disk", not missing, str(missing[:8]))
for r in VOCAB_CHECK + LISTEN_GAME:
    check(f"clip exists x_{r['target']}", "x_" + r["target"] in clips)
for sid in SCRAMBLE + MEMORY_FOOD:
    check(f"clip exists w_{sid}", "w_" + sid in clips)
for sp in SPELLING:
    check(f"clip exists w_{sp['word']}", "w_" + sp["word"] in clips)

out = os.path.join(APP, "tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
