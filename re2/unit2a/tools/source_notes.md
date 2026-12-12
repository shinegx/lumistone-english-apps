# Reading Explorer 2 (3rd edition) — Unit 2A Source Notes

Build date: 2026-12-12 (America/Toronto)
App: `re2/unit2a/` — "Song of the Humpback", interactive reading program
(课文精读 / 词汇工坊 / 拆句训练 / 阅读理解 / 技能攻略 / 分层自查, 70 stars).

## Sources (as supplied/verified by parent agent)

1. **Scribd REX 2 Unit 2 textbook scan, pp. 21–28** — passage on pp. 22–25
   (paragraphs A–G, subheadings "Recording Gentle Giants" before B and
   "Why Do They Sing?" before D; footnotes and photo captions as reproduced
   in the app's 课文小注 card). Note: "Up in the boat" (C5) follows the
   textbook scan reading.
2. **LumiStone handout** `ReadingExplorer2_Unit2A_SongOfTheHumpback.pdf` —
   independent transcription; passage text dual-verified against Source 1
   by the parent agent before this build. The verbatim text supplied in the
   task brief is what `tools/build_app.py` embeds; its sentence fingerprint
   (30 sentences: A5 B5 C7 D4 E2 F3 G4; word count + first/last word per
   sentence) is checked programmatically in `verify()` and recorded in
   `tools/answer_verification.json`.
3. **Student Book p. 27** — Reading Skill: **Understanding Pronoun
   Reference** （代词指代）. The skill mode teaches this with passage examples
   but all exercise items are newly written (textbook REFERENCE A/B items
   not copied).
4. **Scope & sequence (elt365)** — unit placement / skill corroboration.

## Target vocabulary (10)

lighthearted, recording, experience, aware, curiously, complex, unknown,
attract, interacting, apparently. App adds 10 tier-2 and 28 tier-3 passage
words (48 tappable word entries total); CORE cards = 20 (10 target + 10
tier-2), each with word audio + new simple example-sentence audio.

## Numbers used in 数字侦探

2 ideas (D), 10 years (calf photo caption), 13 meters (C2), 25 years
(B1, "more than"), 30 minutes (C6, "or more"). Ranking ascending:
2 < 10 < 13 < 25 < 30.

## Originality / scope notes

- No textbook Reading Comprehension or Vocabulary Practice items reused;
  every exercise stem/option in this app was newly written for this build.
- No "听老师朗读做题" items. Grammar/vocabulary handled inside sentences.
- No grade level in title or filename.
- Branding: mascot (`assets/mascot.png`, supplied, not overwritten) +
  "LumiStone 光石语言学苑" in header; completion block at end of 分层自查
  and page footer carry mascot + "LumiStone语言学苑出品" + slogan
  "语言之中，遇见文化根脉 / Where Language Meets Heritage".

## Gaps / uncertainties

- Passage fidelity rests on the parent's dual verification (Sources 1–2);
  this build did not re-open the Scribd scan or handout PDF.
- Audio is Kokoro TTS (af_heart), not the textbook recording; proper names
  (Melville, Chadwick, Nicklin, Hawaii) were whisper-verified — see
  `tools/audio_verification.json` for per-clip results and any
  adjudicated transcription artifacts.
- Photo captions/footnotes reproduced from the brief; original photos are
  not included (hand-drawn inline SVG icons used instead).
