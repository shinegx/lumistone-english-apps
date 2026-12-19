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
EVIDENCE = ["giant reptiles ruled the seas",
 "definitely monsters of the deep",
 "a good chance to figure out how they lived",
 "three groups rose to become the top predators",
 "each group had its own special characteristics",
 "ichthyosaurs, which means",
 "appeared about 240 million years ago",
 "evolved from land reptiles that went back toward the sea",
 "smooth, streamlined bodies helped them swim very fast",
 "shonisaurus, was as long as two school buses",
 "one main function",
 "about 200 million years ago, plesiosaurs rose",
 "small heads, very long necks, and four large flippers",
 "moved their flippers like sea turtles",
 "about 90 million years ago, mosasaurs took over as the top predators",
 "mosasaurus, one of the largest, was about 50 feet long",
 "strong jaws and sharp teeth",
 "gave birth to live offspring",
 "about 65 million years ago, they disappeared with the dinosaurs",
 "still cannot figure out everything"]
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
chk("total stars = 75", stars == B.TOTAL_STARS == 75, str(stars))
for w in ["chance","characteristics","definitely","figure out","function","means","predators","rose"]:
    chk(f"target word in passage: {w}", w in P)
html_txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")).read()
for frag in ["240M years ago","200M years ago","90M years ago","65M years ago",
             "Organizing Information","多源重构版","ref11b_stars","ref-unit11b",
             "LumiStone语言学苑出品"]:
    chk(f"index contains: {frag}", frag in html_txt)
fails = [c for c in checks if not c["pass"]]
out = {"total": len(checks), "pass": len(checks)-len(fails), "fail": len(fails),
       "fails": fails, "evidence_spans": len(EVIDENCE), "questions": len(ALLQ)}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
          "answer_verification.json"), "w"), indent=1, ensure_ascii=False)
print(out)
raise SystemExit(1 if fails else 0)
