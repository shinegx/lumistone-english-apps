# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 2 'The zoo' app content.
Textbook facts verified 2026-12-20 against Cambridge Super Minds 2
(2nd edition Map of the book / frontmatter, assets.cambridge.org):
Unit 2 The zoo (pages 22-33), Big Question "Where do animals live?";
animals: polar bear, bear, zebra, crocodile, hippo, tiger, parrot,
monkey, snake. Language focus: likes / doesn't like;
Does (Mark/Emma) like (bananas)? Yes, he/she does. / No, he/she doesn't.
Phonics: the letter sounds ie and y. Story "The zoo keeper",
value Helping people. Think and learn: habitats.
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Extension animals (elephant/lion/giraffe/penguin/kangaroo/
panda), habitat words and phonics example words are self-chosen
common-life words, not claimed as the book's list.
Variable names keep the Unit 3 engine's slots: TRANSPORT=animals 1,
ACTIONS=animals 2, PLACES=habitats."""

TRANSPORT = [
    {"id": "zebra", "word": "zebra", "cn": "斑马", "icon": "an_zebra",
     "ex": "The zebra likes grass."},
    {"id": "monkey", "word": "monkey", "cn": "猴子", "icon": "an_monkey",
     "ex": "The monkey likes bananas."},
    {"id": "hippo", "word": "hippo", "cn": "河马", "icon": "an_hippo",
     "ex": "The hippo likes water."},
    {"id": "parrot", "word": "parrot", "cn": "鹦鹉", "icon": "an_parrot",
     "ex": "The parrot likes fruit."},
    {"id": "snake", "word": "snake", "cn": "蛇", "icon": "an_snake",
     "ex": "The snake doesn't like snow."},
    {"id": "bear", "word": "bear", "cn": "熊", "icon": "an_bear",
     "ex": "The bear likes fish."},
    {"id": "tiger", "word": "tiger", "cn": "老虎", "icon": "an_tiger",
     "ex": "The tiger doesn't like bananas."},
    {"id": "crocodile", "word": "crocodile", "cn": "鳄鱼", "icon": "an_crocodile",
     "ex": "The crocodile likes meat."},
    {"id": "polar_bear", "word": "polar bear", "cn": "北极熊", "icon": "an_polar_bear",
     "ex": "The polar bear likes snow."},
]

ACTIONS = [
    {"id": "elephant", "word": "elephant", "cn": "大象", "icon": "an_elephant",
     "ex": "The elephant likes fruit."},
    {"id": "lion", "word": "lion", "cn": "狮子", "icon": "an_lion",
     "ex": "The lion likes meat."},
    {"id": "giraffe", "word": "giraffe", "cn": "长颈鹿", "icon": "an_giraffe",
     "ex": "The giraffe likes leaves."},
    {"id": "penguin", "word": "penguin", "cn": "企鹅", "icon": "an_penguin",
     "ex": "The penguin doesn't like hot weather."},
    {"id": "kangaroo", "word": "kangaroo", "cn": "袋鼠", "icon": "an_kangaroo",
     "ex": "The kangaroo likes grass."},
    {"id": "panda", "word": "panda", "cn": "熊猫", "icon": "an_panda",
     "ex": "The panda likes bamboo."},
]

PLACES = [
    {"id": "zoo", "word": "zoo", "cn": "动物园", "icon": "hb_zoo",
     "ex": "We see animals at the zoo."},
    {"id": "grassland", "word": "grassland", "cn": "草原", "icon": "hb_grassland",
     "ex": "Zebras live in the grassland."},
    {"id": "jungle", "word": "jungle", "cn": "丛林", "icon": "hb_jungle",
     "ex": "Tigers live in the jungle."},
    {"id": "ocean", "word": "ocean", "cn": "海洋", "icon": "hb_ocean",
     "ex": "Polar bears swim in the ocean."},
    {"id": "river", "word": "river", "cn": "河", "icon": "hb_river",
     "ex": "Crocodiles swim in the river."},
    {"id": "snow", "word": "snow", "cn": "雪", "icon": "hb_snow",
     "ex": "Polar bears play in the snow."},
]

PHONICS = [
    {"id": "pie", "word": "pie", "cn": "馅饼", "icon": "ph_pie", "pat": "ie",
     "ex": "I like apple pie."},
    {"id": "tie", "word": "tie", "cn": "领带", "icon": "ph_tie", "pat": "ie",
     "ex": "He has got a blue tie."},
    {"id": "fries", "word": "fries", "cn": "薯条", "icon": "ph_fries", "pat": "ie",
     "ex": "I like fries."},
    {"id": "fly", "word": "fly", "cn": "飞", "icon": "ph_fly", "pat": "y",
     "ex": "The parrot can fly."},
    {"id": "sky", "word": "sky", "cn": "天空", "icon": "ph_sky", "pat": "y",
     "ex": "Look at the blue sky."},
    {"id": "cry", "word": "cry", "cn": "哭", "icon": "ph_cry", "pat": "y",
     "ex": "Don't cry!"},
    {"id": "my", "word": "my", "cn": "我的", "icon": "ph_my", "pat": "y",
     "ex": "This is my book."},
    {"id": "dry", "word": "dry", "cn": "干的", "icon": "ph_dry", "pat": "y",
     "ex": "The towel is dry."},
    {"id": "try", "word": "try", "cn": "试一试", "icon": "ph_try", "pat": "y",
     "ex": "Try again!"},
]

LIKE_BUILDER = [
    {"pic": "an_monkey", "sent": "The monkey likes bananas.", "distractor": "doesn't"},
    {"pic": "an_zebra", "sent": "The zebra likes grass.", "distractor": "doesn't"},
    {"pic": "an_tiger", "sent": "The tiger doesn't like bananas.", "distractor": "likes"},
    {"pic": "an_parrot", "sent": "The parrot likes fruit.", "distractor": "don't"},
    {"pic": "an_snake", "sent": "The snake doesn't like snow.", "distractor": "likes"},
    {"pic": "an_zebra", "sent": "Emma likes zebras.", "distractor": "doesn't"},
]

DOING_BUILDER = [
    {"pic": "an_hippo", "sent": "Does the hippo like water?", "distractor": "Do"},
    {"pic": "an_snake", "sent": "Does Mark like snakes?", "distractor": "Do"},
    {"pic": "an_parrot", "sent": "Does Emma like parrots?", "distractor": "Do"},
    {"pic": "an_monkey", "sent": "Yes, he does.", "distractor": "do"},
    {"pic": "an_panda", "sent": "Yes, she does.", "distractor": "do"},
    {"pic": "an_polar_bear", "sent": "No, it doesn't.", "distractor": "does"},
]

SPELLING = [
    {"word": "pie", "pat": "ie", "options": ["pie", "pei", "piy"]},
    {"word": "tie", "pat": "ie", "options": ["tei", "tie", "tiy"]},
    {"word": "fries", "pat": "ie", "options": ["frise", "fryes", "fries"]},
    {"word": "fly", "pat": "y", "options": ["fli", "flie", "fly"]},
    {"word": "sky", "pat": "y", "options": ["sky", "ski", "skye"]},
    {"word": "cry", "pat": "y", "options": ["cri", "cry", "crie"]},
    {"word": "dry", "pat": "y", "options": ["dri", "drie", "dry"]},
]

STORY = [
    {"scene": "zoo", "title": "At the zoo",
     "lines": ["It is a sunny day at the zoo.",
               "The zoo keeper is feeding the animals.",
               "The monkeys like bananas."],
     "q": "What do the monkeys like?",
     "options": ["Bananas.", "Fish.", "Grass."],
     "answer": "Bananas.", "answer_word": "bananas"},
    {"scene": "lost", "title": "A lost baby zebra",
     "lines": ["Oh no! The baby zebra is lost.",
               "It cannot find its mum.",
               "The baby zebra cries and cries."],
     "q": "Who is lost?",
     "options": ["The baby zebra.", "The tiger.", "The parrot."],
     "answer": "The baby zebra.", "answer_word": "zebra"},
    {"scene": "keeper", "title": "The zoo keeper helps",
     "lines": ["The zoo keeper looks for the baby zebra.",
               "She looks behind the trees.",
               "She looks next to the river."],
     "q": "Who looks for the baby zebra?",
     "options": ["The zoo keeper.", "The monkey.", "The bear."],
     "answer": "The zoo keeper.", "answer_word": "keeper"},
    {"scene": "grassland", "title": "Mum is here",
     "lines": ["At last, she finds the mum.",
               "The mum is in the grassland.",
               "The baby zebra runs to its mum."],
     "q": "Where is the mum?",
     "options": ["In the grassland.", "In the ocean.", "In the snow."],
     "answer": "In the grassland.", "answer_word": "grassland"},
    {"scene": "water", "title": "Some water",
     "lines": ["The zoo keeper gives them water.",
               "The zebras drink the water.",
               "They are happy now."],
     "q": "What does the keeper give them?",
     "options": ["Water.", "Bananas.", "Fish."],
     "answer": "Water.", "answer_word": "water"},
    {"scene": "safe", "title": "Safe and happy",
     "lines": ["Helping animals is good.",
               "The zoo keeper smiles.",
               "The baby zebra is safe with its mum."],
     "q": "How is the baby zebra now?",
     "options": ["Safe with its mum.", "Lost.", "In the river."],
     "answer": "Safe with its mum.", "answer_word": "safe"},
]

VOCAB_CHECK = [
    {"audio": "w_zebra", "target": "zebra", "set": "transport",
     "options": ["zebra", "monkey", "tiger", "bear"]},
    {"audio": "w_crocodile", "target": "crocodile", "set": "transport",
     "options": ["crocodile", "snake", "hippo", "parrot"]},
    {"audio": "w_elephant", "target": "elephant", "set": "actions",
     "options": ["elephant", "lion", "giraffe", "panda"]},
    {"audio": "w_jungle", "target": "jungle", "set": "places",
     "options": ["jungle", "grassland", "ocean", "river"]},
    {"audio": "w_pie", "target": "pie", "set": "phonics",
     "options": ["pie", "tie", "fly", "sky"]},
    {"audio": "w_polar_bear", "target": "polar_bear", "set": "transport",
     "options": ["polar_bear", "bear", "hippo", "zebra"]},
]

SCRAMBLE = ["zebra", "monkey", "tiger", "snake", "hippo", "panda"]
MEMORY_TRANSPORT = ["zebra", "monkey", "tiger", "bear", "snake", "parrot"]
LISTEN_GAME = [
    {"audio": "w_monkey", "target": "monkey", "set": "transport",
     "options": ["monkey", "hippo", "snake", "bear"]},
    {"audio": "w_parrot", "target": "parrot", "set": "transport",
     "options": ["parrot", "tiger", "zebra", "crocodile"]},
    {"audio": "w_penguin", "target": "penguin", "set": "actions",
     "options": ["penguin", "kangaroo", "panda", "lion"]},
    {"audio": "w_grassland", "target": "grassland", "set": "places",
     "options": ["grassland", "jungle", "snow", "zoo"]},
    {"audio": "w_fries", "target": "fries", "set": "phonics",
     "options": ["fries", "pie", "tie", "sky"]},
    {"audio": "w_tiger", "target": "tiger", "set": "transport",
     "options": ["tiger", "bear", "monkey", "hippo"]},
]

QUIZ = [
    {"q": "What is this?", "pic": "an_tiger",
     "options": ["tiger", "zebra", "bear"],
     "answer": "tiger", "answer_word": "tiger"},
    {"q": "Listen and choose the word.", "audio": "w_monkey",
     "options": ["monkey", "hippo", "snake"],
     "answer": "monkey", "answer_word": "monkey"},
    {"q": "Emma ___ bananas.",
     "options": ["likes", "like", "liking"], "answer": "likes", "answer_word": "likes"},
    {"q": "The tiger ___ like bananas.",
     "options": ["doesn't", "don't", "isn't"], "answer": "doesn't", "answer_word": "doesn't"},
    {"q": "___ Mark like snakes?",
     "options": ["Does", "Do", "Is"], "answer": "Does", "answer_word": "Does"},
    {"q": "Yes, he ___.",
     "options": ["does", "do", "is"], "answer": "does", "answer_word": "does"},
    {"q": "No, she ___.",
     "options": ["doesn't", "don't", "isn't"], "answer": "doesn't", "answer_word": "doesn't"},
    {"q": "Listen and choose the word.", "audio": "w_crocodile",
     "options": ["crocodile", "snake", "hippo"],
     "answer": "crocodile", "answer_word": "crocodile"},
    {"q": "Which word has ie?",
     "options": ["pie", "fly", "sky"], "answer": "pie", "answer_word": "pie"},
    {"q": "Listen and choose the word.", "audio": "w_fly",
     "options": ["fly", "cry", "dry"], "answer": "fly", "answer_word": "fly"},
    {"q": "Where do zebras live?",
     "options": ["In the grassland.", "In the ocean.", "In the snow."],
     "answer": "In the grassland.", "answer_word": "grassland"},
    {"q": "The zoo keeper helps the ___.",
     "options": ["animals", "cars", "books"], "answer": "animals", "answer_word": "animals"},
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
    clips["title"] = "Super Minds 2, Unit 2. The zoo!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The zoo keeper."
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
    clips["q_where"] = "Where do animals live?"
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
        clips[f"zq_{i}"] = q["q"].replace("___", "blank").replace(" ie?", " I E?")
        for j, o in enumerate(q["options"]):
            clips[f"zo_{i}_{j}"] = clip_text(o)
    return clips

if __name__ == "__main__":
    c = build_clips()
    print("clips:", len(c))
