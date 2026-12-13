# -*- coding: utf-8 -*-
"""Single source of truth for SM3 Unit 2 'The picnic' app content.
Unit content verified in tools/source_notes.md (Super Minds 3, 2nd edition,
Unit 2 "The picnic", SB pp.22-33; Big Question "What's good to eat?").
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics invented.
Phonics example words are self-chosen common words (book examples unverified).
Expansion words (bread, milk, egg, cake, apple, orange + actions) are
labelled as expansion in source_notes.md."""

# ---- Food vocabulary (core 8) ----
FOOD = [
    {"id": "applejuice", "word": "apple juice", "cn": "苹果汁", "icon": "fd_applejuice",
     "ex": "There is some apple juice."},
    {"id": "cheese", "word": "cheese", "cn": "奶酪", "icon": "fd_cheese",
     "ex": "Is there any cheese?"},
    {"id": "lemonade", "word": "lemonade", "cn": "柠檬水", "icon": "fd_lemonade",
     "ex": "How about some lemonade?"},
    {"id": "salad", "word": "salad", "cn": "沙拉", "icon": "fd_salad",
     "ex": "How about a salad?"},
    {"id": "rolls", "word": "rolls", "cn": "小面包卷", "icon": "fd_rolls",
     "ex": "There are some rolls."},
    {"id": "soup", "word": "soup", "cn": "汤", "icon": "fd_soup",
     "ex": "Shall we make some soup?"},
    {"id": "vegetables", "word": "vegetables", "cn": "蔬菜", "icon": "fd_vegetables",
     "ex": "Vegetables are good to eat."},
    {"id": "water", "word": "water", "cn": "水", "icon": "fd_water",
     "ex": "There is some water."},
]

# ---- More food (expansion, common-life only) ----
MORE_FOOD = [
    {"id": "bread", "word": "bread", "cn": "面包", "icon": "fd_bread",
     "ex": "There is some bread."},
    {"id": "milk", "word": "milk", "cn": "牛奶", "icon": "fd_milk",
     "ex": "Is there any milk?"},
    {"id": "egg", "word": "egg", "cn": "鸡蛋", "icon": "fd_egg",
     "ex": "There are some eggs."},
    {"id": "cake", "word": "cake", "cn": "蛋糕", "icon": "fd_cake",
     "ex": "How about some cake?"},
    {"id": "apple", "word": "apple", "cn": "苹果", "icon": "fd_apple",
     "ex": "An apple is good to eat."},
    {"id": "orange", "word": "orange", "cn": "橙子", "icon": "fd_orange",
     "ex": "Are there any oranges?"},
]

# ---- Food actions (expansion) ----
ACTIONS = [
    {"id": "eat", "word": "eat", "cn": "吃", "icon": "act_eat",
     "ex": "We eat rolls at the picnic."},
    {"id": "drink", "word": "drink", "cn": "喝", "icon": "act_drink",
     "ex": "I drink some water."},
    {"id": "make", "word": "make", "cn": "做", "icon": "act_make",
     "ex": "Shall we make a salad?"},
    {"id": "carry", "word": "carry", "cn": "提；搬", "icon": "act_carry",
     "ex": "Ben can carry the basket."},
    {"id": "share", "word": "share", "cn": "分享", "icon": "act_share",
     "ex": "We share the cake."},
    {"id": "taste", "word": "taste", "cn": "品尝", "icon": "act_taste",
     "ex": "Taste the soup. Yum!"},
]

# ---- Phonics /ɪ/ (short i) and /aɪ/ (long i). Book example words are
# unverified (source_notes.md); these are self-chosen common-life words.
PHONICS = [
    {"id": "fish", "word": "fish", "cn": "鱼", "icon": "ph_fish", "pat": "/ɪ/ short i",
     "ex": "The fish is in the water."},
    {"id": "pig", "word": "pig", "cn": "猪", "icon": "ph_pig", "pat": "/ɪ/ short i",
     "ex": "The pig is pink."},
    {"id": "six", "word": "six", "cn": "六", "icon": "ph_six", "pat": "/ɪ/ short i",
     "ex": "There are six rolls."},
    {"id": "ship", "word": "ship", "cn": "船", "icon": "ph_ship", "pat": "/ɪ/ short i",
     "ex": "The ship is big."},
    {"id": "bike", "word": "bike", "cn": "自行车", "icon": "ph_bike", "pat": "/aɪ/ long i",
     "ex": "I ride my bike."},
    {"id": "five", "word": "five", "cn": "五", "icon": "ph_five", "pat": "/aɪ/ long i",
     "ex": "There are five apples."},
    {"id": "kite", "word": "kite", "cn": "风筝", "icon": "ph_kite", "pat": "/aɪ/ long i",
     "ex": "The kite is in the sky."},
    {"id": "nine", "word": "nine", "cn": "九", "icon": "ph_nine", "pat": "/aɪ/ long i",
     "ex": "There are nine eggs."},
]

# ---- Sentence builders: some / any (pool 6, play 5) ----
SOMEANY_BUILDER = [
    {"pic": "fd_cheese", "sent": "There is some cheese.", "distractor": "any"},
    {"pic": "fd_soup", "sent": "There isn't any soup.", "distractor": "some"},
    {"pic": "fd_lemonade", "sent": "Is there any lemonade?", "distractor": "some"},
    {"pic": "fd_rolls", "sent": "There are some rolls.", "distractor": "any"},
    {"pic": "fd_vegetables", "sent": "There aren't any vegetables.", "distractor": "some"},
    {"pic": "fd_orange", "sent": "Are there any oranges?", "distractor": "some"},
]

# ---- Sentence builders: suggestions Shall we / How about (pool 5, play 4) ----
SUGGEST_BUILDER = [
    {"pic": "fd_soup", "sent": "Shall we make some soup?", "distractor": "makes"},
    {"pic": "fd_lemonade", "sent": "How about some lemonade?", "distractor": "any"},
    {"pic": "fd_salad", "sent": "How about a salad?", "distractor": "an"},
    {"pic": "fd_rolls", "sent": "Shall we eat some rolls?", "distractor": "eats"},
    {"pic": "fd_water", "sent": "How about drinking some water?", "distractor": "drink"},
]

# ---- Phonics spelling trainer (pool 8, play 5) ----
SPELLING = [
    {"word": "fish", "pat": "/ɪ/ short i", "options": ["fish", "fesh", "faish"],
     "rule": "fish — short i /ɪ/, like pig and six."},
    {"word": "pig", "pat": "/ɪ/ short i", "options": ["peg", "pig", "paig"],
     "rule": "pig — short i /ɪ/, like fish and ship."},
    {"word": "ship", "pat": "/ɪ/ short i", "options": ["sheep", "ship", "shep"],
     "rule": "ship — short i /ɪ/, like fish and pig."},
    {"word": "six", "pat": "/ɪ/ short i", "options": ["seex", "six", "saix"],
     "rule": "six — short i /ɪ/, like pig and fish."},
    {"word": "bike", "pat": "/aɪ/ long i", "options": ["bick", "bike", "beek"],
     "rule": "bike — long i /aɪ/, like kite and five."},
    {"word": "kite", "pat": "/aɪ/ long i", "options": ["kit", "kite", "keet"],
     "rule": "kite — long i /aɪ/, like bike and nine."},
    {"word": "five", "pat": "/aɪ/ long i", "options": ["fiv", "five", "feev"],
     "rule": "five — long i /aɪ/, like bike and kite."},
    {"word": "nine", "pat": "/aɪ/ long i", "options": ["nin", "nine", "neen"],
     "rule": "nine — long i /aɪ/, like five and kite."},
]

# ---- Story: ORIGINAL retelling of "The golden apple".
# Verified elements only: Ben, Lucy and Buster have a picnic; a snake bites
# Buster and he is ill; a woman in the village sends them to an old man in a
# hut; he says Buster must eat a golden apple from a tree above a waterfall
# on top of the mountain; Horax and Zelda try to grab the apple first, Horax
# climbs and drops it; Ben finds the golden apple in the pool below, with a
# letter I next to it; value = Perseverance. Dialogue below is our own
# simple-English retelling, NOT textbook text (source_notes.md).
STORY = [
    {"scene": "picnic", "title": "A picnic",
     "lines": ["Ben, Lucy and Buster have a picnic.",
               "There is some cheese and there are some rolls.",
               "\"What's good to eat?\" asks Lucy."],
     "q": "Who has a picnic?",
     "options": ["Ben, Lucy and Buster.", "Horax and Zelda.", "An old man."],
     "answer": "Ben, Lucy and Buster.", "answer_word": "Ben, Lucy and Buster"},
    {"scene": "snake", "title": "Oh no, Buster!",
     "lines": ["Suddenly, a snake bites Buster!",
               "Poor Buster is ill.",
               "\"We must help him!\" says Ben."],
     "q": "Why is Buster ill?",
     "options": ["A snake bites him.", "He eats too much cake.", "He falls in the water."],
     "answer": "A snake bites him.", "answer_word": "snake"},
    {"scene": "village", "title": "The old man",
     "lines": ["A woman in the village helps them.",
               "\"Go to the old man in the hut,\" she says.",
               "The old man says, \"Buster must eat a golden apple.\""],
     "q": "What must Buster eat?",
     "options": ["A golden apple.", "Some soup.", "A salad."],
     "answer": "A golden apple.", "answer_word": "golden apple"},
    {"scene": "mountain", "title": "Up the mountain",
     "lines": ["The golden apple tree is on top of the mountain.",
               "It is above a waterfall.",
               "Ben and Lucy climb and climb. They don't give up."],
     "q": "Where is the golden apple tree?",
     "options": ["On top of the mountain.", "In the village.", "In the hut."],
     "answer": "On top of the mountain.", "answer_word": "mountain"},
    {"scene": "pool", "title": "Horax drops it!",
     "lines": ["Horax and Zelda want the apple first.",
               "Horax climbs the tree, but he drops the apple!",
               "Ben finds it in the pool below, with a letter I next to it."],
     "q": "Where does Ben find the golden apple?",
     "options": ["In the pool below.", "In the tree.", "In the basket."],
     "answer": "In the pool below.", "answer_word": "pool"},
    {"scene": "better", "title": "Buster is better",
     "lines": ["Buster eats the golden apple.",
               "Now Buster is better!",
               "\"We didn't give up!\" says Lucy."],
     "q": "How is Buster now?",
     "options": ["Better.", "Ill.", "Hungry."],
     "answer": "Better.", "answer_word": "Better"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_cheese", "target": "cheese", "set": "food",
     "options": ["cheese", "salad", "rolls", "soup"]},
    {"audio": "w_lemonade", "target": "lemonade", "set": "food",
     "options": ["lemonade", "applejuice", "water", "milk"]},
    {"audio": "w_vegetables", "target": "vegetables", "set": "food",
     "options": ["vegetables", "salad", "cheese", "rolls"]},
    {"audio": "w_carry", "target": "carry", "set": "actions",
     "options": ["carry", "eat", "drink", "make"]},
    {"audio": "w_fish", "target": "fish", "set": "phonics",
     "options": ["fish", "pig", "bike", "kite"]},
    {"audio": "w_applejuice", "target": "applejuice", "set": "food",
     "options": ["applejuice", "lemonade", "water", "soup"]},
]

# ---- Games ----
SCRAMBLE = ["cheese", "salad", "rolls", "water", "bread", "apple"]
MEMORY_FOOD = ["cheese", "salad", "rolls", "soup", "cake", "orange"]
LISTEN_GAME = [
    {"audio": "w_soup", "target": "soup", "set": "food",
     "options": ["soup", "salad", "cheese", "water"]},
    {"audio": "w_rolls", "target": "rolls", "set": "food",
     "options": ["rolls", "bread", "cake", "egg"]},
    {"audio": "w_drink", "target": "drink", "set": "actions",
     "options": ["drink", "eat", "taste", "share"]},
    {"audio": "w_water", "target": "water", "set": "food",
     "options": ["water", "lemonade", "milk", "applejuice"]},
    {"audio": "w_kite", "target": "kite", "set": "phonics",
     "options": ["kite", "bike", "fish", "pig"]},
    {"audio": "w_salad", "target": "salad", "set": "food",
     "options": ["salad", "vegetables", "soup", "cheese"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "fd_cheese",
     "options": ["cheese", "salad", "soup"], "answer": "cheese", "answer_word": "cheese"},
    {"q": "Listen and choose the word.", "audio": "w_lemonade",
     "options": ["lemonade", "apple juice", "water"], "answer": "lemonade", "answer_word": "lemonade"},
    {"q": "There is ___ cheese.",
     "options": ["some", "any", "an"], "answer": "some", "answer_word": "some"},
    {"q": "Is there ___ soup?",
     "options": ["any", "some", "a"], "answer": "any", "answer_word": "any"},
    {"q": "There aren't ___ rolls.",
     "options": ["any", "some", "a"], "answer": "any", "answer_word": "any"},
    {"q": "Are there ___ oranges?",
     "options": ["any", "some", "is"], "answer": "any", "answer_word": "any"},
    {"q": "Shall we ___ some soup?",
     "options": ["make", "makes", "making"], "answer": "make", "answer_word": "make"},
    {"q": "How about ___ salad?",
     "options": ["a", "an", "any"], "answer": "a", "answer_word": "a"},
    {"q": "How about ___ some water?",
     "options": ["drinking", "drink", "drinks"], "answer": "drinking", "answer_word": "drinking"},
    {"q": "Which word has long i /aɪ/?",
     "options": ["bike", "fish", "pig"], "answer": "bike", "answer_word": "bike"},
    {"q": "Listen and choose the word.", "audio": "w_vegetables",
     "options": ["vegetables", "salad", "rolls"], "answer": "vegetables", "answer_word": "vegetables"},
    {"q": "What must Buster eat?",
     "options": ["A golden apple.", "Some cheese.", "A salad."],
     "answer": "A golden apple.", "answer_word": "golden apple"},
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
    clips["title"] = "Super Minds 3, Unit 2. The picnic. What's good to eat?"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The golden apple."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_big"] = "What's good to eat?"
    for s in FOOD + MORE_FOOD + ACTIONS + PHONICS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    # builders: sentences + tile words + distractor words
    for i, b in enumerate(SOMEANY_BUILDER):
        clips[f"sa_{i}"] = b["sent"]
    for i, b in enumerate(SUGGEST_BUILDER):
        clips[f"sg_{i}"] = b["sent"]
    tile_words = set()
    for b in SOMEANY_BUILDER + SUGGEST_BUILDER:
        for t in tiles_of(b["sent"]):
            if t not in ".,!?":
                tile_words.add(t.strip(","))
        tile_words.add(b["distractor"])
    for w in sorted(tile_words):
        clips[word_audio_id(w)] = w
    # spelling words reuse w_<word> phonics clips (same spoken word);
    # spelling rules are shown as text only (not spoken), like Unit 7.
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
