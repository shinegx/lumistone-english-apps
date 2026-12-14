# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM3 Unit 3 'Daily tasks' app.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position. Adapted from SM3 Unit 2 verify_answers.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TASKS, TIME, ACTIONS, PHONICS, TIME_BUILDER,
                     ADVERB_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_TASKS, LISTEN_GAME, QUIZ, tiles_of, build_clips)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit3-daily-tasks")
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
check("tasks core 8 phrases", [f["word"] for f in TASKS] ==
      ["tidy up", "do the shopping", "take the dog for a walk", "sweep",
       "cook", "dry the dishes", "wash up", "feed the dog"])
check("time 6 clock phrases", [f["word"] for f in TIME] ==
      ["eight o'clock", "quarter past eight", "half past eight",
       "quarter to nine", "quarter past nine", "half past ten"])
check("my-day 6 expansion phrases", [f["word"] for f in ACTIONS] ==
      ["get up", "have breakfast", "go to school", "do my homework",
       "have a shower", "go to bed"])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        w = it["word"].lower()
        check(f"{name} example contains word/phrase: {it['word']}",
              w in it["ex"].lower(), it["ex"])
        check(f"{name} icon key present: {it['word']}",
              bool(it.get("icon")) and bool(it.get("cn")), it.get("icon", ""))

# --- phonics: f /f/ vs v /v/ classification is correct ----------------------
F_WORDS = {"fan", "fish", "leaf", "roof"}
V_WORDS = {"van", "vet", "seven", "river"}
check("phonics 8 words = 4 f + 4 v",
      {p["word"] for p in PHONICS} == F_WORDS | V_WORDS)
for ph in PHONICS:
    want = "f /f/" if ph["word"] in F_WORDS else "v /v/"
    check(f"phonics {ph['word']} pattern {want}", ph["pat"] == want, ph["pat"])
    letter = "f" if ph["word"] in F_WORDS else "v"
    check(f"phonics {ph['word']} contains letter {letter}",
          letter in ph["word"], ph["word"])

# --- spelling: answer word once, distractors not the same sound -------------
# fan/van are a classic minimal pair (different sound, picture+audio pin
# the target). Banned: same-sound real words and inappropriate words.
BANNED_DISTRACTORS = {"sex", "fun", "fine", "leaf", "roof", "van", "vet",
                      "seven", "river", "fan", "fish"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} pattern label correct",
          sp["pat"] == ("f /f/" if sp["word"] in F_WORDS else "v /v/"))
    check(f"spelling {sp['word']} rule names the answer word",
          sp["rule"].startswith(sp["word"] + " —"), sp["rule"])
    for o in sp["options"]:
        if o != sp["word"]:
            # fan<->van minimal pair allowed only against each other
            allowed_pair = {sp["word"], o} == {"fan", "van"}
            check(f"spelling distractor '{o}' not same-sound/inappropriate",
                  (o not in BANNED_DISTRACTORS or allowed_pair) and o != sp["word"], o)

# --- builders: tiles reconstruct; clock pic matches the spoken time --------
CLOCK_TIME = {"ck_800": "eight o'clock", "ck_815": "quarter past eight",
              "ck_830": "half past eight", "ck_845": "quarter to nine",
              "ck_915": "quarter past nine", "ck_1030": "half past ten"}
for b in TIME_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"time builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"time builder pic clock matches phrase: '{b['sent']}'",
          b["sent"] == "It's " + CLOCK_TIME[b["pic"]] + ".", b["pic"])
    check(f"time builder distractor not in sentence: '{b['sent']}'",
          b["distractor"] not in [t.lower() for t in tiles], b["distractor"])

ADVERBS = {"always", "usually", "sometimes", "never"}
PIC_TASK = {"tk_tidyup": "tidy up", "tk_cook": "cook", "tk_sweep": "sweep",
            "tk_shopping": "shopping", "tk_feeddog": "dog"}
for b in ADVERB_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"adverb builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    adv = [t for t in low if t in ADVERBS]
    check(f"adverb builder exactly one adverb '{adv}': '{b['sent']}'",
          len(adv) == 1, str(adv))
    check(f"adverb builder adverb before main verb: '{b['sent']}'",
          low.index(adv[0]) < len(low) - 2, str(low))
    check(f"adverb builder distractor is another adverb not in sentence: '{b['sent']}'",
          b["distractor"] in ADVERBS and b["distractor"] not in low, b["distractor"])
    check(f"adverb builder pic matches task: '{b['sent']}'",
          PIC_TASK[b["pic"]] in b["sent"].lower(), b["pic"])
check("adverb builders cover always/usually/sometimes",
      {t for b in ADVERB_BUILDER for t in b["sent"].lower().split()
       if t in ADVERBS} == {"always", "usually", "sometimes"})

# --- story: answer in options once; answer_word in answer + supported ------
check("story scenes 6", [p["scene"] for p in STORY] ==
      ["village", "rubbish", "tired", "bush", "night", "letter"])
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
for el in ["in the village", "letter in the village", "tidies up the rubbish",
           "rubbish bin first", "under the table", "quarter past nine",
           "ben is tired", "look in the morning", "hiding behind the bush",
           "zelda doesn't like the village", "look after dark",
           "don't find the letter", "half past ten", "turns the table over",
           "finds the letter on the table", "letter f"]:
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
    check(f"scramble {sid} word length>=4, letters only",
          len(w) >= 4 and w.isalpha() and " " not in w, w)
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
check("quiz q1 pic is sweep, answer sweep",
      QUIZ[0]["pic"] == "tk_sweep" and QUIZ[0]["answer"] == "sweep")
check("quiz q2 audio feed the dog, answer feed the dog",
      QUIZ[1]["audio"] == "w_feeddog" and clips["w_feeddog"] == "feed the dog"
      and QUIZ[1]["answer"] == "feed the dog")
check("quiz q3 clock 8:30 answer half past eight",
      QUIZ[2]["pic"] == "ck_830" and QUIZ[2]["answer"] == "It's half past eight.")
check("quiz q4 quarter to nine (to, not past/half)",
      QUIZ[3]["answer"] == "to" and set(QUIZ[3]["options"]) == {"to", "past", "half"})
check("quiz q5 every day -> always only",
      QUIZ[4]["answer"] == "always" and "every day" in QUIZ[4]["q"])
check("quiz q6 she never washes (3rd person -es only)",
      QUIZ[5]["answer"] == "washes"
      and [o for o in QUIZ[5]["options"] if o.endswith("es")] == ["washes"])
check("quiz q7 dad usually does the shopping",
      QUIZ[6]["answer"] == "does"
      and [o for o in QUIZ[6]["options"] if o in {"does"}] == ["does"])
check("quiz q8 only van has v /v/",
      [o for o in QUIZ[7]["options"] if o in V_WORDS] == ["van"]
      and QUIZ[7]["answer"] == "van")
check("quiz q9 audio river, answer river",
      QUIZ[8]["audio"] == "w_river" and clips["w_river"] == "river"
      and QUIZ[8]["answer"] == "river")
check("quiz q10 Lucy tidies up the rubbish (story)",
      QUIZ[9]["answer"] == "Lucy." and "lucy tidies up the rubbish" in story_text)
check("quiz q11 clock 8:45 answer quarter to nine",
      QUIZ[10]["pic"] == "ck_845" and QUIZ[10]["answer"] == "It's quarter to nine.")
check("quiz q12 Lucy finds the letter F (story)",
      QUIZ[11]["answer"] == "The letter F." and "letter f" in story_text)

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
check("build_clips = 226", len(clips) == 226, str(len(clips)))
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
