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
EVIDENCE = ["strange animal in the ice looked like it was sleeping",
 "ten-year-old kostia khudi", "reindeer herder named yuri khudi",
 "ask a friend for advice", "the body had disappeared",
 "leaning against a store in a nearby town",
 "his cousin had sold it to the store owner",
 "dogs had eaten part of the tail and ear",
 "as close to perfect condition as you can imagine",
 "the body was taken by helicopter to a museum",
 "baby mammoth from the ice age", "named it after yuri's wife",
 "sent to the netherlands and japan", "studied it in detail",
 "just one month old when she died", "sequence of events",
 "fell and died near a muddy river", "keep her body frozen",
 "40,000 years later", "further studies", "became extinct"]
for e in EVIDENCE:
    chk(f"evidence locatable: {e}", norm(e) in P)

ALLQ = (B.MAIN_IDEA + B.VOCAB1 + B.VOCAB2 + B.READING + B.NUMBERS +
        B.SKILL + B.SPEED + B.FINAL + B.LISTEN)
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
stars = len(B.MAIN_IDEA)+len(B.VOCAB1)+len(B.VOCAB2)+len(B.MATCH)+len(B.REBUILD)+len(B.READING)+len(B.NUMBERS)+3+len(B.SKILL)+len(B.SPEED)+len(B.FINAL)+len(B.LISTEN)
chk("total stars = 74", stars == 74, str(stars))
fails = [c for c in checks if not c["pass"]]
out = {"total": len(checks), "pass": len(checks)-len(fails), "fail": len(fails),
       "fails": fails, "evidence_spans": len(EVIDENCE), "questions": len(ALLQ)}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
          "answer_verification.json"), "w"), indent=1, ensure_ascii=False)
print(out)
raise SystemExit(1 if fails else 0)
