# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 4 'The market' app content.
Verified in tools/source_notes.md (Super Minds 2, 2nd edition, Unit 4
"The market", SB pp.46-57; Big Question "How can we buy food?").
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Phonics example words are self-chosen.
Variable names keep the Unit 9 engine's slots: TRANSPORT=food 1,
ACTIONS=food 2, PLACES=market words."""

# ---- Food 1 (core, verified) ----
TRANSPORT = [
    {"id": "tomatoes", "word": "tomatoes", "cn": "西红柿", "icon": "fd_tomatoes",
     "ex": "Would you like some tomatoes?"},
    {"id": "beans", "word": "beans", "cn": "豆角", "icon": "fd_beans",
     "ex": "Are there any beans in the basket?"},
    {"id": "greens", "word": "greens", "cn": "青菜", "icon": "fd_greens",
     "ex": "The greens are fresh and green."},
    {"id": "potatoes", "word": "potatoes", "cn": "土豆", "icon": "fd_potatoes",
     "ex": "We have potatoes for dinner."},
    {"id": "kiwis", "word": "kiwis", "cn": "猕猴桃", "icon": "fd_kiwis",
     "ex": "Would you like some kiwis?"},
    {"id": "lemons", "word": "lemons", "cn": "柠檬", "icon": "fd_lemons",
     "ex": "The lemons are yellow and sour."},
    {"id": "grapes", "word": "grapes", "cn": "葡萄", "icon": "fd_grapes",
     "ex": "Would you like some grapes?"},
    {"id": "eggs", "word": "eggs", "cn": "鸡蛋", "icon": "fd_eggs",
     "ex": "Are there any eggs in the fridge?"},
    {"id": "watermelons", "word": "watermelons", "cn": "西瓜", "icon": "fd_watermelons",
     "ex": "The watermelons are big and sweet."},
]

# ---- Food 2 (core bread/mangos + supporting fish/apple/pear/banana) ----
ACTIONS = [
    {"id": "bread", "word": "bread", "cn": "面包", "icon": "fd_bread",
     "ex": "Is there any bread in the basket?"},
    {"id": "mangos", "word": "mangos", "cn": "芒果", "icon": "fd_mangos",
     "ex": "Would you like some mangos?"},
    {"id": "fish", "word": "fish", "cn": "鱼", "icon": "fd_fish",
     "ex": "Is there any fish for dinner?"},
    {"id": "apple", "word": "apple", "cn": "苹果", "icon": "fd_apple",
     "ex": "Would you like an apple?"},
    {"id": "pear", "word": "pear", "cn": "梨", "icon": "fd_pear",
     "ex": "Are there any pears in the fridge?"},
    {"id": "banana", "word": "banana", "cn": "香蕉", "icon": "fd_banana",
     "ex": "Would you like a banana?"},
]

# ---- Market words (supporting) ----
PLACES = [
    {"id": "market", "word": "market", "cn": "市场", "icon": "mk_market",
     "ex": "We buy food at the market."},
    {"id": "basket", "word": "basket", "cn": "篮子", "icon": "mk_basket",
     "ex": "The eggs are in the basket."},
    {"id": "fridge", "word": "fridge", "cn": "冰箱", "icon": "mk_fridge",
     "ex": "The milk is in the fridge."},
    {"id": "shop", "word": "shop", "cn": "商店", "icon": "mk_shop",
     "ex": "The shop is next to the market."},
    {"id": "list", "word": "list", "cn": "清单", "icon": "mk_list",
     "ex": "Mum has a shopping list."},
    {"id": "money", "word": "money", "cn": "钱", "icon": "mk_money",
     "ex": "We pay money for food."},
]

# ---- Phonics w / wh. Book example words unverified; self-chosen. ----
PHONICS = [
    {"id": "water", "word": "water", "cn": "水", "icon": "ph_water", "pat": "w",
     "ex": "Would you like some water?"},
    {"id": "window", "word": "window", "cn": "窗户", "icon": "ph_window", "pat": "w",
     "ex": "Open the window, please."},
    {"id": "watch", "word": "watch", "cn": "手表", "icon": "ph_watch", "pat": "w",
     "ex": "My watch is blue."},
    {"id": "white", "word": "white", "cn": "白色", "icon": "ph_white", "pat": "wh",
     "ex": "The eggs are white."},
    {"id": "whale", "word": "whale", "cn": "鲸鱼", "icon": "ph_whale", "pat": "wh",
     "ex": "The whale is very big."},
    {"id": "wheel", "word": "wheel", "cn": "轮子", "icon": "ph_wheel", "pat": "wh",
     "ex": "The bus has four wheels."},
    {"id": "wheat", "word": "wheat", "cn": "小麦", "icon": "ph_wheat", "pat": "wh",
     "ex": "Bread comes from wheat."},
    {"id": "web", "word": "web", "cn": "蜘蛛网", "icon": "ph_web", "pat": "w",
     "ex": "The spider has a web."},
    {"id": "whistle", "word": "whistle", "cn": "口哨", "icon": "ph_whistle", "pat": "wh",
     "ex": "Blow the whistle!"},
]

# ---- Sentence builders: Would you like...? (pool 6, play 5) ----
LIKE_BUILDER = [
    {"pic": "fd_tomatoes", "sent": "Would you like some tomatoes?", "distractor": "Do"},
    {"pic": "fd_bread", "sent": "Would you like some bread?", "distractor": "Are"},
    {"pic": "fd_apple", "sent": "Would you like an apple?", "distractor": "Is"},
    {"pic": "fd_grapes", "sent": "Would you like some grapes?", "distractor": "Does"},
    {"pic": "fd_banana", "sent": "Would you like a banana?", "distractor": "Am"},
    {"pic": "fd_kiwis", "sent": "Would you like some kiwis?", "distractor": "Did"},
]

# ---- Sentence builders: Is/Are there any...? + answers (pool 6, play 4) ----
DOING_BUILDER = [
    {"pic": "mk_fridge", "sent": "Are there any eggs in the fridge?", "distractor": "Is"},
    {"pic": "mk_basket", "sent": "Is there any bread in the basket?", "distractor": "Are"},
    {"pic": "fd_pear", "sent": "Are there any pears in the fridge?", "distractor": "some"},
    {"pic": "fd_fish", "sent": "Is there any fish for dinner?", "distractor": "are"},
    {"pic": "fd_grapes", "sent": "Yes, please. I like grapes.", "distractor": "thank"},
    {"pic": "fd_lemons", "sent": "No, thank you. Lemons are sour.", "distractor": "please"},
]

# ---- Phonics spelling trainer (pool 7, play 5) ----
SPELLING = [
    {"word": "water", "pat": "w", "options": ["water", "whater", "watter"]},
    {"word": "window", "pat": "w", "options": ["whindow", "window", "windo"]},
    {"word": "white", "pat": "wh", "options": ["wite", "white", "whitte"]},
    {"word": "whale", "pat": "wh", "options": ["wale", "whale", "whalle"]},
    {"word": "wheel", "pat": "wh", "options": ["weel", "wheel", "whell"]},
    {"word": "watch", "pat": "w", "options": ["whatch", "watch", "wach"]},
    {"word": "wheat", "pat": "wh", "options": ["weat", "wheat", "wheet"]},
]

# ---- Story: ORIGINAL retelling on "Bad apples" value (cheating doesn't
# pay). Dialogue is our own, NOT textbook text. ----
STORY = [
    {"scene": "market", "title": "At the market",
     "lines": ["The Super Friends are at the market.",
               "\"Look at the apples!\" says Misty.",
               "The apples are red and big."],
     "q": "Where are the Super Friends?",
     "options": ["At the market.", "At school.", "In the park."],
     "answer": "At the market.", "answer_word": "market"},
    {"scene": "apples", "title": "Good apples, bad apples",
     "lines": ["Some apples are good and sweet.",
               "Some apples are bad inside.",
               "\"We must be honest,\" says Flash."],
     "q": "What must the friends be?",
     "options": ["Honest.", "Fast.", "Quiet."],
     "answer": "Honest.", "answer_word": "honest"},
    {"scene": "trick", "title": "A bad trick",
     "lines": ["A man puts bad apples under good apples.",
               "\"That is cheating!\" says Thunder.",
               "Cheating is not fair."],
     "q": "What is the man doing?",
     "options": ["Cheating.", "Sleeping.", "Singing."],
     "answer": "Cheating.", "answer_word": "cheating"},
    {"scene": "tell", "title": "Tell the truth",
     "lines": ["\"Please tell the truth,\" says Whisper.",
               "The man looks at the bad apples.",
               "\"You are right. I am sorry.\""],
     "q": "What does the man say?",
     "options": ["I am sorry.", "Go away.", "Thank you."],
     "answer": "I am sorry.", "answer_word": "sorry"},
    {"scene": "good", "title": "Only good apples",
     "lines": ["Now there are only good apples.",
               "\"Would you like an apple?\" asks the man.",
               "\"Yes, please!\" say the friends."],
     "q": "What apples are there now?",
     "options": ["Only good apples.", "Only bad apples.", "No apples."],
     "answer": "Only good apples.", "answer_word": "good"},
    {"scene": "happy", "title": "Honest is best",
     "lines": ["The friends eat the sweet apples.",
               "Everyone is happy at the market.",
               "Cheating doesn't pay!"],
     "q": "What doesn't pay?",
     "options": ["Cheating.", "Sharing.", "Helping."],
     "answer": "Cheating.", "answer_word": "cheating"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_tomatoes", "target": "tomatoes", "set": "transport",
     "options": ["tomatoes", "potatoes", "lemons", "grapes"]},
    {"audio": "w_watermelons", "target": "watermelons", "set": "transport",
     "options": ["watermelons", "kiwis", "eggs", "beans"]},
    {"audio": "w_bread", "target": "bread", "set": "actions",
     "options": ["bread", "mangos", "apple", "banana"]},
    {"audio": "w_basket", "target": "basket", "set": "places",
     "options": ["basket", "fridge", "market", "shop"]},
    {"audio": "w_whale", "target": "whale", "set": "phonics",
     "options": ["whale", "water", "window", "watch"]},
    {"audio": "w_eggs", "target": "eggs", "set": "transport",
     "options": ["eggs", "greens", "kiwis", "lemons"]},
]

# ---- Games ----
SCRAMBLE = ["grapes", "lemons", "bread", "market", "basket", "banana"]
MEMORY_TRANSPORT = ["tomatoes", "grapes", "eggs", "lemons", "kiwis", "watermelons"]
LISTEN_GAME = [
    {"audio": "w_grapes", "target": "grapes", "set": "transport",
     "options": ["grapes", "beans", "greens", "potatoes"]},
    {"audio": "w_mangos", "target": "mangos", "set": "actions",
     "options": ["mangos", "fish", "pear", "bread"]},
    {"audio": "w_fridge", "target": "fridge", "set": "places",
     "options": ["fridge", "basket", "list", "money"]},
    {"audio": "w_market", "target": "market", "set": "places",
     "options": ["market", "shop", "basket", "fridge"]},
    {"audio": "w_water", "target": "water", "set": "phonics",
     "options": ["water", "white", "wheel", "wheat"]},
    {"audio": "w_banana", "target": "banana", "set": "actions",
     "options": ["banana", "apple", "mangos", "fish"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "fd_watermelons",
     "options": ["watermelons", "lemons", "potatoes"],
     "answer": "watermelons", "answer_word": "watermelons"},
    {"q": "Listen and choose the word.", "audio": "w_tomatoes",
     "options": ["tomatoes", "potatoes", "mangos"],
     "answer": "tomatoes", "answer_word": "tomatoes"},
    {"q": "Would you like ___ apple?",
     "options": ["an", "some", "any"], "answer": "an", "answer_word": "an"},
    {"q": "Would you like ___ bread?",
     "options": ["some", "a", "an"], "answer": "some", "answer_word": "some"},
    {"q": "Would you like a banana? Yes, ___.",
     "options": ["please", "thank you", "sorry"], "answer": "please", "answer_word": "please"},
    {"q": "___ there any eggs in the fridge?",
     "options": ["Are", "Is", "Am"], "answer": "Are", "answer_word": "Are"},
    {"q": "Is there any bread in the ___?", "pic": "mk_basket",
     "options": ["basket", "fridge", "market"], "answer": "basket", "answer_word": "basket"},
    {"q": "Are there any pears? No, there ___.",
     "options": ["aren't any", "isn't any", "is any"], "answer": "aren't any", "answer_word": "aren't"},
    {"q": "Which word has wh?",
     "options": ["whale", "water", "window"], "answer": "whale", "answer_word": "whale"},
    {"q": "Listen and choose the word.", "audio": "w_grapes",
     "options": ["grapes", "beans", "greens"], "answer": "grapes", "answer_word": "grapes"},
    {"q": "We buy food at the ___.",
     "options": ["market", "fridge", "basket"], "answer": "market", "answer_word": "market"},
    {"q": "Cheating doesn't ___.",
     "options": ["pay", "play", "say"], "answer": "pay", "answer_word": "pay"},
]

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def tiles_of(sent):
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
    clips["title"] = "Super Minds 2, Unit 4. The market!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. Bad apples."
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
    clips["q_where"] = "How can we buy food?"
    for s in TRANSPORT + ACTIONS + PLACES + PHONICS:
        clips["w_" + s["id"]] = s["word"]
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
    c = build_clips()
    print("clips:", len(c))
