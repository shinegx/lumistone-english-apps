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
EVIDENCE = ["in movies such as star wars and transformers",
 "the first robots did simple jobs in factories",
 "operate machines and build cars",
 "working 24 hours a day, seven days a week",
 "could not walk, talk, or act like people",
 "new technology has changed what robots can do",
 "some robots can act more like humans",
 "asimo, a robot from japan, first appeared in 2000",
 "walks on two legs and can climb stairs, run, and dance",
 "social robots can show signs of emotion",
 "do not really feel emotions",
 "take care of children or the elderly",
 "help firefighters",
 "feel uncomfortable when a robot looks almost human",
 "a snake-bot can move through small spaces, like a real snake",
 "a frog-bot can jump over rocks and other objects on rough ground",
 "a sticky-bot can walk up walls",
 "spotmini, a robot dog with four legs, can open doors and carry things",
 "becoming part of our daily lives",
 "daily work, daily exercise, and even daily events",
 "a sign that robots will play a bigger part in our lives"]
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
for w in ["act","daily","factories","operate","rough","sign","simple","uncomfortable"]:
    chk(f"target word in passage: {w}", w in P)
html_txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")).read()
for frag in ["such as","for example","Identifying Examples","daily exercise",
             "多源重构版","ref12a_stars","ref-unit12a",
             "LumiStone语言学苑出品"]:
    chk(f"index contains: {frag}", frag in html_txt)
fails = [c for c in checks if not c["pass"]]
out = {"total": len(checks), "pass": len(checks)-len(fails), "fail": len(fails),
       "fails": fails, "evidence_spans": len(EVIDENCE), "questions": len(ALLQ)}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
          "answer_verification.json"), "w"), indent=1, ensure_ascii=False)
print(out)
raise SystemExit(1 if fails else 0)
