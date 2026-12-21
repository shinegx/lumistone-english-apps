# -*- coding: utf-8 -*-
"""SM3 Unit 6 'Gadgets' content.
Core vocabulary (10 gadgets) and grammar (comparatives + superlatives)
verified against Cambridge Super Minds 3 map of the course / parent notes:
lift, walkie-talkie, torch, CD player, mp3 player, mobile phone,
electric fan, laptop, electric toothbrush, games console.
All sentences/exercises/story are original writing; textbook items not reused.
Variable names mirror Unit 5: TASKS=core gadgets, TIME=comparative/superlative
grammar words, ACTIONS=more gadget words (expansion), PHONICS=self-chosen
long-vowel examples (book phonics: long vowel sounds)."""

TASKS = [
    {"id": "lift", "word": "lift", "cn": "电梯", "icon": "gd_lift", "ex": "The lift goes up and down."},
    {"id": "walkietalkie", "word": "walkie-talkie", "cn": "对讲机", "icon": "gd_walkietalkie", "ex": "I can talk on the walkie-talkie."},
    {"id": "torch", "word": "torch", "cn": "手电筒", "icon": "gd_torch", "ex": "The torch is small and bright."},
    {"id": "cdplayer", "word": "CD player", "cn": "CD播放机", "icon": "gd_cdplayer", "ex": "The CD player is bigger than the mp3 player."},
    {"id": "mp3player", "word": "mp3 player", "cn": "mp3播放器", "icon": "gd_mp3player", "ex": "The mp3 player is smaller than the CD player."},
    {"id": "mobilephone", "word": "mobile phone", "cn": "手机", "icon": "gd_mobilephone", "ex": "My mobile phone is newer than yours."},
    {"id": "electricfan", "word": "electric fan", "cn": "电风扇", "icon": "gd_electricfan", "ex": "The electric fan is bigger than the torch."},
    {"id": "laptop", "word": "laptop", "cn": "笔记本电脑", "icon": "gd_laptop", "ex": "This laptop is more expensive than the mobile phone."},
    {"id": "electrictoothbrush", "word": "electric toothbrush", "cn": "电动牙刷", "icon": "gd_electrictoothbrush", "ex": "The electric toothbrush is smaller than the laptop."},
    {"id": "gamesconsole", "word": "games console", "cn": "游戏机", "icon": "gd_gamesconsole", "ex": "The games console is more interesting than the CD player."},
]

TIME = [
    {"id": "bigger", "word": "bigger", "cn": "更大", "icon": "gr_bigger", "ex": "A laptop is bigger than a mobile phone."},
    {"id": "smaller", "word": "smaller", "cn": "更小", "icon": "gr_smaller", "ex": "A torch is smaller than an electric fan."},
    {"id": "cheaper", "word": "cheaper", "cn": "更便宜", "icon": "gr_cheaper", "ex": "This torch is cheaper than that torch."},
    {"id": "moreexpensive", "word": "more expensive", "cn": "更贵", "icon": "gr_moreexpensive", "ex": "A laptop is more expensive than a torch."},
    {"id": "thebiggest", "word": "the biggest", "cn": "最大的", "icon": "gr_thebiggest", "ex": "This is the biggest electric fan in the shop."},
    {"id": "themostexpensive", "word": "the most expensive", "cn": "最贵的", "icon": "gr_themostexpensive", "ex": "The laptop is the most expensive gadget here."},
]

ACTIONS = [
    {"id": "camera", "word": "camera", "cn": "照相机", "icon": "gd_camera", "ex": "The camera is smaller than the laptop."},
    {"id": "tablet", "word": "tablet", "cn": "平板电脑", "icon": "gd_tablet", "ex": "The tablet is bigger than the mobile phone."},
    {"id": "headphones", "word": "headphones", "cn": "耳机", "icon": "gd_headphones", "ex": "These headphones are cheaper than the games console."},
    {"id": "charger", "word": "charger", "cn": "充电器", "icon": "gd_charger", "ex": "The charger is smaller than the mobile phone."},
    {"id": "price", "word": "price", "cn": "价格", "icon": "gd_price", "ex": "Look at the price of the laptop."},
    {"id": "size", "word": "size", "cn": "尺寸", "icon": "gd_size", "ex": "The size of the torch is small."},
]

PHONICS = [
    {"id": "train", "word": "train", "cn": "火车", "icon": "ph_train", "pat": "ai /eɪ/", "ex": "The train is faster than the bike."},
    {"id": "rain", "word": "rain", "cn": "雨", "icon": "ph_rain", "pat": "ai /eɪ/", "ex": "I can hear the rain."},
    {"id": "tree", "word": "tree", "cn": "树", "icon": "ph_tree", "pat": "ee /iː/", "ex": "This tree is taller than that tree."},
    {"id": "bee", "word": "bee", "cn": "蜜蜂", "icon": "ph_bee", "pat": "ee /iː/", "ex": "The bee is smaller than the bird."},
    {"id": "boat", "word": "boat", "cn": "小船", "icon": "ph_boat", "pat": "oa /əʊ/", "ex": "The boat is slower than the train."},
    {"id": "coat", "word": "coat", "cn": "外套", "icon": "ph_coat", "pat": "oa /əʊ/", "ex": "My coat is warmer than yours."},
    {"id": "moon", "word": "moon", "cn": "月亮", "icon": "ph_moon", "pat": "oo /uː/", "ex": "The moon is brighter than the star."},
    {"id": "zoo", "word": "zoo", "cn": "动物园", "icon": "ph_zoo", "pat": "oo /uː/", "ex": "The zoo is bigger than the park."},
]

TIME_BUILDER = [
    {"pic": "gd_laptop", "sent": "The laptop is bigger than the mobile phone.", "distractor": "biggest"},
    {"pic": "gd_torch", "sent": "The torch is smaller than the electric fan.", "distractor": "smallest"},
    {"pic": "gd_mobilephone", "sent": "This mobile phone is cheaper than that laptop.", "distractor": "cheapest"},
    {"pic": "gd_gamesconsole", "sent": "The games console is more expensive than the torch.", "distractor": "most"},
    {"pic": "gd_electricfan", "sent": "The electric fan is bigger than the electric toothbrush.", "distractor": "biggest"},
    {"pic": "gd_cdplayer", "sent": "A laptop is more interesting than a CD player.", "distractor": "most"},
]

ADVERB_BUILDER = [
    {"pic": "gd_torch", "sent": "This is the smallest torch in the shop.", "distractor": "smaller"},
    {"pic": "gd_laptop", "sent": "The laptop is the most expensive gadget here.", "distractor": "more"},
    {"pic": "gd_electricfan", "sent": "This electric fan is the biggest fan in the room.", "distractor": "bigger"},
    {"pic": "gd_mobilephone", "sent": "It is the cheapest mobile phone in the shop.", "distractor": "cheaper"},
    {"pic": "gd_gamesconsole", "sent": "The games console is the most interesting gadget of all.", "distractor": "more"},
]

SPELLING = [
    {"word": "train", "pat": "ai /eɪ/", "options": ["train", "trane", "trayn"], "rule": "train — ai /eɪ/, like rain."},
    {"word": "rain", "pat": "ai /eɪ/", "options": ["rayne", "rain", "rane"], "rule": "rain — ai /eɪ/, like train."},
    {"word": "tree", "pat": "ee /iː/", "options": ["trea", "tree", "trey"], "rule": "tree — ee /iː/, like bee."},
    {"word": "bee", "pat": "ee /iː/", "options": ["bea", "bee", "bey"], "rule": "bee — ee /iː/, like tree."},
    {"word": "boat", "pat": "oa /əʊ/", "options": ["bote", "boat", "bowt"], "rule": "boat — oa /əʊ/, like coat."},
    {"word": "coat", "pat": "oa /əʊ/", "options": ["cote", "coat", "cowt"], "rule": "coat — oa /əʊ/, like boat."},
    {"word": "moon", "pat": "oo /uː/", "options": ["mune", "moon", "moan"], "rule": "moon — oo /uː/, like zoo."},
    {"word": "zoo", "pat": "oo /uː/", "options": ["zoe", "zoo", "zu"], "rule": "zoo — oo /uː/, like moon."},
]

STORY = [
    {"scene": "shop", "title": "The gadget shop",
     "lines": ["Ben and Lucy are in a gadget shop.", "\"Look at all the gadgets!\" says Lucy.", "\"Which one is the most interesting?\" asks Ben."],
     "q": "Where are Ben and Lucy?",
     "options": ["In a gadget shop.", "At school.", "In a park."],
     "answer": "In a gadget shop.", "answer_word": "gadget shop"},
    {"scene": "torch", "title": "Two torches",
     "lines": ["Lucy sees two torches.", "\"The red torch is smaller than the blue torch,\" she says.", "\"And it is cheaper too!\" says Ben."],
     "q": "Which torch is smaller?",
     "options": ["The red torch.", "The blue torch.", "The big torch."],
     "answer": "The red torch.", "answer_word": "red torch"},
    {"scene": "laptop", "title": "The laptop",
     "lines": ["\"This laptop is bigger than that tablet,\" says Ben.", "\"It is the most expensive gadget in the shop,\" says Lucy.", "Ben looks at the price."],
     "q": "What is the most expensive gadget in the shop?",
     "options": ["The laptop.", "The tablet.", "The torch."],
     "answer": "The laptop.", "answer_word": "laptop"},
    {"scene": "fan", "title": "The electric fan",
     "lines": ["\"It is hot in here,\" says Lucy.", "\"The electric fan is bigger than the one at home,\" says Ben.", "The fan makes the shop cooler."],
     "q": "Why is the fan good in the shop?",
     "options": ["It makes the shop cooler.", "It makes music.", "It takes photos."],
     "answer": "It makes the shop cooler.", "answer_word": "cooler"},
    {"scene": "console", "title": "The games console",
     "lines": ["\"The games console is more interesting than the CD player,\" says Ben.", "\"But the mp3 player is smaller,\" says Lucy.", "\"I can take it everywhere!\""],
     "q": "What can Lucy take everywhere?",
     "options": ["The mp3 player.", "The games console.", "The electric fan."],
     "answer": "The mp3 player.", "answer_word": "mp3 player"},
    {"scene": "home", "title": "The best gadget",
     "lines": ["\"The torch is the cheapest gadget of all,\" says Lucy.", "\"And the walkie-talkie is the most fun!\" says Ben.", "\"Gadgets are great!\" they say."],
     "q": "Which gadget is the cheapest of all?",
     "options": ["The torch.", "The walkie-talkie.", "The laptop."],
     "answer": "The torch.", "answer_word": "torch"},
]

# Listening checks: audio-only target, picture options with no text labels
# shown before answering; distractors are same-class gadgets.
VOCAB_CHECK = [
    {"audio": "w_laptop", "target": "laptop", "set": "tasks", "options": ["laptop", "tablet", "mobilephone", "gamesconsole"]},
    {"audio": "w_torch", "target": "torch", "set": "tasks", "options": ["torch", "electricfan", "lift", "walkietalkie"]},
    {"audio": "w_mobilephone", "target": "mobilephone", "set": "tasks", "options": ["mobilephone", "mp3player", "camera", "tablet"]},
    {"audio": "w_electricfan", "target": "electricfan", "set": "tasks", "options": ["electricfan", "lift", "torch", "electrictoothbrush"]},
    {"audio": "w_train", "target": "train", "set": "phonics", "options": ["train", "boat", "tree", "moon"]},
    {"audio": "w_camera", "target": "camera", "set": "actions", "options": ["camera", "headphones", "charger", "tablet"]},
]

SCRAMBLE = ["torch", "laptop", "lift", "camera", "tablet", "price"]
MEMORY_TASKS = ["lift", "torch", "laptop", "mobilephone", "electricfan", "gamesconsole"]
LISTEN_GAME = [
    {"audio": "w_walkietalkie", "target": "walkietalkie", "set": "tasks", "options": ["walkietalkie", "mobilephone", "torch", "lift"]},
    {"audio": "w_gamesconsole", "target": "gamesconsole", "set": "tasks", "options": ["gamesconsole", "laptop", "cdplayer", "tablet"]},
    {"audio": "w_cdplayer", "target": "cdplayer", "set": "tasks", "options": ["cdplayer", "mp3player", "gamesconsole", "headphones"]},
    {"audio": "w_headphones", "target": "headphones", "set": "actions", "options": ["headphones", "camera", "charger", "electrictoothbrush"]},
    {"audio": "w_electrictoothbrush", "target": "electrictoothbrush", "set": "tasks", "options": ["electrictoothbrush", "torch", "charger", "walkietalkie"]},
    {"audio": "w_mp3player", "target": "mp3player", "set": "tasks", "options": ["mp3player", "cdplayer", "mobilephone", "camera"]},
]

QUIZ = [
    {"q": "What is this?", "pic": "gd_gamesconsole", "options": ["games console", "laptop", "electric fan"], "answer": "games console", "answer_word": "games console"},
    {"q": "Listen and choose the word.", "audio": "w_walkietalkie", "options": ["walkie-talkie", "mobile phone", "electric toothbrush"], "answer": "walkie-talkie", "answer_word": "walkie-talkie"},
    {"q": "A laptop is ___ than a mobile phone.", "options": ["bigger", "biggest", "big"], "answer": "bigger", "answer_word": "bigger"},
    {"q": "A torch is ___ than an electric fan.", "options": ["smaller", "smallest", "small"], "answer": "smaller", "answer_word": "smaller"},
    {"q": "This laptop is ___ than that tablet.", "options": ["more expensive", "most expensive", "expensiver"], "answer": "more expensive", "answer_word": "more expensive"},
    {"q": "This is the ___ torch in the shop.", "options": ["smallest", "smaller", "small"], "answer": "smallest", "answer_word": "smallest"},
    {"q": "The laptop is the ___ gadget here.", "options": ["most expensive", "more expensive", "expensive"], "answer": "most expensive", "answer_word": "most expensive"},
    {"q": "This mobile phone is ___ than that one.", "options": ["cheaper", "cheapest", "cheap"], "answer": "cheaper", "answer_word": "cheaper"},
    {"q": "It is the ___ mobile phone in the shop.", "options": ["cheapest", "cheaper", "cheap"], "answer": "cheapest", "answer_word": "cheapest"},
    {"q": "Which word has ai?", "options": ["train", "tree", "boat"], "answer": "train", "answer_word": "train"},
    {"q": "Listen and choose the word.", "audio": "w_electricfan", "options": ["electric fan", "electric toothbrush", "games console"], "answer": "electric fan", "answer_word": "electric fan"},
    {"q": "Which gadget is the cheapest of all in the story?", "options": ["The torch.", "The laptop.", "The walkie-talkie."], "answer": "The torch.", "answer_word": "torch"},
]

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def tiles_of(sent):
    import re
    toks = re.findall(r"[A-Za-zÀ-ÿ']+|[.,!?]", sent)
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
    clips["title"] = "Super Minds 3, Unit 6. Gadgets. Which gadget is the most interesting?"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The gadget shop."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_big"] = "Which gadget is the most interesting?"
    for s in TASKS + TIME + ACTIONS + PHONICS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    for i, b in enumerate(TIME_BUILDER):
        clips[f"tm_{i}"] = b["sent"]
    for i, b in enumerate(ADVERB_BUILDER):
        clips[f"av_{i}"] = b["sent"]
    tile_words = set()
    for b in TIME_BUILDER + ADVERB_BUILDER:
        for t in tiles_of(b["sent"]):
            if t not in ".,!?":
                tile_words.add(t.strip(","))
        tile_words.add(b["distractor"])
    for w in sorted(tile_words):
        clips[word_audio_id(w)] = w
    for pi, p in enumerate(STORY):
        for li, line in enumerate(p["lines"]):
            clips[f"st_{pi}_{li}"] = line
        clips[f"stq_{pi}"] = p["q"]
        for oi, o in enumerate(p["options"]):
            clips[f"sto_{pi}_{oi}"] = o
    for i, q in enumerate(QUIZ):
        clips[f"zq_{i}"] = q["q"].replace("___", "blank")
        for j, o in enumerate(q["options"]):
            clips[f"zo_{i}_{j}"] = o
    return clips

if __name__ == "__main__":
    print("clips:", len(build_clips()))
