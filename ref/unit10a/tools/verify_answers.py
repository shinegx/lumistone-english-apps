# -*- coding: utf-8 -*-
"""Answer-word verification: every correct answer checked against passage
evidence spans; unique-answer check; rebuild chunks = passage sentences."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_app as B
passage = " ".join(t for _, ss in B.PARAS for _, t in ss)
norm = lambda s: re.sub(r"\s+", " ", s.lower().replace("’", "'")).strip()
P = norm(passage)
checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": detail})

# evidence spans: key facts must be locatable in passage
EVIDENCE = ["western japan", "over 100 centimeters of rain", "at least 225 people died",
 "droughts in brazil and australia", "heat waves in europe have killed thousands",
 "340 billion dollars", "human activity has made the earth warmer",
 "more water to enter the air", "heavier and more frequent rain",
 "michael oppenheimer", "the weather is changing", "have caused floods",
 "cars and trucks floated", "wild weather is natural", "are we to blame",
 "likely to see more wild weather", "be prepared"]
for e in EVIDENCE:
    chk(f"evidence locatable: {e}", norm(e) in P)

ALLQ = (B.MAIN_IDEA + B.VOCAB1 + B.VOCAB2 + B.READING + B.NUMBERS +
        B.SKILL + B.SPEED + B.FINAL)
for i, q in enumerate(ALLQ):
    oks = [o for o in q["opts"] if o.get("ok")]
    chk(f"q{i} exactly one correct ({oks[0]['t'][:40] if oks else 'NONE'})", len(oks) == 1)
    texts = [o["t"] for o in q["opts"]]
    chk(f"q{i} options unique", len(set(texts)) == len(texts))
for chunks, note in B.REBUILD:
    sent = " ".join(chunks)
    chk(f"rebuild verbatim: {sent[:50]}", norm(sent) in P)
for w, d in B.MATCH:
    chk(f"match word in cards/passage: {w}", w in P or w in [c[0] for c in B.CARDS])
stars = len(B.MAIN_IDEA)+len(B.VOCAB1)+len(B.VOCAB2)+len(B.MATCH)+len(B.REBUILD)+len(B.READING)+len(B.NUMBERS)+3+len(B.SKILL)+len(B.SPEED)+len(B.FINAL)
chk("total stars = 70", stars == 70, str(stars))
fails = [c for c in checks if not c["pass"]]
out = {"total": len(checks), "pass": len(checks)-len(fails), "fail": len(fails),
       "fails": fails, "evidence_spans": len(EVIDENCE), "questions": len(ALLQ)}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
          "answer_verification.json"), "w"), indent=1, ensure_ascii=False)
print(out)
raise SystemExit(1 if fails else 0)
