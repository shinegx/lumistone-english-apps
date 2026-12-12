# -*- coding: utf-8 -*-
"""Generate TTS clips for RE2 Unit 2B app (Kokoro af_heart, padded to avoid clipping).
Sentence texts use spoken number forms (six hundred fifteen etc.) so TTS and
whisper verification align; the app displays the printed forms (615 etc.).
"sung" in e1 is kept verbatim as printed in the textbook.
Run with ~/workspace/.venv-img/bin/python."""
import json, os, subprocess, sys

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")
OUT = os.path.join(APP, "assets/audio")
sys.path.insert(0, os.path.join(APP, "tools"))
from build_app import WORDS, CORE, EXAMPLES  # noqa: E402

SENT = {
 "a1": "Every summer, the calls of thousands of swamp sparrows can be heard across North America's wetlands.",
 "a2": "These little brown birds know only a few songs, but they know them very well.",
 "a3": "In fact, their musical set list probably hasn't changed much for centuries.",
 "b1": "Like humans, baby swamp sparrows learn to communicate by copying adults.",
 "b2": "From a young age, they learn to copy, or mimic, songs sung by their elders.",
 "b3": "Swamp sparrows very rarely make mistakes when they learn their songs, says biologist Robert Lachlan.",
 "b4": "In fact, their mimicry is so accurate that the music changes little between generations.",
 "c1": "Just like children, the sparrows don't remember every song they hear, Lachlan says.",
 "c2": "They don't just learn songs at random; they pick up commoner songs rather than rarer songs.",
 "c3": "In other words, they learn songs they hear most often.",
 "c4": "It's an example of a strategy that scientists call conformist bias.",
 "c5": "Until recently, this learning ability was thought to be special only to humans.",
 "d1": "Between two thousand eight and two thousand nine, Lachlan's research team recorded the calls of six hundred fifteen male swamp sparrows across the northeastern United States.",
 "d2": "The researchers used computer software to break each song into a collection of notes, or syllables.",
 "d3": "They then measured the differences between the tunes.",
 "e1": "The research revealed that only two percent of male sparrows sung a different song from the standard tune.",
 "e2": "The combination of accurate mimicry and conformist bias allows the birds to create traditions that last for centuries.",
 "e3": "With those two ingredients together, you end up with traditions that are really stable, says Lachlan.",
 "e4": "The song-types that you hear in the marshes of North America today may well have been there one thousand years ago.",
 "f1": "Lachlan's study is among the first to measure the longevity of song traditions within a bird species.",
 "f2": "Another aspect scientists are now exploring is the impact of habitat loss on songbirds.",
 "f3": "Man-made barriers, such as cities, roads, and plantations, can break up a bird population into a number of isolated groups.",
 "f4": "These barriers may prevent cultural interaction between songbird populations, such as the exchange of song types.",
 "g1": "The findings are really exciting, says scientist Andrew Farnsworth.",
 "g2": "He hopes that future research will evolve from these studies.",
 "g3": "For example, scientists may be able to identify how other animals are able to preserve their cultural traditions.",
 "g4": "Seeing the potential for it in other organisms is super cool, says Farnsworth.",
}

CLIPS = {}
for k, v in SENT.items():
    CLIPS[f"s_{k}"] = v
for k, (w, pos, gloss, fam, tier) in WORDS.items():
    CLIPS[f"w_{k}"] = w
for k in CORE:
    CLIPS[f"x_{k}"] = EXAMPLES[k]
CLIPS.update({
 "title": "Reading Explorer 2. Unit 2 B. The One Thousand Year Bird Song.",
 "fb_great": "Great job!", "fb_yes": "Yes! That's right!",
 "fb_try": "Try again!", "fb_done": "Great job! You did it!",
 "q_num": "What is the number?",
 "q_scan": "Scan for the detail!",
})

# TTS-input respellings: manifest keeps the true intended text.
# Kokoro reads "Lachlan" as "latch-lin"; respelled "Lacklan" it says
# /laek-lin/, and whisper then hears "Lacklin" (see verify_audio norm).
# Single-word clips evolve/tune/species were misheard bare ("evolves",
# "soon", "as BC is"); with a leading article/to they transcribe exactly.
TTS_OVERRIDES = {"w_evolve": "to evolve", "w_tune": "the tune",
                 "w_species": "a species"}

def tts_text(cid, text):
    if cid in TTS_OVERRIDES:
        return TTS_OVERRIDES[cid]
    return text.replace("Lachlan", "Lacklan")

def main():
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(OUT, exist_ok=True)
    models = os.path.expanduser("~/workspace/sm2_demo/models")
    kokoro = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"),
                    os.path.join(models, "voices-v1.0.bin"))
    # merge into manifest without dropping paragraph clips from gen_audio_extra
    man_path = os.path.join(OUT, "manifest.json")
    manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}
    manifest.update(CLIPS)
    json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
    only = sys.argv[1:] or None
    for cid, text in CLIPS.items():
        if only and cid not in only:
            continue
        mp3 = os.path.join(OUT, cid + ".mp3")
        if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
            continue
        samples, sr = kokoro.create(tts_text(cid, text), voice="af_heart", speed=0.85, lang="en-us")
        wav = os.path.join(OUT, cid + ".wav")
        sf.write(wav, samples, sr)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                        "-af", "adelay=180|180,apad=pad_dur=0.25",
                        "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
        os.remove(wav)
        print("done", cid, os.path.getsize(mp3), flush=True)
    print("ALL", len(CLIPS), "manifest", len(manifest))

if __name__ == "__main__":
    main()
