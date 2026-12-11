# -*- coding: utf-8 -*-
"""Extra clips: full-paragraph shadowing audio @0.80 (spoken number forms)."""
import json, os, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")
OUT = os.path.join(APP, "assets/audio")
MODELS = os.path.expanduser("~/workspace/sm2_demo/models")
kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                os.path.join(MODELS, "voices-v1.0.bin"))
VOICE = "af_heart"

PARA = {
 "p_a": "In eighteen forty-five, a deadly disease struck the farms of Ireland, killing all the Lumper potato plants. The death of a single crop species might not seem so important. But in Ireland, in eighteen forty-five, people depended almost solely on the potato for food. The death of one species caused a terrible famine. Now, some scientists are worried that such a famine could happen again, but on a much wider scale.",
 "p_b": "Over the centuries, farmers have discovered thousands of different species of food crops. Each species has special qualities. Some can be grown in very hot or cold climates. Others are not affected by certain diseases. However, you won't find many of these species in your local supermarket. To feed the seven billion people on Earth, most farmers today are growing only species of plants that are easy to produce in large numbers. Meanwhile, thousands of other species are becoming extinct.",
 "p_c": "For example, in the Philippines, there were once thousands of varieties of rice; now fewer than one hundred are grown there. In China, ninety percent of the wheat varieties grown just a century ago have disappeared. Experts believe that over the past century, we have allowed more than half of the world's food varieties to disappear.",
 "p_d": "One solution to this problem is to collect and preserve the seeds of as many different plant varieties as we can before they disappear. This idea was first suggested by Russian scientist Nikolay Vavilov. In the nineteen twenties and nineteen thirties, he collected around four hundred thousand seeds from five continents. More recently, others have continued the work he began. There are now around one thousand seven hundred seed banks in countries around the world. The Svalbard Global Seed Vault, which preserves almost one million seed samples, has one of the largest collections.",
 "p_e": "In the U.S. state of Iowa, Diane Ott Whealy and her husband founded Heritage Farm, a place where people can store and trade seeds. Initially, Ott Whealy wanted to preserve historic plant varieties, like the seeds her great-grandfather brought to the United States more than one hundred years ago from Germany. But the people at Heritage Farm don't just store the seeds; they plant them. By doing this, they are reintroducing foods into the marketplace that haven't been grown for years. These food species are not just special in terms of appearance or flavor. They also offer farmers food solutions for the future, from the past.",
}

man_path = os.path.join(OUT, "manifest.json")
manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}

def make(cid, text, speed):
    mp3 = os.path.join(OUT, cid + ".mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        return
    samples, sr = kokoro.create(text, voice=VOICE, speed=speed, lang="en-us")
    wav = os.path.join(OUT, cid + ".wav")
    sf.write(wav, samples, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "adelay=180|180,apad=pad_dur=0.25",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    os.remove(wav)
    print("done", cid, os.path.getsize(mp3), flush=True)

for cid, text in PARA.items():
    manifest[cid] = text
    make(cid, text, 0.80)

json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)
print("MANIFEST", len(manifest))
