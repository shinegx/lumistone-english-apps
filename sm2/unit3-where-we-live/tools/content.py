# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 3 'Where we live' app content.
Textbook facts supplied/verified by parent (Cambridge Map of book):
Unit 3 Where we live, Big Question "How can we find places?";
places in a town: train station, hospital, cinema, playground, cafe,
shop, street, bus stop, park, school, swimming pool.
Grammar: Has your town got a ...? Yes, it has. / No, it hasn't.;
The cinema is between the toy shop and Green Street / behind /
next to / in front of. Phonics tr, gr, dr. Story "The tree on the
track", value Perseverance.
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Phonics example words are self-chosen.
Variable names keep the Unit 4 engine's slots: TRANSPORT=places 1,
ACTIONS=places 2, PLACES=town words."""

TRANSPORT = [
    {"id": "train_station", "word": "train station", "cn": "火车站", "icon": "pl_train_station",
     "ex": "Has your town got a train station?"},
    {"id": "hospital", "word": "hospital", "cn": "医院", "icon": "pl_hospital",
     "ex": "The hospital is next to the park."},
    {"id": "cinema", "word": "cinema", "cn": "电影院", "icon": "pl_cinema",
     "ex": "The cinema is between the toy shop and Green Street."},
    {"id": "playground", "word": "playground", "cn": "游乐场", "icon": "pl_playground",
     "ex": "Has your town got a playground?"},
    {"id": "cafe", "word": "café", "cn": "咖啡馆", "icon": "pl_cafe",
     "ex": "The café is next to the cinema."},
    {"id": "shop", "word": "shop", "cn": "商店", "icon": "pl_shop",
     "ex": "Has your town got a shop?"},
    {"id": "street", "word": "street", "cn": "街道", "icon": "pl_street",
     "ex": "Green Street is a long street."},
    {"id": "bus_stop", "word": "bus stop", "cn": "公交站", "icon": "pl_bus_stop",
     "ex": "The bus stop is in front of the school."},
    {"id": "park", "word": "park", "cn": "公园", "icon": "pl_park",
     "ex": "Has your town got a park?"},
]

ACTIONS = [
    {"id": "school", "word": "school", "cn": "学校", "icon": "pl_school",
     "ex": "The school is next to the park."},
    {"id": "swimming_pool", "word": "swimming pool", "cn": "游泳池", "icon": "pl_swimming_pool",
     "ex": "Has your town got a swimming pool?"},
    {"id": "toy_shop", "word": "toy shop", "cn": "玩具店", "icon": "pl_toy_shop",
     "ex": "The toy shop is next to the cinema."},
    {"id": "library", "word": "library", "cn": "图书馆", "icon": "pl_library",
     "ex": "The library is behind the café."},
    {"id": "museum", "word": "museum", "cn": "博物馆", "icon": "pl_museum",
     "ex": "Has your town got a museum?"},
    {"id": "zoo", "word": "zoo", "cn": "动物园", "icon": "pl_zoo",
     "ex": "The zoo is next to the river."},
]

PLACES = [
    {"id": "town", "word": "town", "cn": "城镇", "icon": "tw_town",
     "ex": "I live in a small town."},
    {"id": "map", "word": "map", "cn": "地图", "icon": "tw_map",
     "ex": "Look at the map of our town."},
    {"id": "road", "word": "road", "cn": "马路", "icon": "tw_road",
     "ex": "The road is next to the river."},
    {"id": "bridge", "word": "bridge", "cn": "桥", "icon": "tw_bridge",
     "ex": "The bridge is over the river."},
    {"id": "river", "word": "river", "cn": "河", "icon": "tw_river",
     "ex": "The park is next to the river."},
    {"id": "corner", "word": "corner", "cn": "拐角", "icon": "tw_corner",
     "ex": "The café is on the corner."},
]

PHONICS = [
    {"id": "train", "word": "train", "cn": "火车", "icon": "ph_train", "pat": "tr",
     "ex": "The train is at the train station."},
    {"id": "tree", "word": "tree", "cn": "树", "icon": "ph_tree", "pat": "tr",
     "ex": "The tree is on the track."},
    {"id": "truck", "word": "truck", "cn": "卡车", "icon": "ph_truck", "pat": "tr",
     "ex": "The truck is on the road."},
    {"id": "green", "word": "green", "cn": "绿色", "icon": "ph_green", "pat": "gr",
     "ex": "Green Street is next to the park."},
    {"id": "grapes", "word": "grapes", "cn": "葡萄", "icon": "ph_grapes", "pat": "gr",
     "ex": "I like green grapes."},
    {"id": "grass", "word": "grass", "cn": "草", "icon": "ph_grass", "pat": "gr",
     "ex": "The grass in the park is green."},
    {"id": "dress", "word": "dress", "cn": "连衣裙", "icon": "ph_dress", "pat": "dr",
     "ex": "She has got a red dress."},
    {"id": "drum", "word": "drum", "cn": "鼓", "icon": "ph_drum", "pat": "dr",
     "ex": "I can play the drum."},
    {"id": "dragon", "word": "dragon", "cn": "龙", "icon": "ph_dragon", "pat": "dr",
     "ex": "The dragon is in the story."},
]

LIKE_BUILDER = [
    {"pic": "pl_park", "sent": "Has your town got a park?", "distractor": "Does"},
    {"pic": "pl_cinema", "sent": "Has your town got a cinema?", "distractor": "Is"},
    {"pic": "pl_hospital", "sent": "Has your town got a hospital?", "distractor": "Have"},
    {"pic": "pl_swimming_pool", "sent": "Has your town got a swimming pool?", "distractor": "Do"},
    {"pic": "pl_library", "sent": "Has your town got a library?", "distractor": "Are"},
    {"pic": "pl_toy_shop", "sent": "Has your town got a toy shop?", "distractor": "Can"},
]

DOING_BUILDER = [
    {"pic": "pl_cinema", "sent": "The cinema is between the toy shop and Green Street.", "distractor": "behind"},
    {"pic": "pl_park", "sent": "The park is behind the school.", "distractor": "front"},
    {"pic": "pl_bus_stop", "sent": "The bus stop is in front of the school.", "distractor": "behind"},
    {"pic": "pl_library", "sent": "The library is next to the café.", "distractor": "between"},
    {"pic": "pl_park", "sent": "Yes, it has.", "distractor": "haven't"},
    {"pic": "pl_zoo", "sent": "No, it hasn't.", "distractor": "has"},
]

SPELLING = [
    {"word": "train", "pat": "tr", "options": ["train", "trian", "trane"]},
    {"word": "tree", "pat": "tr", "options": ["tere", "tree", "tre"]},
    {"word": "green", "pat": "gr", "options": ["grean", "grene", "green"]},
    {"word": "grapes", "pat": "gr", "options": ["grapse", "grapes", "graps"]},
    {"word": "dress", "pat": "dr", "options": ["dres", "drss", "dress"]},
    {"word": "drum", "pat": "dr", "options": ["durm", "drum", "drumm"]},
    {"word": "dragon", "pat": "dr", "options": ["dragon", "dragun", "dargon"]},
]

STORY = [
    {"scene": "town", "title": "At the train station",
     "lines": ["It is a sunny day in the town.",
               "A train is coming to the station.",
               "The Super Friends are at the train station."],
     "q": "Where are the Super Friends?",
     "options": ["At the train station.", "At the cinema.", "In the swimming pool."],
     "answer": "At the train station.", "answer_word": "station"},
    {"scene": "tree", "title": "A tree on the track",
     "lines": ["Oh no! A big tree is on the track.",
               "The tree is in front of the train.",
               "The train cannot go."],
     "q": "What is on the track?",
     "options": ["A big tree.", "A bus.", "A shop."],
     "answer": "A big tree.", "answer_word": "tree"},
    {"scene": "push", "title": "Too heavy",
     "lines": ["The friends push the tree.",
               "The tree is too heavy.",
               "It does not move."],
     "q": "Is the tree light or heavy?",
     "options": ["Heavy.", "Light.", "Small."],
     "answer": "Heavy.", "answer_word": "heavy"},
    {"scene": "try", "title": "Try again",
     "lines": ["The friends keep trying.",
               "They push and push again.",
               "Slowly, the tree starts to move."],
     "q": "What do the friends do?",
     "options": ["They keep trying.", "They go home.", "They go to sleep."],
     "answer": "They keep trying.", "answer_word": "trying"},
    {"scene": "together", "title": "Together",
     "lines": ["More people come to help.",
               "Everyone pushes together.",
               "At last, the tree is off the track."],
     "q": "Who pushes the tree?",
     "options": ["Everyone.", "Nobody.", "Only the train."],
     "answer": "Everyone.", "answer_word": "everyone"},
    {"scene": "go", "title": "Keep trying",
     "lines": ["Now the track is clear.",
               "The train can go to the station.",
               "Keep trying and do not give up!"],
     "q": "What can the train do now?",
     "options": ["Go to the station.", "Swim in the pool.", "Fly to the park."],
     "answer": "Go to the station.", "answer_word": "station"},
]

VOCAB_CHECK = [
    {"audio": "w_train_station", "target": "train_station", "set": "transport",
     "options": ["train_station", "hospital", "cinema", "park"]},
    {"audio": "w_playground", "target": "playground", "set": "transport",
     "options": ["playground", "park", "shop", "bus_stop"]},
    {"audio": "w_school", "target": "school", "set": "actions",
     "options": ["school", "swimming_pool", "toy_shop", "library"]},
    {"audio": "w_bridge", "target": "bridge", "set": "places",
     "options": ["bridge", "town", "map", "river"]},
    {"audio": "w_dragon", "target": "dragon", "set": "phonics",
     "options": ["dragon", "dress", "drum", "train"]},
    {"audio": "w_cafe", "target": "cafe", "set": "transport",
     "options": ["cafe", "cinema", "shop", "hospital"]},
]

SCRAMBLE = ["park", "shop", "cinema", "street", "school", "bridge"]
MEMORY_TRANSPORT = ["park", "cinema", "hospital", "playground", "cafe", "street"]
LISTEN_GAME = [
    {"audio": "w_hospital", "target": "hospital", "set": "transport",
     "options": ["hospital", "cinema", "park", "shop"]},
    {"audio": "w_swimming_pool", "target": "swimming_pool", "set": "actions",
     "options": ["swimming_pool", "school", "museum", "zoo"]},
    {"audio": "w_map", "target": "map", "set": "places",
     "options": ["map", "town", "road", "corner"]},
    {"audio": "w_green", "target": "green", "set": "phonics",
     "options": ["green", "grapes", "grass", "tree"]},
    {"audio": "w_bus_stop", "target": "bus_stop", "set": "transport",
     "options": ["bus_stop", "train_station", "street", "playground"]},
    {"audio": "w_library", "target": "library", "set": "actions",
     "options": ["library", "museum", "toy_shop", "school"]},
]

QUIZ = [
    {"q": "What is this?", "pic": "pl_cinema",
     "options": ["cinema", "hospital", "library"],
     "answer": "cinema", "answer_word": "cinema"},
    {"q": "Listen and choose the word.", "audio": "w_park",
     "options": ["park", "shop", "street"],
     "answer": "park", "answer_word": "park"},
    {"q": "Has your town got a park? Yes, it ___.",
     "options": ["has", "have", "is"], "answer": "has", "answer_word": "has"},
    {"q": "Has your town got a zoo? No, it ___.",
     "options": ["hasn't", "haven't", "isn't"], "answer": "hasn't", "answer_word": "hasn't"},
    {"q": "The cinema is ___ the toy shop and Green Street.",
     "options": ["between", "next", "in front"], "answer": "between", "answer_word": "between"},
    {"q": "The park is behind the ___.", "pic": "pl_school",
     "options": ["school", "cinema", "shop"], "answer": "school", "answer_word": "school"},
    {"q": "The bus stop is in ___ of the school.",
     "options": ["front", "behind", "between"], "answer": "front", "answer_word": "front"},
    {"q": "The café is next ___ the cinema.",
     "options": ["to", "of", "in"], "answer": "to", "answer_word": "to"},
    {"q": "Which word has tr?",
     "options": ["train", "green", "dress"], "answer": "train", "answer_word": "train"},
    {"q": "Listen and choose the word.", "audio": "w_dragon",
     "options": ["dragon", "drum", "dress"],
     "answer": "dragon", "answer_word": "dragon"},
    {"q": "How can we find places? Look at a ___.",
     "options": ["map", "town", "bridge"], "answer": "map", "answer_word": "map"},
    {"q": "Keep trying and do not give ___!",
     "options": ["up", "in", "on"], "answer": "up", "answer_word": "up"},
]

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def tiles_of(sent):
    import re
    toks = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ']+|[.,!?]", sent)
    tiles = []
    for t in toks:
        if t == "," and tiles:
            tiles[-1] = tiles[-1] + ","
        else:
            tiles.append(t)
    return tiles

def word_audio_id(word):
    import re, unicodedata
    w = unicodedata.normalize("NFKD", word.lower().strip(".,!?"))
    w = "".join(c for c in w if not unicodedata.combining(c))
    w = re.sub(r"[^a-z']", "", w)
    return "t_" + w.replace("'", "")

def clip_text(text):
    t = text.strip()
    if t and t[-1] not in ".!?" and len(t.split()) <= 3:
        return t[0].upper() + t[1:] + "."
    return t

def build_clips():
    clips = {}
    clips["title"] = "Super Minds 2, Unit 3. Where we live!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The tree on the track."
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
    clips["q_where"] = "How can we find places?"
    for s in TRANSPORT + ACTIONS + PLACES + PHONICS:
        clips["w_" + s["id"]] = clip_text(s["word"])
        clips["x_" + s["id"]] = s["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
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
        clips[word_audio_id(w)] = clip_text(w)
    for pi, p in enumerate(STORY):
        for li, line in enumerate(p["lines"]):
            clips[f"st_{pi}_{li}"] = line
        clips[f"stq_{pi}"] = p["q"]
        for oi, o in enumerate(p["options"]):
            clips[f"sto_{pi}_{oi}"] = clip_text(o)
    for i, q in enumerate(QUIZ):
        clips[f"zq_{i}"] = q["q"].replace("___", "blank")
        for j, o in enumerate(q["options"]):
            clips[f"zo_{i}_{j}"] = clip_text(o)
    return clips

if __name__ == "__main__":
    c = build_clips()
    print("clips:", len(c))
