# -*- coding: utf-8 -*-
"""Record syllable-chunk clips for the wordlab vocab section.
Kokoro af_heart fed IPA phonemes directly (is_phonemes=True) so chunks do
not drift the way spelling-fed fragments do (e.g. croc = /kɹɑk/).
Speed 0.85; active-RMS normalized to -19.0 dBFS (approx -20 LUFS integrated
for vowel chunks) with -1.5 dBFS peak ceiling; 96 kbps MP3, 24 kHz mono.
Identical IPA generated once and copied. Writes syllable_manifest.json.
Usage: gen_syllables.py [syl_id ...]   (no args = all; existing files kept
unless named explicitly, so a named clip is re-recorded)
"""
import json, os, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
TARGET_RMS_DB = -19.0
PEAK_CEIL = 10 ** (-1.5 / 20)
SPEED = 0.85

# word_id -> [(chunk_text, ipa), ...]; chunks concatenate exactly to the word
SYL = {
 'lift': [('l', 'l'), ('ift', 'ɪft')],
 'walkietalkie': [('walk', 'wɔk'), ('ie-', 'i'), ('talk', 'tɔk'), ('ie', 'i')],
 'torch': [('t', 't'), ('orch', 'ɔɹtʃ')],
 'cdplayer': [('C', 'si'), ('D ', 'di'), ('play', 'pleɪ'), ('er', 'ɚ')],
 'mp3player': [('m', 'ɛm'), ('p', 'pi'), ('3 ', 'θɹi'), ('play', 'pleɪ'), ('er', 'ɚ')],
 'mobilephone': [('mo', 'moʊ'), ('bile ', 'bəl'), ('ph', 'f'), ('one', 'oʊn')],
 'electricfan': [('e', 'ɪ'), ('lec', 'lɛk'), ('tric ', 'tɹɪk'), ('f', 'f'), ('an', 'æn')],
 'laptop': [('lap', 'læp'), ('top', 'tɑp')],
 'electrictoothbrush': [('e', 'ɪ'), ('lec', 'lɛk'), ('tric ', 'tɹɪk'), ('tooth', 'tuθ'), ('brush', 'bɹʌʃ')],
 'gamesconsole': [('g', 'ɡ'), ('ames ', 'eɪmz'), ('con', 'kɑn'), ('sole', 'soʊl')],
 'bigger': [('big', 'bɪɡ'), ('ger', 'ɡɚ')],
 'smaller': [('small', 'smɔl'), ('er', 'ɚ')],
 'cheaper': [('cheap', 'tʃip'), ('er', 'ɚ')],
 'moreexpensive': [('more ', 'mɔɹ'), ('ex', 'ɪk'), ('pen', 'spɛn'), ('sive', 'sɪv')],
 'thebiggest': [('the ', 'ðə'), ('big', 'bɪɡ'), ('gest', 'ɡəst')],
 'themostexpensive': [('the ', 'ðə'), ('most ', 'moʊst'), ('ex', 'ɪk'), ('pen', 'spɛn'), ('sive', 'sɪv')],
 'camera': [('cam', 'kæm'), ('er', 'ɚ'), ('a', 'ə')],
 'tablet': [('tab', 'tæb'), ('let', 'lət')],
 'headphones': [('head', 'hɛd'), ('phones', 'foʊnz')],
 'charger': [('charg', 'tʃɑɹdʒ'), ('er', 'ɚ')],
 'price': [('pr', 'pɹ'), ('ice', 'aɪs')],
 'size': [('s', 's'), ('ize', 'aɪz')],
 'train': [('tr', 'tɹ'), ('ain', 'eɪn')],
 'rain': [('r', 'ɹ'), ('ain', 'eɪn')],
 'tree': [('tr', 'tɹ'), ('ee', 'i')],
 'bee': [('b', 'b'), ('ee', 'i')],
 'boat': [('b', 'b'), ('oat', 'oʊt')],
 'coat': [('c', 'k'), ('oat', 'oʊt')],
 'moon': [('m', 'm'), ('oon', 'un')],
 'zoo': [('z', 'z'), ('oo', 'u')],
}
WORDS = {'lift': 'lift', 'walkietalkie': 'walkie-talkie', 'torch': 'torch', 'cdplayer': 'CD player', 'mp3player': 'mp3 player', 'mobilephone': 'mobile phone', 'electricfan': 'electric fan', 'laptop': 'laptop', 'electrictoothbrush': 'electric toothbrush', 'gamesconsole': 'games console', 'bigger': 'bigger', 'smaller': 'smaller', 'cheaper': 'cheaper', 'moreexpensive': 'more expensive', 'thebiggest': 'the biggest', 'themostexpensive': 'the most expensive', 'camera': 'camera', 'tablet': 'tablet', 'headphones': 'headphones', 'charger': 'charger', 'price': 'price', 'size': 'size', 'train': 'train', 'rain': 'rain', 'tree': 'tree', 'bee': 'bee', 'boat': 'boat', 'coat': 'coat', 'moon': 'moon', 'zoo': 'zoo'}

# A/B re-record winners (whisper-checked): stress prefix or slower pace
FEED_OVERRIDES = {
    'di': ('ˈdi', 0.85),
    'dɑl': ('ˈdɑl', 0.85),
    'eɪn': ('ˈeɪn', 0.85),
    'feɪ': ('ˈfeɪ', 0.85),
    'haɪnd': ('ˈhaɪnd', 0.85),
    'itʃ': ('ˈitʃ', 0.85),
    'mju': ('ˈmju', 0.85),
    'moʊ': ('ˈmoʊ', 0.85),
    'pi': ('ˈpi', 0.85),
    'sɪv': ('ˈsɪv', 0.85),
    'tɔk': ('ˈtɔk', 0.85),
    'tɜɹ': ('ˈtɜɹ', 0.85),
    'tʃip': ('ˈtʃip', 0.85),
    'ɑk': ('ˈɑk', 0.85),
    'ɑp': ('ˈɑp', 0.85),
    'ɔɹtʃ': ('ˈɔɹtʃ', 0.85),
    'ɛɹ': ('ˈɛɹ', 0.85),
    'ɪk': ('ˈɪk', 0.85),
    'ɪp': ('ˈɪp', 0.85),
    'kæm': ('kæm', 0.75),
    'ʌn': ('ʌn', 0.75),
}

def active_rms(x, sr):
    fr = sr // 50
    nf = len(x) // fr
    if nf == 0:
        return float(np.sqrt(np.mean(x ** 2)))
    frames = x[:nf * fr].reshape(nf, fr)
    fr_rms = np.sqrt(np.mean(frames ** 2, axis=1))
    active = frames[fr_rms > 10 ** (-45 / 20)]
    if active.size == 0:
        return float(np.sqrt(np.mean(x ** 2)))
    return float(np.sqrt(np.mean(active ** 2)))

def main():
    only = set(sys.argv[1:]) or None
    kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                    os.path.join(MODELS, "voices-v1.0.bin"))
    manifest = []
    cache = {}  # ipa -> mp3 path
    for wid, parts in SYL.items():
        for i, (chunk, ipa) in enumerate(parts):
            cid = "syl_%s_%d" % (wid, i)
            manifest.append({"id": cid, "word_id": wid, "word": WORDS[wid],
                             "chunk": chunk, "ipa": ipa,
                             "file": "assets/audio/%s.mp3" % cid})
            mp3 = os.path.join(OUT, cid + ".mp3")
            if only and cid not in only:
                if os.path.exists(mp3):
                    cache.setdefault(ipa, mp3)
                continue
            if not only and os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
                cache.setdefault(ipa, mp3)
                print("skip", cid, flush=True)
                continue
            if ipa in cache and cache[ipa] != mp3 and not only:
                shutil.copyfile(cache[ipa], mp3)
                print("copy", cid, "from", os.path.basename(cache[ipa]), flush=True)
                continue
            feed, speed = FEED_OVERRIDES.get(ipa, (ipa, SPEED))
            samples, sr = kokoro.create(feed, voice="af_heart", speed=speed,
                                        lang="en-us", is_phonemes=True)
            x = samples.astype(np.float64)
            rms = active_rms(x, sr)
            gain = 10 ** (TARGET_RMS_DB / 20) / max(rms, 1e-9)
            peak = np.max(np.abs(x)) * gain
            if peak > PEAK_CEIL:
                gain *= PEAK_CEIL / peak
            x = x * gain
            pad = np.zeros(int(sr * 0.18))
            x = np.concatenate([pad, x, pad])
            wav = os.path.join(OUT, cid + ".wav")
            sf.write(wav, x.astype(np.float32), sr)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                            "-ar", "24000", "-ac", "1", "-b:a", "96k", mp3],
                           check=True)
            os.remove(wav)
            cache[ipa] = mp3
            print("done", cid, chunk, "/" + ipa + "/",
                  "dur %.2fs" % (len(x) / sr), flush=True)
    with open(os.path.join(OUT, "syllable_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print("TOTAL", len(manifest), "chunks")

if __name__ == "__main__":
    main()
