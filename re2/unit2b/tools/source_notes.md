# Reading Explorer 2 (3rd edition) — Unit 2B Source Notes

Build date: 2026-12-12 (America/Toronto)
App: interactive reading program "The 1,000-Year Bird Song"
(`~/workspace/lumistone-apps/re2/unit2b/`), for a Grade 6 student in China
(strong vocab/grammar, weaker speaking/listening). No grade level appears in
the app title or filenames.

## Sources (as supplied/verified by the parent agent)

1. **Student Book pp. 29–34 scan via quizizz-static** — primary source for the
   passage (SB pp. 30–31), footnotes, photo caption, and the Reading Skill
   box (SB p. 32). Dual-verified by the parent against source 2.
2. **Soka University 2023 exam PDF** — adapted from Reading Explorer 2
   (3rd edition); independent copy used to cross-check the passage text.
3. **LumiStone handout** `ReadingExplorer2_Unit2B_The1000YearBirdSong_学生版.pdf`
   — the previously delivered student handout for this unit; third check on
   wording and on the target-word list.
4. **Reading Skill (SB p. 32): Scanning for Details** — verified skill for
   this reading (scan for name / date / place / number / reason). The app's
   技能攻略 mode teaches scanning steps and practices with new targets.

## Passage as built

- 7 paragraphs A–G, 27 sentences (A:3, B:4, C:5, D:3, E:4, F:4, G:4).
- Sentence fingerprint (word count + first/last word per sentence) is checked
  programmatically in `tools/build_app.py` `verify()` and recorded in
  `tools/answer_verification.json` (27/27).
- **"sung" kept verbatim as printed**: the textbook prints "only 2 percent of
  male sparrows sung a different song" — the app passage and the e1 audio
  both keep "sung", not corrected to "sang".
- Footnotes shown in the app: set list / conformist bias / marshes /
  organisms (definitions as printed). Photo caption shown: "A swamp sparrow
  in Delaware, United States, sings its traditional song." (illustrated with
  a hand-drawn inline SVG sparrow, not the textbook photo).
- Numbers in the passage used by the 数字侦探 game: 615 sparrows, 2 percent,
  1,000 years, 2008–2009. Ranking is by numeric value only
  (2 < 615 < 1,000 < 2008 < 2009), stated in the UI hint.

## Vocabulary

- Tier 1 target words (10): humans, accurate, standard, combination, create,
  aspect, impact, cultural, exchange, evolve.
- Tier 2 (10): mimic (mimicry), conformist bias, tradition, generation,
  habitat, barrier, isolated, preserve, identify, potential.
- Tier 3 (30): other passage words made tappable in the text.
- CORE word cards = 20 (tier 1 + tier 2), each with word audio and a newly
  written simple example sentence with matching audio.

## Originality of exercises

All exercises are newly written for this app. No textbook Reading
Comprehension / Vocabulary Practice / Scanning items are reused. In
particular the scanning practice avoids the textbook's five scanning targets
(where the sparrows live / the two scientists' names / when the study was /
how many were recorded / why software was used as stems) and instead scans
for: the percent figure, the years-ago figure, a named man-made barrier, the
recording region, who said "super cool" (timed), and what the software
breaks songs into (timed). No "听老师朗读做题" items; grammar/vocab points
are handled inside sentences (拆句训练 explanations), without heavy theory.

## Stars (70 total)

Main idea 7 (A–G) + vocab meaning 8 + vocab fill 8 + vocab match 6 +
chunks 7 + reading comprehension 10 + numbers 5 + number ranking 1 +
skill scanning 4 + timed scanning 2 + final self-check 12 = 70.
localStorage key: `re2u2b_stars`.

## Shuffle rule

Every choice item is shuffled at render time with Fisher-Yates (main idea,
vocab meaning, vocab fill bank order, matching definitions and word rows,
chunk chips, reading questions, number options and ranking chips, skill
items, timed-scan items, self-check). Answers are judged by option
identity/text, never by stored position; stored option order is also varied
(distribution recorded in `tools/answer_verification.json`). Rendered
correct-answer positions are audited over 60 page loads in
`tools/option_position_verification.json`.

## Branding

Header/home: mascot image (`assets/mascot.png`, 72px) + "LumiStone
光石语言学苑". End of 分层自查 (revealed after the self-check score) and page
footer: mascot + "LumiStone语言学苑出品" + slogan "语言之中，遇见文化根脉 /
Where Language Meets Heritage".

## Audio

Kokoro af_heart; sentences/words/examples @0.85, paragraphs @0.80;
adelay/apad padding as in Unit 1B. Spoken number forms in audio (six hundred
fifteen, two percent, one thousand years, two thousand eight and two
thousand nine); printed forms in the UI. Every clip whisper-verified against
the manifest plus a duration/completeness check
(`tools/audio_verification.json`): 111/111 pass. Proper nouns: Farnsworth
transcribed exactly; Kokoro read "Lachlan" as "latch-lin", so the TTS input
is respelled "Lacklan" (manifest keeps the true text) and whisper then hears
"Lacklin/Lackland" — the verify script maps only that lack- spelling back to
Lachlan, so a latch- pronunciation would still fail. Three bare word clips
(evolve/tune/species) were misheard and re-recorded with a leading to/the/a.
Two adjudicated transcription artifacts (documented in
`tools/verify_audio.py`): title heard as compound "birdsong"; p_c passage
verbatim with a hallucinated whisper tail "Thanks for watching!" (audio tail
is silence, -39.9 dB mean over the last 0.4s). No undecidable clips.

## Gaps / uncertainties

- The parent supplied the dual-verified passage text; this build did not
  re-open the quizizz-static scan or the Soka PDF, so page-level details
  beyond the brief (e.g. infographics, Before You Read items) are not
  reproduced or verified here.
- Textbook exercise items were deliberately not consulted item-by-item in
  this build; non-reuse rests on writing all stems/options from scratch and
  avoiding the five known textbook scanning targets listed above.
- TTS pronunciation of Lachlan / Farnsworth and the printed "sung" is
  verified only through whisper transcription of the generated clips, not by
  a human listener.
