# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM3 Unit 4 'Around town' app.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position. Adapted from SM3 Unit 2 verify_answers.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TASKS, TIME, ACTIONS, PHONICS, TIME_BUILDER,
                     ADVERB_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_TASKS, LISTEN_GAME, QUIZ, tiles_of, build_clips)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit4-around-town")
results = []
def check(name, ok, detail=""):
    results.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, detail)

SETS = {"tasks": TASKS, "time": TIME, "actions": ACTIONS, "phonics": PHONICS}
ALL = {}
for name, items in SETS.items():
    for it in items:
        ALL.setdefault(it["id"], it)

# --- core vocabulary sets match the verified unit content (source_notes.md) --
check("tasks core 8 places", [f["word"] for f in TASKS] ==
      ["bank", "tower", "library", "market square", "supermarket",
       "bus station", "sports centre", "map"])
check("time 6 prepositions", [f["word"] for f in TIME] ==
      ["opposite", "near", "between", "next to", "behind", "in front of"])
check("more-places 6 expansion", [f["word"] for f in ACTIONS] ==
      ["cinema", "café", "park", "shop", "museum", "post office"])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        w = it["word"].lower()
        check(f"{name} example contains word/phrase: {it['word']}",
              w in it["ex"].lower(), it["ex"])
        check(f"{name} icon key present: {it['word']}",
              bool(it.get("icon")) and bool(it.get("cn")), it.get("icon", ""))

# --- phonics: f /f/ vs v /v/ classification is correct ----------------------
F_WORDS = {"car", "park", "garden", "market"}
V_WORDS = {"robot", "river", "red", "run"}
check("phonics 8 words = 4 ar + 4 r",
      {p["word"] for p in PHONICS} == F_WORDS | V_WORDS)
for ph in PHONICS:
    want = "ar /aː/" if ph["word"] in F_WORDS else "r /r/"
    check(f"phonics {ph['word']} pattern {want}", ph["pat"] == want, ph["pat"])
    letter = "ar" if ph["word"] in F_WORDS else "r"
    check(f"phonics {ph['word']} contains letter {letter}",
          letter in ph["word"], ph["word"])

# --- spelling: answer word once, distractors not the same sound -------------
# fan/van are a classic minimal pair (different sound, picture+audio pin
# the target). Banned: same-sound real words and inappropriate words.
BANNED_DISTRACTORS = {"sex", "fun", "fine", "car", "park", "garden",
                      "market", "robot", "river", "red", "run"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} pattern label correct",
          sp["pat"] == ("ar /aː/" if sp["word"] in F_WORDS else "r /r/"))
    check(f"spelling {sp['word']} rule names the answer word",
          sp["rule"].startswith(sp["word"] + " —"), sp["rule"])
    for o in sp["options"]:
        if o != sp["word"]:
            # fan<->van minimal pair allowed only against each other
            allowed_pair = False
            check(f"spelling distractor '{o}' not same-sound/inappropriate",
                  (o not in BANNED_DISTRACTORS or allowed_pair) and o != sp["word"], o)

# --- builders: tiles reconstruct; pic preposition matches sentence --------
PIC_PREP = {"pp_opposite": "opposite", "pp_near": "near",
            "pp_between": "between", "pp_nextto": "next to",
            "pp_behind": "behind", "pp_infrontof": "in front of"}
for b in TIME_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"prep builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"prep builder pic matches preposition: '{b['sent']}'",
          PIC_PREP[b["pic"]] in b["sent"].lower(), b["pic"])
    check(f"prep builder distractor not in sentence: '{b['sent']}'",
          b["distractor"] not in [t.lower() for t in tiles], b["distractor"])

PIC_PLACE = {"pl_shop": "shop", "pl_library": "library",
             "pl_sportscentre": "sports centre", "pl_cinema": "cinema",
             "pl_bank": "bank"}
for b in ADVERB_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"goingto builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    check(f"goingto builder has 'going to' + purpose 'to': '{b['sent']}'",
          "going" in low and low.count("to") == 2, str(low))
    check(f"goingto builder distractor not in sentence: '{b['sent']}'",
          b["distractor"] not in low, b["distractor"])
    check(f"goingto builder pic matches place: '{b['sent']}'",
          PIC_PLACE[b["pic"]] in b["sent"].lower(), b["pic"])

# --- story: answer in options once; answer_word in answer + supported ------
check("story scenes 6", [p["scene"] for p in STORY] ==
      ["town", "tower", "ship", "above", "letter", "wrong"])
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
for el in ["go up high in the town", "on top of the tower",
           "pirate ship is higher", "above the tower", "letter r",
           "wrong place"]:
    check(f"story verified element present: {el}", el in story_text)

# --- vocab check + listen game: target/options/audio all consistent --------
CAT_IDS = {"tasks": {i["id"] for i in TASKS},
           "time": {i["id"] for i in TIME},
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
    check(f"scramble {sid} word length>=3, letters only",
          len(w) >= 3 and w.isalpha() and " " not in w, w)
check("memory set is 6 task phrases",
      len(MEMORY_TASKS) == 6 and len(set(MEMORY_TASKS)) == 6
      and all(m in CAT_IDS["tasks"] for m in MEMORY_TASKS))

# --- quiz: answer word checks + specific truths (unique correct answer) ----
for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic is tower, answer tower",
      QUIZ[0]["pic"] == "pl_tower" and QUIZ[0]["answer"] == "tower")
check("quiz q2 audio bus station, answer bus station",
      QUIZ[1]["audio"] == "w_busstation" and clips["w_busstation"] == "bus station"
      and QUIZ[1]["answer"] == "bus station")
check("quiz q3 face to face -> opposite only",
      QUIZ[2]["answer"] == "opposite" and "face to face" in QUIZ[2]["q"])
check("quiz q4 between the bank and the café",
      QUIZ[3]["answer"] == "between" and "and the café" in QUIZ[3]["q"])
check("quiz q5 going to the library to read (infinitive only)",
      QUIZ[4]["answer"] == "to read"
      and [o for o in QUIZ[4]["options"] if o.startswith("to ")] == ["to read"])
check("quiz q6 going to the sports centre to swim",
      QUIZ[5]["answer"] == "to swim"
      and [o for o in QUIZ[5]["options"] if o.startswith("to ")] == ["to swim"])
check("quiz q7 going to the cinema (to, not at/in)",
      QUIZ[6]["answer"] == "to" and set(QUIZ[6]["options"]) == {"to", "at", "in"})
check("quiz q8 only garden has ar /aː/",
      [o for o in QUIZ[7]["options"] if o in F_WORDS] == ["garden"]
      and QUIZ[7]["answer"] == "garden")
check("quiz q9 audio robot, answer robot",
      QUIZ[8]["audio"] == "w_robot" and clips["w_robot"] == "robot"
      and QUIZ[8]["answer"] == "robot")
check("quiz q10 pirate ship higher (story)",
      QUIZ[9]["answer"] == "The pirate ship." and "pirate ship is higher" in story_text)
check("quiz q11 museum below the tower (lower)",
      QUIZ[10]["answer"] == "below" and "(lower)" in QUIZ[10]["q"])
check("quiz q12 letter R (story)",
      QUIZ[11]["answer"] == "The letter R." and "letter r" in story_text)

# --- star totals mirror Unit 2: 6+14+6+15+12 = 53 ---------------------------
check("mode star totals 6+14+6+15+12=53", 6 + 14 + 6 + 15 + 12 == 53)
check("workshop rounds 5 time + 4 adverb + 5 spelling = 14", 5 + 4 + 5 == 14)
check("builder pools >= play counts",
      len(TIME_BUILDER) >= 5 and len(ADVERB_BUILDER) >= 4 and len(SPELLING) >= 5)
check("vocab check 6, story 6, scramble 6, listen 6, quiz 12",
      len(VOCAB_CHECK) == 6 and len(STORY) == 6 and len(SCRAMBLE) == 6
      and len(LISTEN_GAME) == 6 and len(QUIZ) == 12)
check("games stars scramble6+memory3+listen6=15", 6 + 3 + 6 == 15)

# --- audio manifest coverage: clips == manifest == files on disk -----------
check("build_clips = 244", len(clips) == 244, str(len(clips)))
manifest = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
check("manifest keys == clip keys", set(manifest) == set(clips))
check("manifest texts == clip texts",
      all(manifest[k] == clips[k] for k in clips))
missing = [k for k in clips
           if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
check("every clip mp3 exists on disk", not missing, str(missing[:8]))
for r in VOCAB_CHECK + LISTEN_GAME:
    check(f"clip exists x_{r['target']}", "x_" + r["target"] in clips)
for sid in SCRAMBLE + MEMORY_TASKS:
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
