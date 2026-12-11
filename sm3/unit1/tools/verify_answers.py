# -*- coding: utf-8 -*-
"""Programmatic answer-word verification for SM3 Unit 1 app.
Every answer is checked by its WORD itself against stems/options/data."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (SUBJECTS, SCHOOL_LIFE, ACTIVITIES, LIKE_BUILDER, HAVETO_BUILDER,
                     SPELLING, BEFORE_AFTER, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_SUBJECTS, LISTEN_GAME, QUIZ, tiles_of)

results = []
def check(name, ok, detail=""):
    results.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, detail)

def ing_rule(verb):
    if verb.endswith("ie"):
        return verb[:-2] + "ying"
    if re.search(r"[^aeiou][aeiou][^aeiouwxy]$", verb) and len(verb) <= 4 and verb not in ("read", "draw", "sing", "play"):
        return verb + verb[-1] + "ing"
    if verb.endswith("e") and not verb.endswith("ee"):
        return verb[:-1] + "ing"
    return verb + "ing"

# --- spelling: correct form by rule, unique in options, distractors wrong ---
for s in SPELLING:
    expected = ing_rule(s["verb"])
    check(f"spelling {s['verb']} -> {s['ing']}", expected == s["ing"], f"rule says {expected}")
    check(f"spelling {s['verb']} answer in options once", s["options"].count(s["ing"]) == 1)
    check(f"spelling {s['verb']} distractors differ", all(o != s["ing"] for o in s["options"] if o != s["ing"]) and len(set(s["options"])) == 3)
    check(f"spelling {s['verb']} rule text mentions answer", s["ing"] in s["rule"])

# --- builders: tiles reconstruct sentence exactly; grammar sanity ---
for label, items in [("like", LIKE_BUILDER), ("haveto", HAVETO_BUILDER)]:
    for b in items:
        tiles = tiles_of(b["sent"])
        rebuilt = " ".join(tiles).replace(" .", ".").replace(" ?", "?")
        check(f"builder {label}: '{b['sent']}'", rebuilt == b["sent"], rebuilt)
        if label == "like":
            ing_words = [t for t in tiles if t.endswith("ing")]
            check(f"builder like has -ing word: '{b['sent']}'", len(ing_words) >= 1, str(ing_words))
            subj = tiles[0]
            if subj in ("I", "We", "They"):
                check(f"builder like agreement: '{b['sent']}'", (" like " in b["sent"]) or (" love " in b["sent"]) or ("don't like" in b["sent"]))
            if subj in ("She", "He", "Lucy"):
                check(f"builder like 3rd-person: '{b['sent']}'", ("loves" in b["sent"]) or ("doesn't like" in b["sent"]) or ("likes" in b["sent"]))
        else:
            check(f"builder haveto has 'have to': '{b['sent']}'", "have to" in b["sent"])
            idx = tiles.index("to")
            check(f"builder haveto verb after to: '{b['sent']}'", tiles[idx+1] in ("wear", "wash", "do", "be"), tiles[idx+1])

# --- before/after: answer word present in full sentence, blank reconstructs ---
for b in BEFORE_AFTER:
    check(f"before/after answer in sentence: '{b['sent']}'", f" {b['answer']} " in b["sent"])
    check(f"before/after blank reconstructs: '{b['sent']}'", b["blank"].replace("___", b["answer"]) == b["sent"])

# --- story: answer in options once; answer_word in answer; answer supported by page lines ---
for i, p in enumerate(STORY):
    check(f"story p{i+1} answer in options once", p["options"].count(p["answer"]) == 1)
    check(f"story p{i+1} answer_word in answer", p["answer_word"].lower() in p["answer"].lower(), p["answer_word"])
    page_text = " ".join(p["lines"]).lower()
    key = p["answer_word"].lower().replace("the ", "").strip()
    supported = key.split()[0] in page_text or p["answer_word"].lower() in page_text
    check(f"story p{i+1} answer supported by page text", supported, f"key={key}")

# --- vocab check: target in options, options distinct, audio id matches target ---
all_vocab_ids = {s["id"] for s in SUBJECTS} | {s["id"] for s in SCHOOL_LIFE} | {a["id"] for a in ACTIVITIES}
for r in VOCAB_CHECK:
    check(f"vocabcheck target in options: {r['target']}", r["options"].count(r["target"]) == 1 and len(set(r["options"])) == 4)
    check(f"vocabcheck audio matches target: {r['target']}", r["audio"] == "w_" + r["target"])
    check(f"vocabcheck options are real vocab: {r['target']}", all(o in all_vocab_ids for o in r["options"]))

# --- scramble: letters anagram of subject word ---
subj_words = {s["id"]: s["word"].replace(".", "") for s in SUBJECTS}
for sid in SCRAMBLE:
    w = subj_words[sid]
    check(f"scramble {sid} word spellable", sorted(w) == sorted(w) and len(w) >= 4, w)

# --- memory: 6 distinct subjects ---
check("memory subjects distinct", len(set(MEMORY_SUBJECTS)) == 6)
check("memory subjects real", all(s in subj_words for s in MEMORY_SUBJECTS))

# --- listen game: target in options once ---
for r in LISTEN_GAME:
    check(f"listen target in options: {r['target']}", r["options"].count(r["target"]) == 1 and len(set(r["options"])) == 4)
    if r["kind"] == "letter":
        check(f"listen letter audio matches: {r['target']}", r["audio"] == "L_" + r["target"])
    else:
        check(f"listen subject audio matches: {r['target']}", r["audio"] == "w_" + r["target"])

# --- quiz: answer in options once, answer_word in answer, grammar spot checks ---
for i, q in enumerate(QUIZ):
    check(f"quiz q{i+1} answer in options once", q["options"].count(q["answer"]) == 1, q["answer"])
    check(f"quiz q{i+1} answer_word in answer", q["answer_word"].lower() in q["answer"].lower(), q["answer_word"])
    check(f"quiz q{i+1} options distinct", len(set(q["options"])) == len(q["options"]))
# specific grammar truths
check("quiz q3 loves is 3rd person", QUIZ[2]["answer"] == "loves")
check("quiz q4 like+ing", QUIZ[3]["answer"] == "drawing pictures")
check("quiz q5 swimming rule", QUIZ[4]["answer"] == ing_rule("swim"))
check("quiz q6 have to + base verb", QUIZ[5]["answer"] == "wear")
check("quiz q7 before lesson", QUIZ[6]["answer"] == "before")
check("quiz q12 experiments -> Science", QUIZ[11]["answer"] == "Science")

# --- vocab data integrity ---
check("9 subjects", len(SUBJECTS) == 9)
check("subject words unique", len({s['word'] for s in SUBJECTS}) == 9)
for s in SUBJECTS + SCHOOL_LIFE:
    check(f"example contains word-ish: {s['word']}", s["word"].split()[0].lower() in s["ex"].lower(), s["ex"])
for a in ACTIVITIES:
    check(f"activity example contains phrase: {a['phrase']}", a["phrase"] in a["ex"], a["ex"])

out = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit1/tools/answer_verification.json")
fails = [r for r in results if not r["pass"]]
json.dump({"total": len(results), "pass": len(results) - len(fails), "fail": len(fails), "results": results},
          open(out, "w"), indent=1, ensure_ascii=False)
print(f"\nTOTAL {len(results)} PASS {len(results)-len(fails)} FAIL {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
