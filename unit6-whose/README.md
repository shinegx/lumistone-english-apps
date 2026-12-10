# Super Minds 2 · Unit 6 — "Whose Is It?"

An interactive English-learning web app for Grade 3 students, built around
Super Minds 2 Unit 6 (Whose + Materials + bedroom vocabulary). Part of the
LumiStone kids' English app series.

## How to run

Open `index.html` in any modern browser (phone, tablet, or computer).
No server, no internet connection, and no installation needed — everything
is local. Progress (stars) is saved in the browser's localStorage.

## Game modes

1. **Whose Detective （找主人）** — 8 rounds. A lost object is shown as a
   silhouette with two clue sentences (e.g. "It is red. It is made of
   wood."). The child taps the right owner (Tom / Mia / Ben), each with a
   shelf of their belongings. Correct answers reveal the object and speak
   "Yes! It's Tom's. It's his."
2. **Materials Sort （分材料）** — 10 rounds. One object at a time; tap the
   correct material bin (wood / metal / plastic / glass / paper). Correct
   answers speak "The chair is made of wood." After two mistakes the right
   bin pulses as a hint so the child is never stuck.
3. **Sentence Builder （拼句子）** — 6 items. Tap word tiles in order to
   build a question ("Whose bag is this?") and then its answer
   ("It is hers."). Placed words are spoken; completed sentences are read
   aloud. Later items include one distractor tile.
4. **Listen & Tap （听一听，点图片）** — 8 rounds. Listen to a word or
   sentence, tap the matching picture among four. Progresses from single
   words to full sentences ("The mirror is made of glass.").

Every mode ends with a results screen (stars, score, Play again / Home).
Stars are earned for first-try correct answers and the best score per mode
is kept on the home screen (32 stars in total).

## Target language

- Patterns: "Whose is this?" / "Whose bag is this? It's mine / yours /
  his / hers." / "Is this your bag? Yes, it is. / No, it isn't." /
  "What is it made of? It's made of wood / metal / plastic / glass / paper."
- Vocabulary: bed, lamp, wardrobe, desk, chair, book, bag, clock, mirror,
  toy box, bedside table (+ ball, bottle, cup, key, spoon, toy car, window,
  bookshelf, poster); materials: wood, metal, plastic, glass, paper.

## Audio

100 clips in `assets/audio/`, generated with Kokoro TTS (voice `af_heart`,
American English, gentle pace) and verified clip-by-clip with Whisper
speech recognition. Every key word and sentence has a speaker button.

## Project layout

```
index.html            the whole app (HTML/CSS/JS, no dependencies)
assets/audio/         100 verified MP3 clips + manifest.json
assets/img/           object illustrations (PNG)
tools/gen_audio.py    regenerate audio (Kokoro)
tools/verify_audio.py verify audio (Whisper)
tools/test_app.py     end-to-end Playwright test (390px, all modes)
tools/screenshots/    screenshots from the test run
```

## Testing

`tools/test_app.py` drives headless Chrome at phone width (390px), plays
all four modes to completion (including wrong-answer paths), checks star
scoring and persistence across reloads, verifies all 100 audio clips can
play, and fails on any console error.
