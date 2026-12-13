# -*- coding: utf-8 -*-
"""Install chosen re-record variants (rounds 1-3) into assets/audio.
Selection: strict transcription pass preferred, speed nearest 0.85,
loudness RMS in band; otherwise best-heard variant for adjudication.
Writes tools/rerecord_report.json. Texts kept as original recording:
'an' and the three 'rolls' sentences (every variant heard identically:
'and' / 'roles' — rolls/roles are true homophones, phonemes ɹˈoʊlz)."""
import json, os, shutil

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit2-the-picnic")
AUDIO = os.path.join(APP, "assets/audio")
manifest = json.load(open(os.path.join(AUDIO, "manifest.json")))

# intended text -> (variant dir, file, adjudication or None)
PICKS = {
    # strict passes, round 1
    "Are there blank oranges?": ("/tmp/sm3u2variants", "00_1.mp3", None),
    "Horax and Zelda.": ("/tmp/sm3u2variants", "01_0.mp3", None),
    "Ill.": ("/tmp/sm3u2variants", "02_3.mp3", None),
    "Some cheese.": ("/tmp/sm3u2variants", "04_3.mp3", None),
    "Some soup.": ("/tmp/sm3u2variants", "05_1.mp3", None),
    "Story Time. The golden apple.": ("/tmp/sm3u2variants", "06_2.mp3", None),
    "The golden apple tree is on top of the mountain.":
        ("/tmp/sm3u2variants", "07_1.mp3", None),
    "There is some apple juice.": ("/tmp/sm3u2variants", "11_1.mp3", None),
    "There is some cheese and there are some rolls.":
        ("/tmp/sm3u2variants", "12_1.mp3", None),
    "a": ("/tmp/sm3u2variants", "13_1.mp3", None),
    "any": ("/tmp/sm3u2variants", "15_2.mp3", None),
    "carry": ("/tmp/sm3u2variants", "17_2.mp3", None),
    "egg": ("/tmp/sm3u2variants", "20_1.mp3", None),
    "five": ("/tmp/sm3u2variants", "22_2.mp3", None),
    "salad": ("/tmp/sm3u2variants", "25_1.mp3", None),
    "six": ("/tmp/sm3u2variants", "26_1.mp3", None),
    # strict passes, round 2 (respelling / wider speeds)
    "are": ("/tmp/sm3u2variants2", "05_0.mp3", None),
    "cheese": ("/tmp/sm3u2variants2", "06_3.mp3", None),
    "eat": ("/tmp/sm3u2variants2", "07_3.mp3", None),
    "fish": ("/tmp/sm3u2variants2", "08_4.mp3", None),
    "lemonade": ("/tmp/sm3u2variants2", "09_2.mp3", None),
    # strict pass, round 3 (phoneme input)
    "some": ("/tmp/sm3u2variants3", "03_2.mp3", None),
    # best-heard variants, machine-undecidable (see adjudication)
    "Shall": ("/tmp/sm3u2variants", "03_2.mp3",
              "Isolated word; whisper hears 'I shall', 'shall' exact. "
              "Phonemes ʃˈæl. 'shall' verified in x_soup 'Shall we make "
              "some soup?' and sg_3 'Shall we eat some rolls?' (PASS)."),
    "soup": ("/tmp/sm3u2variants", "28_2.mp3",
             "Isolated word; whisper inserts article ('A soup'), 'soup' "
             "exact. Phonemes sˈuːp. 'soup' verified in x_soup 'Shall we "
             "make some soup?' and x_taste 'Taste the soup. Yum!' (PASS)."),
    "we": ("/tmp/sm3u2variants2", "13_2.mp3",
           "Homophone (we/wee, also heard 'Oui'); phonemes wiː. 'we' "
           "verified in x_eat 'We eat rolls at the picnic.' and x_share "
           "'We share the cake.' (PASS)."),
    "makes": ("/tmp/sm3u2variants", "24_4.mp3",
              "Isolated word; whisper hears 'Mix' for every variant "
              "(rounds 1-3, incl. phoneme input mˈeɪks, which the "
              "phonemizer confirms correct). No in-sentence 'makes' clip "
              "exists; 'make' verified in w_make/x_make 'Shall we make a "
              "salad?' (PASS). Flagged for human ear check."),
}
# kept original, adjudicated in finalize step
KEPT = {
    "an": "Isolated word; whisper hears 'and' for every variant "
          "(rounds 1-3, incl. phoneme input ˈæn; phonemizer: an=æn). "
          "'an' verified in x_apple 'An apple is good to eat.' and "
          "sto_0_2 'An old man.' (PASS). Original recording kept.",
    "There are some rolls.":
        "Homophone (rolls/roles, identical phonemes ɹˈoʊlz); whisper "
        "writes 'roles' in this context for every variant. 'rolls' "
        "verified in w_rolls (PASS), x_eat 'We eat rolls at the "
        "picnic.' (PASS), sg_3 'Shall we eat some rolls?' (PASS). "
        "Original recording kept.",
    "There are six rolls.":
        "Homophone (rolls/roles, identical phonemes ɹˈoʊlz); whisper "
        "writes 'roles' in this context for every variant. 'rolls' "
        "verified in w_rolls (PASS), x_eat 'We eat rolls at the "
        "picnic.' (PASS), sg_3 'Shall we eat some rolls?' (PASS). "
        "Original recording kept.",
    "There aren't blank rolls.":
        "Homophone (rolls/roles, identical phonemes ɹˈoʊlz); whisper "
        "writes 'roles' in this context for every variant. 'rolls' "
        "verified in w_rolls (PASS), x_eat 'We eat rolls at the "
        "picnic.' (PASS), sg_3 'Shall we eat some rolls?' (PASS). "
        "Original recording kept.",
}

# variant metadata from each round's results
meta = {}
for d, shards in [("/tmp/sm3u2variants", 4), ("/tmp/sm3u2variants2", 2),
                  ("/tmp/sm3u2variants3", 1)]:
    for i in range(shards):
        for r in json.load(open(os.path.join(d, f"results_{i}.json"))):
            meta[(d, r["file"])] = r

report = {}
for text, (vdir, vfile, adj) in PICKS.items():
    ids = [c for c, t in manifest.items() if t == text]
    assert ids, text
    for cid in ids:
        shutil.copyfile(os.path.join(vdir, vfile),
                        os.path.join(AUDIO, cid + ".mp3"))
    m = meta[(vdir, vfile)]
    report[text] = {"file": vfile, "dir": vdir, "tts_text": m["tts_text"],
                    "speed": m["speed"], "heard": m["heard"],
                    "match": m["match"], "ids": ids,
                    "adjudicated": adj}
    print("installed", vfile, repr(text), "->", ids, "heard", repr(m["heard"]))
for text, adj in KEPT.items():
    ids = [c for c, t in manifest.items() if t == text]
    report[text] = {"file": None, "kept_original": True, "ids": ids,
                    "adjudicated": adj}
    print("kept original", repr(text), ids)

json.dump(report, open(os.path.join(APP, "tools/rerecord_report.json"), "w"),
          indent=1, ensure_ascii=False)
n_clips = sum(len(v["ids"]) for v in report.values() if v.get("file"))
print("texts re-recorded:", sum(1 for v in report.values() if v.get("file")),
      "clips replaced:", n_clips)
