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
 'bank': [('b', 'b'), ('ank', 'æŋk')],
 'tower': [('tow', 'taʊ'), ('er', 'ɚ')],
 'library': [('li', 'laɪ'), ('bra', 'bɹɛ'), ('ry', 'ɹi')],
 'marketsquare': [('mar', 'mɑɹ'), ('ket ', 'kət'), ('squ', 'skw'), ('are', 'ɛɹ')],
 'supermarket': [('su', 'su'), ('per', 'pɚ'), ('mar', 'mɑɹ'), ('ket', 'kət')],
 'busstation': [('b', 'b'), ('us ', 'ʌs'), ('sta', 'steɪ'), ('tion', 'ʃən')],
 'sportscentre': [('sp', 'sp'), ('orts ', 'ɔɹts'), ('cen', 'sɛn'), ('tre', 'tɚ')],
 'map': [('m', 'm'), ('ap', 'æp')],
 'opposite': [('op', 'ɑp'), ('po', 'pə'), ('site', 'zət')],
 'near': [('n', 'n'), ('ear', 'ɪɹ')],
 'between': [('be', 'bɪ'), ('tween', 'twin')],
 'nextto': [('n', 'n'), ('ext ', 'ɛkst'), ('to', 'tu')],
 'behind': [('be', 'bɪ'), ('hind', 'haɪnd')],
 'infrontof': [('in ', 'ɪn'), ('fr', 'fɹ'), ('ont ', 'ʌnt'), ('of', 'ʌv')],
 'cinema': [('cin', 'sɪn'), ('e', 'ə'), ('ma', 'mə')],
 'cafe': [('ca', 'kæ'), ('fé', 'feɪ')],
 'park': [('p', 'p'), ('ark', 'ɑɹk')],
 'shop': [('sh', 'ʃ'), ('op', 'ɑp')],
 'museum': [('mu', 'mju'), ('se', 'zi'), ('um', 'əm')],
 'postoffice': [('p', 'p'), ('ost ', 'oʊst'), ('of', 'ɔf'), ('fice', 'fəs')],
 'car': [('c', 'k'), ('ar', 'ɑɹ')],
 'parkword': [('p', 'p'), ('ark', 'ɑɹk')],
 'garden': [('gar', 'ɡɑɹ'), ('den', 'dən')],
 'market': [('mar', 'mɑɹ'), ('ket', 'kət')],
 'robot': [('ro', 'ɹoʊ'), ('bot', 'bɑt')],
 'river': [('riv', 'ɹɪv'), ('er', 'ɚ')],
 'red': [('r', 'ɹ'), ('ed', 'ɛd')],
 'run': [('r', 'ɹ'), ('un', 'ʌn')],
}
WORDS = {'bank': 'bank', 'tower': 'tower', 'library': 'library', 'marketsquare': 'market square', 'supermarket': 'supermarket', 'busstation': 'bus station', 'sportscentre': 'sports centre', 'map': 'map', 'opposite': 'opposite', 'near': 'near', 'between': 'between', 'nextto': 'next to', 'behind': 'behind', 'infrontof': 'in front of', 'cinema': 'cinema', 'cafe': 'café', 'park': 'park', 'shop': 'shop', 'museum': 'museum', 'postoffice': 'post office', 'car': 'car', 'parkword': 'park', 'garden': 'garden', 'market': 'market', 'robot': 'robot', 'river': 'river', 'red': 'red', 'run': 'run'}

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
