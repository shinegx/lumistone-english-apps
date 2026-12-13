# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 7 'Off we go!' app content.
Unit content verified in tools/source_notes.md (Super Minds 2, 2nd edition,
Unit 7 "Off we go!", SB pp.82-93; Big Question "Where can transport go?").
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics invented.
Phonics example words are self-chosen common words (book examples unverified).
Expansion words (plane, train, bike, car, beach, airport, sheep, driver,
tyre, road) are labelled as expansion in source_notes.md."""

# ---- Transport vocabulary (core 8) ----
TRANSPORT = [
    {"id": "helicopter", "word": "helicopter", "cn": "直升机", "icon": "tr_helicopter",
     "ex": "The helicopter is in the sky."},
    {"id": "boat", "word": "boat", "cn": "小船", "icon": "tr_boat",
     "ex": "The boat is on the sea."},
    {"id": "lorry", "word": "lorry", "cn": "卡车", "icon": "tr_lorry",
     "ex": "The lorry is big."},
    {"id": "scooter", "word": "scooter", "cn": "滑板车", "icon": "tr_scooter",
     "ex": "I ride my scooter in the park."},
    {"id": "bus", "word": "bus", "cn": "公交车", "icon": "tr_bus",
     "ex": "The bus is on the street."},
    {"id": "skateboard", "word": "skateboard", "cn": "滑板", "icon": "tr_skateboard",
     "ex": "He rides a skateboard."},
    {"id": "taxi", "word": "taxi", "cn": "出租车", "icon": "tr_taxi",
     "ex": "The taxi is yellow."},
    {"id": "motorbike", "word": "motorbike", "cn": "摩托车", "icon": "tr_motorbike",
     "ex": "She rides a motorbike."},
]

# ---- Action verbs (collocations: fly/sail/drive/ride/wait for) ----
ACTIONS = [
    {"id": "fly", "word": "fly", "cn": "飞；驾驶（飞机）", "icon": "act_fly",
     "ex": "I can fly a helicopter."},
    {"id": "sail", "word": "sail", "cn": "航行；驾驶（船）", "icon": "act_sail",
     "ex": "We sail a boat on the sea."},
    {"id": "drive", "word": "drive", "cn": "开车；驾驶", "icon": "act_drive",
     "ex": "Dad can drive a lorry."},
    {"id": "ride", "word": "ride", "cn": "骑", "icon": "act_ride",
     "ex": "I ride a bike in the park."},
    {"id": "wait", "word": "wait", "cn": "等", "icon": "act_wait",
     "ex": "We wait for a bus."},
    {"id": "go", "word": "go", "cn": "去；出发", "icon": "act_go",
     "ex": "Off we go!"},
]

# ---- Places: where can transport go? (street/park/sea/sky + expansion) ----
PLACES = [
    {"id": "street", "word": "street", "cn": "街道", "icon": "pl_street",
     "ex": "Cars and buses go on the street."},
    {"id": "park", "word": "park", "cn": "公园", "icon": "pl_park",
     "ex": "Scooters go in the park."},
    {"id": "sea", "word": "sea", "cn": "大海", "icon": "pl_sea",
     "ex": "Boats go on the sea."},
    {"id": "sky", "word": "sky", "cn": "天空", "icon": "pl_sky",
     "ex": "Helicopters go in the sky."},
    {"id": "beach", "word": "beach", "cn": "海滩", "icon": "pl_beach",
     "ex": "We swim at the beach."},
    {"id": "airport", "word": "airport", "cn": "机场", "icon": "pl_airport",
     "ex": "Planes are at the airport."},
]

# ---- Phonics u_e / ew / ue / oo (long oo sound). Book example words are
# unverified (source_notes.md); these are self-chosen common-life words.
PHONICS = [
    {"id": "cube", "word": "cube", "cn": "立方体", "icon": "ph_cube", "pat": "u_e",
     "ex": "This is a cube."},
    {"id": "tube", "word": "tube", "cn": "管子", "icon": "ph_tube", "pat": "u_e",
     "ex": "The tube is long."},
    {"id": "new", "word": "new", "cn": "新的", "icon": "ph_new", "pat": "ew",
     "ex": "I have a new scooter."},
    {"id": "flew", "word": "flew", "cn": "飞（过去式）", "icon": "ph_flew", "pat": "ew",
     "ex": "The bird flew away."},
    {"id": "blue", "word": "blue", "cn": "蓝色", "icon": "ph_blue", "pat": "ue",
     "ex": "The sky is blue."},
    {"id": "glue", "word": "glue", "cn": "胶水", "icon": "ph_glue", "pat": "ue",
     "ex": "I use glue for my picture."},
    {"id": "moon", "word": "moon", "cn": "月亮", "icon": "ph_moon", "pat": "oo",
     "ex": "The moon is in the sky."},
    {"id": "zoo", "word": "zoo", "cn": "动物园", "icon": "ph_zoo", "pat": "oo",
     "ex": "We see lions at the zoo."},
    {"id": "spoon", "word": "spoon", "cn": "勺子", "icon": "ph_spoon", "pat": "oo",
     "ex": "I eat with a spoon."},
]

# ---- Sentence builders: I'd like to ... (pool 6, play 5) ----
LIKE_BUILDER = [
    {"pic": "tr_helicopter", "sent": "I'd like to fly a helicopter.", "distractor": "ride"},
    {"pic": "tr_lorry", "sent": "I'd like to drive a lorry.", "distractor": "fly"},
    {"pic": "tr_boat", "sent": "I'd like to sail a boat.", "distractor": "drive"},
    {"pic": "tr_motorbike", "sent": "I'd like to ride a motorbike.", "distractor": "sail"},
    {"pic": "tr_plane", "sent": "I'd like to go to Africa by plane.", "distractor": "on"},
    {"pic": "tr_scooter", "sent": "I'd like to ride a scooter.", "distractor": "drive"},
]

# ---- Sentence builders: present continuous Q&A (pool 6, play 4) ----
DOING_BUILDER = [
    {"pic": "tr_plane", "sent": "I'm flying a plane.", "distractor": "driving"},
    {"pic": "tr_boat", "sent": "She is sailing a boat.", "distractor": "riding"},
    {"pic": "tr_bus", "sent": "Are you driving a bus?", "distractor": "Is"},
    {"pic": "tr_bike", "sent": "No, I'm not riding a bike.", "distractor": "isn't"},
    {"pic": "act_wait", "sent": "They are waiting for a bus.", "distractor": "is"},
    {"pic": "act_fly", "sent": "What are you doing?", "distractor": "is"},
]

# ---- Phonics spelling trainer (pool 7, play 5) ----
SPELLING = [
    {"word": "cube", "pat": "u_e", "options": ["cube", "cewb", "cueb"]},
    {"word": "moon", "pat": "oo", "options": ["mewn", "moon", "muen"]},
    {"word": "blue", "pat": "ue", "options": ["bloo", "blue", "bluw"]},
    {"word": "new", "pat": "ew", "options": ["noo", "new", "nue"]},
    {"word": "zoo", "pat": "oo", "options": ["zew", "zoo", "zue"]},
    {"word": "glue", "pat": "ue", "options": ["gloo", "glue", "glew"]},
    {"word": "flew", "pat": "ew", "options": ["floo", "flew", "fleu"]},
]

# ---- Story: ORIGINAL retelling of "The bus trip" (Super Friends).
# Verified elements only: bus trip to the beach; sheep block the road and
# Whisper talks to them so they move; a tyre problem and Thunder helps the
# driver change the tyre; the bus actually goes to the airport; the driver
# kindly takes them to the beach; value = being generous. Dialogue below is
# our own simple-English retelling, NOT textbook text (source_notes.md).
STORY = [
    {"scene": "bustrip", "title": "The bus trip",
     "lines": ["Today the Super Friends go on a bus trip.",
               "They want to go to the beach.",
               "\"Off we go!\" says Flash."],
     "q": "Where do they want to go?",
     "options": ["To the beach.", "To school.", "To the park."],
     "answer": "To the beach.", "answer_word": "beach"},
    {"scene": "sheep", "title": "Sheep on the road",
     "lines": ["Oh no! Sheep are on the road.",
               "The bus stops.",
               "Whisper talks to the sheep, and they move."],
     "q": "Who talks to the sheep?",
     "options": ["Whisper.", "Thunder.", "Flash."],
     "answer": "Whisper.", "answer_word": "Whisper"},
    {"scene": "tyre", "title": "A tyre problem",
     "lines": ["Then the bus has a tyre problem.",
               "Thunder helps the driver.",
               "They change the tyre together."],
     "q": "Who helps the driver?",
     "options": ["Thunder.", "Misty.", "Whisper."],
     "answer": "Thunder.", "answer_word": "Thunder"},
    {"scene": "airport", "title": "The airport!",
     "lines": ["The bus goes to the airport!",
               "\"This is not the beach!\" says Misty.",
               "The driver smiles."],
     "q": "Where does the bus go?",
     "options": ["To the airport.", "To the beach.", "To the park."],
     "answer": "To the airport.", "answer_word": "airport"},
    {"scene": "kind", "title": "A generous driver",
     "lines": ["The driver is kind and generous.",
               "\"I can take you to the beach,\" he says.",
               "\"Thank you!\" say the Super Friends."],
     "q": "How is the driver?",
     "options": ["Kind and generous.", "Angry.", "Tired."],
     "answer": "Kind and generous.", "answer_word": "generous"},
    {"scene": "beach", "title": "At the beach",
     "lines": ["Now they are at the beach.",
               "They swim and play in the sea.",
               "\"What a great trip!\" says Whisper."],
     "q": "What do they do at the beach?",
     "options": ["Swim and play.", "Sleep.", "Drive a lorry."],
     "answer": "Swim and play.", "answer_word": "swim"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_helicopter", "target": "helicopter", "set": "transport",
     "options": ["helicopter", "bus", "taxi", "boat"]},
    {"audio": "w_scooter", "target": "scooter", "set": "transport",
     "options": ["scooter", "skateboard", "motorbike", "bus"]},
    {"audio": "w_fly", "target": "fly", "set": "actions",
     "options": ["fly", "sail", "drive", "ride"]},
    {"audio": "w_sea", "target": "sea", "set": "places",
     "options": ["sea", "sky", "street", "park"]},
    {"audio": "w_moon", "target": "moon", "set": "phonics",
     "options": ["moon", "zoo", "cube", "blue"]},
    {"audio": "w_taxi", "target": "taxi", "set": "transport",
     "options": ["taxi", "lorry", "bus", "motorbike"]},
]

# ---- Games ----
SCRAMBLE = ["taxi", "boat", "moon", "blue", "lorry", "scooter"]
MEMORY_TRANSPORT = ["helicopter", "boat", "lorry", "bus", "taxi", "motorbike"]
LISTEN_GAME = [
    {"audio": "w_boat", "target": "boat", "set": "transport",
     "options": ["boat", "bus", "taxi", "helicopter"]},
    {"audio": "w_skateboard", "target": "skateboard", "set": "transport",
     "options": ["skateboard", "scooter", "motorbike", "lorry"]},
    {"audio": "w_drive", "target": "drive", "set": "actions",
     "options": ["drive", "fly", "ride", "wait"]},
    {"audio": "w_airport", "target": "airport", "set": "places",
     "options": ["airport", "beach", "park", "street"]},
    {"audio": "w_blue", "target": "blue", "set": "phonics",
     "options": ["blue", "glue", "new", "spoon"]},
    {"audio": "w_motorbike", "target": "motorbike", "set": "transport",
     "options": ["motorbike", "scooter", "skateboard", "taxi"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "tr_helicopter",
     "options": ["helicopter", "bus", "boat"], "answer": "helicopter", "answer_word": "helicopter"},
    {"q": "Listen and choose the word.", "audio": "w_scooter",
     "options": ["scooter", "skateboard", "motorbike"], "answer": "scooter", "answer_word": "scooter"},
    {"q": "I'd like to ___ a lorry.",
     "options": ["drive", "fly", "sail"], "answer": "drive", "answer_word": "drive"},
    {"q": "She is ___ a boat.",
     "options": ["sailing", "driving", "riding"], "answer": "sailing", "answer_word": "sailing"},
    {"q": "What are you doing? I'm ___ a plane.",
     "options": ["flying", "driving", "waiting"], "answer": "flying", "answer_word": "flying"},
    {"q": "Where can a boat go?",
     "options": ["sea", "sky", "street"], "answer": "sea", "answer_word": "sea"},
    {"q": "Where can a helicopter go?",
     "options": ["sky", "sea", "park"], "answer": "sky", "answer_word": "sky"},
    {"q": "We wait for a ___.", "pic": "act_wait",
     "options": ["bus", "boat", "helicopter"], "answer": "bus", "answer_word": "bus"},
    {"q": "Which word has oo?",
     "options": ["moon", "cube", "blue"], "answer": "moon", "answer_word": "moon"},
    {"q": "Listen and choose the word.", "audio": "w_taxi",
     "options": ["taxi", "lorry", "bus"], "answer": "taxi", "answer_word": "taxi"},
    {"q": "Who talks to the sheep?",
     "options": ["Whisper", "Thunder", "Flash"], "answer": "Whisper", "answer_word": "Whisper"},
    {"q": "The driver is kind and ___.",
     "options": ["generous", "angry", "tired"], "answer": "generous", "answer_word": "generous"},
]

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def tiles_of(sent):
    """Split a sentence into builder tiles (words + final punctuation tile)."""
    import re
    toks = re.findall(r"[A-Za-z']+|[.,!?]", sent)
    tiles = []
    for t in toks:
        if t == "," and tiles:
            tiles[-1] = tiles[-1] + ","
        else:
            tiles.append(t)
    return tiles

def word_audio_id(word):
    import re
    w = word.lower().strip(".,!?")
    w = re.sub(r"[^a-z']", "", w)
    return "t_" + w.replace("'", "")

def build_clips():
    clips = {}
    clips["title"] = "Super Minds 2, Unit 7. Off we go!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The bus trip."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_great"] = "Great job!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_listen"] = "Listen!"
    clips["q_where"] = "Where can transport go?"
    for s in TRANSPORT + ACTIONS + PLACES + PHONICS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    # builders: sentences + tile words + distractor words
    for i, b in enumerate(LIKE_BUILDER):
        clips[f"lb_{i}"] = b["sent"]
    for i, b in enumerate(DOING_BUILDER):
        clips[f"db_{i}"] = b["sent"]
    tile_words = set()
    for b in LIKE_BUILDER + DOING_BUILDER:
        for t in tiles_of(b["sent"]):
            if t not in ".,!?":
                tile_words.add(t.strip(","))
        tile_words.add(b["distractor"])
    for w in sorted(tile_words):
        clips[word_audio_id(w)] = w
    # spelling words reuse w_<word> phonics clips (same spoken word)
    # story
    for pi, p in enumerate(STORY):
        for li, line in enumerate(p["lines"]):
            clips[f"st_{pi}_{li}"] = line
        clips[f"stq_{pi}"] = p["q"]
        for oi, o in enumerate(p["options"]):
            clips[f"sto_{pi}_{oi}"] = o
    # quiz questions + options (spoken form: blanks read aloud)
    for i, q in enumerate(QUIZ):
        clips[f"zq_{i}"] = q["q"].replace("___", "blank")
        for j, o in enumerate(q["options"]):
            clips[f"zo_{i}_{j}"] = o
    return clips

if __name__ == "__main__":
    c = build_clips()
    print("clips:", len(c))
