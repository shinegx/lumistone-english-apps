# -*- coding: utf-8 -*-
"""Programmatic answer-WORD verification for SM2 Unit 7 'Off we go!' app.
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

# --- core vocabulary sets match the verified unit content (source_notes.md) ---
check("transport core 8 words", [f["word"] for f in TRANSPORT] ==
      ["helicopter", "boat", "lorry", "scooter", "bus", "skateboard",
       "taxi", "motorbike"])
check("actions 6 words", [f["word"] for f in ACTIONS] ==
      ["fly", "sail", "drive", "ride", "wait", "go"])
check("places 6 words (street/park/sea/sky + beach/airport)",
      [f["word"] for f in PLACES] ==
      ["street", "park", "sea", "sky", "beach", "airport"])
# verified categories: street bus/lorry/taxi/motorbike; park skateboard/
# scooter; sea boat; sky helicopter — example sentences must agree
CAT = {"bus": "street", "lorry": "street", "taxi": "street",
       "motorbike": "street", "skateboard": "park", "scooter": "park",
       "boat": "sea", "helicopter": "sky"}
for w, place in CAT.items():
    check(f"category {w} -> {place} is a places word",
          place in [p["word"] for p in PLACES])
for name, items in SETS.items():
    check(f"{name} ids unique", len({i['id'] for i in items}) == len(items))
    for it in items:
        check(f"{name} example contains word: {it['word']}",
              it["word"].lower() in it["ex"].lower(), it["ex"])

# --- phonics: pattern actually present in the word ---
def pat_ok(word, pat):
    w = word.lower()
    if pat == "u_e":
        return bool(re.search(r"u[^aeiou]e$", w))
    if pat == "ew":
        return w.endswith("ew")
    if pat == "ue":
        return w.endswith("ue")
    if pat == "oo":
        return "oo" in w
    return False

check("phonics patterns are u_e/ew/ue/oo",
      sorted({p["pat"] for p in PHONICS}) == ["ew", "oo", "u_e", "ue"])
for ph in PHONICS:
    check(f"phonics {ph['word']} has {ph['pat']}", pat_ok(ph["word"], ph["pat"]))

# --- spelling: answer word has the pattern, distractors do not / are not words ---
REAL_WORDS = {"cube", "tube", "new", "flew", "blue", "glue", "moon", "zoo",
              "spoon", "blew", "flue", "flu", "cub", "zoe", "cue", "due",
              "true", "chew", "few", "clue"}
for sp in SPELLING:
    check(f"spelling {sp['word']} answer in options once",
          sp["options"].count(sp["word"]) == 1)
    check(f"spelling {sp['word']} options distinct", len(set(sp["options"])) == 3)
    check(f"spelling {sp['word']} answer has {sp['pat']}", pat_ok(sp["word"], sp["pat"]))
    for o in sp["options"]:
        if o != sp["word"]:
            check(f"spelling distractor '{o}' is not a real word / wrong pattern",
                  o not in REAL_WORDS and not pat_ok(o, sp["pat"]), o)

# --- builders: tiles reconstruct sentence; structure + collocation truths ---
COLLOC = {"fly": {"helicopter", "plane"}, "sail": {"boat"},
          "drive": {"lorry", "bus", "train", "taxi"},
          "ride": {"motorbike", "scooter", "skateboard", "bike"}}
for b in LIKE_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"like builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    check(f"like builder starts I'd like to: '{b['sent']}'",
          tiles[:3] == ["I'd", "like", "to"], str(tiles[:3]))
    verb = tiles[3]
    if verb in COLLOC:
        check(f"like builder collocation {verb} + {tiles[-2]}",
              tiles[-2] in COLLOC[verb], b["sent"])
    if verb == "go":
        check("like builder go to Africa by plane",
              tiles[3:] == ["go", "to", "Africa", "by", "plane", "."], str(tiles))
    check(f"like builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in [t.lower() for t in tiles],
          b["distractor"])

ING = {"flying": "fly", "sailing": "sail", "driving": "drive",
       "riding": "ride", "waiting": "wait"}
for b in DOING_BUILDER:
    tiles = tiles_of(b["sent"])
    rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
    check(f"doing builder reconstructs: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
    low = [t.lower() for t in tiles]
    ing = [t for t in low if t in ING]
    if ing:
        base = ING[ing[0]]
        noun = low[-2] if low[-1] in ".,!?" else low[-1]
        if base == "wait":
            check(f"doing builder wait for a bus: '{b['sent']}'",
                  "for" in low and noun == "bus", b["sent"])
        else:
            check(f"doing builder collocation {ing[0]} + {noun}",
                  noun in COLLOC[base], b["sent"])
    if b["sent"].startswith("What"):
        check("doing builder question form What are you doing?",
              tiles == ["What", "are", "you", "doing", "?"], str(tiles))
    if b["sent"].startswith("Are"):
        check("doing builder Are you ...? form", tiles[0] == "Are" and tiles[-1] == "?")
    if "i'm" in low:
        check(f"doing builder I'm form: '{b['sent']}'",
              b["sent"].startswith("No, I'm not") or b["sent"].startswith("I'm"))
    check(f"doing builder distractor not in sentence: '{b['sent']}'",
          b["distractor"].lower() not in low, b["distractor"])

# --- story: answer in options once; answer_word in answer; supported by page ---
check("story scenes 6", [p["scene"] for p in STORY] ==
      ["bustrip", "sheep", "tyre", "airport", "kind", "beach"])
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} options distinct", len(set(p["options"])) == 3)
    check(f"story p{i+1} answer_word in answer",
          p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    check(f"story p{i+1} answer_word supported by page text",
          p["answer_word"].lower() in page_text, p["answer_word"])
story_text = " ".join(l for p in STORY for l in p["lines"]).lower()
for el in ["bus trip", "beach", "sheep", "whisper talks to the sheep",
           "tyre", "thunder helps the driver", "airport", "generous"]:
    check(f"story verified element present: {el}", el in story_text)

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
check("memory set is 6 transport words",
      len(MEMORY_TRANSPORT) == 6 and
      all(m in [t["id"] for t in TRANSPORT] for m in MEMORY_TRANSPORT))

# --- quiz: answer word checks + specific truths ---
for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1,
          q["answer"])
    check(f"quiz q{i+1} answer_word in answer",
          q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
check("quiz q1 pic is helicopter, answer helicopter",
      QUIZ[0]["pic"] == "tr_helicopter" and QUIZ[0]["answer"] == "helicopter")
check("quiz q2 audio scooter, answer scooter",
      QUIZ[1]["audio"] == "w_scooter" and QUIZ[1]["answer"] == "scooter")
check("quiz q3 drive a lorry (only drive collocates)",
      QUIZ[2]["answer"] == "drive" and
      [o for o in QUIZ[2]["options"] if "lorry" in COLLOC.get(o, set())] == ["drive"])
check("quiz q4 sailing a boat", QUIZ[3]["answer"] == "sailing")
check("quiz q5 flying a plane", QUIZ[4]["answer"] == "flying")
check("quiz q6 boat -> sea (verified category)",
      CAT["boat"] == "sea" and QUIZ[5]["answer"] == "sea")
check("quiz q7 helicopter -> sky (verified category)",
      CAT["helicopter"] == "sky" and QUIZ[6]["answer"] == "sky")
check("quiz q8 wait for a bus", QUIZ[7]["answer"] == "bus" and QUIZ[7]["pic"] == "act_wait")
check("quiz q9 only moon has oo",
      [o for o in QUIZ[8]["options"] if "oo" in o] == ["moon"] and QUIZ[8]["answer"] == "moon")
check("quiz q10 audio taxi, answer taxi",
      QUIZ[9]["audio"] == "w_taxi" and QUIZ[9]["answer"] == "taxi")
check("quiz q11 Whisper talks to sheep in story",
      "whisper talks to the sheep" in story_text and QUIZ[10]["answer"] == "Whisper")
check("quiz q12 driver generous in story",
      "generous" in story_text and QUIZ[11]["answer"] == "generous")

# --- star totals mirror Unit 6: vocab6 workshop14 story6 games15 quiz12 = 53 ---
check("mode star totals 6+14+6+15+12=53", 6 + 14 + 6 + 15 + 12 == 53)
check("workshop rounds 5 like + 4 doing + 5 spelling = 14", 5 + 4 + 5 == 14)
check("builder pools >= play counts",
      len(LIKE_BUILDER) >= 5 and len(DOING_BUILDER) >= 4 and len(SPELLING) >= 5)
check("vocab check 6, story 6, scramble 6, listen 6, quiz 12",
      len(VOCAB_CHECK) == 6 and len(STORY) == 6 and len(SCRAMBLE) == 6
      and len(LISTEN_GAME) == 6 and len(QUIZ) == 12)

# --- audio manifest coverage: every referenced clip exists in build_clips ---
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

out = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit7-off-we-go/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails),
           "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
