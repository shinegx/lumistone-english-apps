# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 6 'People' app.
Every answer is checked by its WORD itself against stems/options/data —
never by option letter/position."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (FACE, FEELINGS, MONTHS, PHONICS, FEEL_BUILDER, BDAY_BUILDER,
                     SPELLING, STORY, VOCAB_CHECK, SCRAMBLE, MEMORY_FEELINGS,
                     LISTEN_GAME, QUIZ, tiles_of, build_clips)

results = []
def check(name, ok, detail=""):
    results.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, detail)

SETS = {"face": FACE, "feelings": FEELINGS, "months": MONTHS, "phonics": PHONICS}
ALL = {}
for name, items in SETS.items():
    for it in items:
        ALL.setdefault(it["id"], it)

# --- core vocabulary sets match the verified unit content (source_notes.md) ---
check("face core 9 words", [f["word"] for f in FACE] ==
      ["eyes", "hair", "ears", "glasses", "nose", "mouth", "cheeks", "chin", "face"])
check("feelings 6 words", [f["word"] for f in FEELINGS] ==
      ["happy", "sad", "angry", "scared", "tired", "excited"])
check("months 12 in order", [m["word"] for m in MONTHS] ==
      ["January", "February", "March", "April", "May", "June", "July",
       "August", "September", "October", "November", "December"])
check("month numbers 1-12", [m["num"] for m in MONTHS] == list(range(1, 13)))
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])

# --- phonics: pattern actually present in the word ---
def pat_ok(word, pat):
    w = word.lower()
    if pat == "a_e":
        return bool(re.search(r"a[^aeiou]e$", w))
    if pat == "ai":
        return "ai" in w
    if pat == "ay":
        return w.endswith("ay")
    return False

for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))

# --- spelling: answer word has the pattern, distractors do not / are not words ---
REAL_WORDS = {"cake", "train", "day", "snail", "plane", "play", "mail", "face",
               "race", "date", "sail", "say", "may", "male", "plain"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer has {sp['pat']}", pat_ok(sp["word"], sp["pat"]))
    for o in sp["options"]:
        if o != sp["word"]:
            check(f"spelling distractor '{o}' is not a real word / wrong pattern",
                  o not in REAL_WORDS and not pat_ok(o, sp["pat"]), o)

# --- builders: tiles reconstruct sentence; grammar truths ---
BE = {"I": "am", "you": "are", "he": "is", "she": "is", "they": "are", "we": "are"}
for b in FEEL_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"feel builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    adj = [f["word"] for f in FEELINGS if f["word"] in low]
    check(f"feel builder has feelings adjective: '{b['sent']}'", len(adj) == 1, str(adj))
    subj = next((t for t in low if t in BE), None)
    be = next((t for t in low if t in ("am", "is", "are")), None)
    if subj and be:
        check(f"feel builder agreement {subj}+{be}: '{b['sent']}'", BE[subj] == be)
    if "i'm" in low:
        check(f"feel builder I'm = I am: '{b['sent']}'", "not" in low)
    check(f"feel builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in low, b["distractor"])

for b in BDAY_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"bday builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    poss = tiles[0]
    expect = "Our" if b["clue"].endswith("and I") else "Their"
    check(f"bday builder '{b['clue']}' -> {poss}", poss == expect, f"expected {expect}")
    check(f"bday builder distractor is the other possessive: '{b['sent']}'",
          b["distractor"] == ("Their" if poss == "Our" else "Our"))
    month = tiles[-2]
    check(f"bday builder month is real: '{b['sent']}'",
          month in [m["word"] for m in MONTHS], month)
    check(f"bday builder pattern: '{b['sent']}'",
          tiles[1:5] == ["birthdays", "are", "in", month])

# --- story: answer in options once; answer_word in answer; supported by page ---
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])

# --- vocab check + listen game: target/options/audio all consistent ---
for label, rounds in [("vocabcheck", VOCAB_CHECK), ("listen", LISTEN_GAME)]:
    for r in rounds:
        ids = {i["id"] for i in SETS[r["set"]]}
        check(f"{label} target in options once: {r['target']}",
              r["options"].count(r["target"]) == 1 and len(set(r["options"])) == 4)
        check(f"{label} options all from {r['set']} set: {r['target']}",
              all(o in ids for o in r["options"]))
        check(f"{label} audio speaks target word: {r['target']}",
              r["audio"] == "w_" + r["target"])

# --- scramble / memory ---
for sid in SCRAMBLE:
    w = ALL[sid]["word"].lower()
    check(f"scramble {sid} word length>=4, letters only",
          len(w) >= 4 and w.isalpha(), w)
check("memory feelings are the 6 feelings",
      sorted(MEMORY_FEELINGS) == sorted(f["id"] for f in FEELINGS))

# --- quiz: answer word checks + specific grammar truths ---
for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic is nose, answer nose",
      QUIZ[0]["pic"] == "face_nose" and QUIZ[0]["answer"] == "nose")
check("quiz q2 audio glasses, answer glasses",
      QUIZ[1]["audio"] == "w_glasses" and QUIZ[1]["answer"] == "glasses")
check("quiz q3 I am not", QUIZ[2]["answer"] == "am")
check("quiz q4 she is", QUIZ[3]["answer"] == "is")
check("quiz q5 they are", QUIZ[4]["answer"] == "are")
check("quiz q6 pic happy, answer happy",
      QUIZ[5]["pic"] == "feel_happy" and QUIZ[5]["answer"] == "happy")
check("quiz q7 calendar 5 = May", QUIZ[6]["pic"] == "month_5" and QUIZ[6]["answer"] == "May")
check("quiz q8 Mia and Tom -> Their", QUIZ[7]["answer"] == "Their")
check("quiz q9 only train has ai",
      [o for o in QUIZ[8]["options"] if "ai" in o] == ["train"] and QUIZ[8]["answer"] == "train")
check("quiz q10 audio October, answer October",
      QUIZ[9]["audio"] == "w_october" and QUIZ[9]["answer"] == "October")
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
check("quiz q11 first game tug of war in story p2",
      "tug of war" in " ".join(STORY[1]["lines"]).lower() and QUIZ[10]["answer"] == "Tug of war.")
check("quiz q12 good loser in story", "good loser" in story_text and QUIZ[11]["answer"] == "loser")

# --- audio manifest coverage: every referenced clip exists in build_clips ---
clips = build_clips()
for r in VOCAB_CHECK + LISTEN_GAME:
    check(f"clip exists {r['audio']}", r["audio"] in clips)
    check(f"clip exists x_{r['target']}", "x_" + r["target"] in clips)
for sid in SCRAMBLE + MEMORY_FEELINGS:
    check(f"clip exists w_{sid}", "w_" + sid in clips)
for sp in SPELLING:
    check(f"clip exists w_{sp['word']}", "w_" + sp["word"] in clips)

out = os.path.expanduser("~/workspace/lumistone-apps/sm2-unit6-people/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
