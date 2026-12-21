# Super Minds 3 Unit 6 "Gadgets" — source notes

Commissioned 2026-12-20 for a Grade 4 student. Title/vocabulary/grammar
verified by web search against Cambridge Super Minds 3 materials:
- Teacher's Book frontmatter, map of the course: Unit 6 "Gadgets"
  (pages 70–81), technology vocabulary games console / electric fan /
  walkie-talkie / electric toothbrush / CD player / torch / mobile phone /
  lift / laptop / mp3 player; grammar comparatives (bigger / more
  expensive than) and superlatives (the biggest / the most expensive);
  phonics: long vowel sounds; song "My bike is bigger" (not reproduced).
- Super Grammar parent notes confirm the same 10 gadget words and
  comparative + superlative adjectives.
- Extra unit words price / size / expensive / cheap appear in unit
  wordlists; price/size used in the expansion tab.

All app sentences, exercises and the 6-page story ("The gadget shop")
are ORIGINAL writing. Textbook exercise items, dialogue and song lyrics
are NOT reused or claimed. The big question on the home screen ("Which
gadget is the most interesting?") is the app's own framing question.

## What the app does with this
- Vocab tabs: Gadgets (10 core) / bigger·biggest (6 grammar words:
  bigger, smaller, cheaper, more expensive, the biggest, the most
  expensive) / More (6 expansion: camera, tablet, headphones, charger,
  price, size) / Phonics (8 self-chosen long-vowel examples: ai train,
  rain; ee tree, bee; oa boat, coat; oo moon, zoo — labelled
  self-chosen, not claimed to be the book's list).
- Workshop (14): comparative builders (5 of 6) + superlative builders
  (4 of 5) + phonics spelling (5 of 8), interleaved easy → hard.
- Story: 6 original pages in a gadget shop, 1 question each, drilling
  comparatives/superlatives in context.
- Games (15): scramble 6 / memory (gadget icon↔word) 3 / listen & tap 6.
- Quiz: 12 mixed questions (gadgets, comparatives, superlatives,
  ai phonics, story).
- Stars: vocab 6 / workshop 14 / story 6 / games 15 / quiz 12 = 53,
  mirroring SM3 Units 2–5.
- Listening checks (vocab check / listen & tap): audio-only target,
  picture options with word labels hidden until answered, same-class
  gadget distractors.
- Options/tiles/cards Fisher-Yates shuffled at every render, judged by
  identity; position distribution audited (tools/audit_options.py).
- No grade level in title/filename; Chinese minimal; exercises newly
  written, easy → hard.
- Audio: content.py build_clips() defines every clip; MP3s in
  assets/audio/<id>.mp3 (Kokoro af_heart, speed 0.95, single-word clips
  spoken Capitalized with a full stop, 96 kbps), Whisper-verified
  clip by clip (tools/verify_audio.py).
