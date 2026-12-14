# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 9 'Holiday plans' app content.
Unit content verified in tools/source_notes.md (Super Minds 2, 2nd edition,
Unit 9 "Holiday plans", SB pp.106-117; Big Question "What makes a good
holiday?"). All sentences, exercises and the story retelling are ORIGINAL
writing. Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Phonics example words are self-chosen (book examples unverified).
Variable names keep the Unit 9 engine's slots: TRANSPORT=holiday activities,
ACTIONS=environment actions, PLACES=environment words."""

# ---- Holiday activities (core 9, verified) ----
TRANSPORT = [
    {"id": "visitcousins", "word": "visit my cousins", "cn": "去看我的表亲们", "icon": "ho_cousins",
     "ex": "I would like to visit my cousins."},
    {"id": "gohiking", "word": "go hiking", "cn": "去远足", "icon": "ho_hiking",
     "ex": "Can we go hiking on Saturday?"},
    {"id": "keepscrapbook", "word": "keep a scrapbook", "cn": "做一本剪贴纪念册", "icon": "ho_scrapbook",
     "ex": "I keep a scrapbook of my holiday."},
    {"id": "helpgarden", "word": "help in the garden", "cn": "在花园里帮忙", "icon": "ho_garden",
     "ex": "Flash would like to help in the garden."},
    {"id": "buildtreehouse", "word": "build a tree house", "cn": "建一座树屋", "icon": "ho_treehouse",
     "ex": "Can we build a tree house?"},
    {"id": "readcomic", "word": "read a comic", "cn": "读一本漫画", "icon": "ho_comic",
     "ex": "Can I read a comic, please?"},
    {"id": "learnswim", "word": "learn to swim", "cn": "学游泳", "icon": "ho_swim",
     "ex": "Whisper would like to learn to swim."},
    {"id": "gocamping", "word": "go camping", "cn": "去露营", "icon": "ho_camping",
     "ex": "Can we go camping this weekend?"},
    {"id": "ridinglessons", "word": "take riding lessons", "cn": "上骑马课", "icon": "ho_riding",
     "ex": "I would like to take riding lessons."},
]

# ---- Environment actions (Think and learn: Helping the environment) ----
ACTIONS = [
    {"id": "recycle", "word": "recycle", "cn": "回收利用", "icon": "env_recycle",
     "ex": "We recycle paper, plastic and glass."},
    {"id": "walkpath", "word": "walk on the path", "cn": "走小路", "icon": "env_path",
     "ex": "Walk on the path in the forest."},
    {"id": "takerubbish", "word": "take your rubbish home", "cn": "把垃圾带回家", "icon": "env_takehome",
     "ex": "Please take your rubbish home."},
    {"id": "putinbin", "word": "put rubbish in the bin", "cn": "把垃圾放进垃圾桶", "icon": "env_bin",
     "ex": "Put rubbish in the bin in the park."},
    {"id": "learnanimals", "word": "learn about animals", "cn": "了解动物", "icon": "env_animals",
     "ex": "We learn about animals in the forest."},
    {"id": "helpearth", "word": "help the environment", "cn": "帮助环境", "icon": "env_earth",
     "ex": "We can help the environment every day."},
]

# ---- Environment words (Think and learn) ----
PLACES = [
    {"id": "rubbish", "word": "rubbish", "cn": "垃圾", "icon": "pl_rubbish",
     "ex": "Do not leave rubbish on the ground."},
    {"id": "bin", "word": "bin", "cn": "垃圾桶", "icon": "pl_bin",
     "ex": "The bin is in the park."},
    {"id": "path", "word": "path", "cn": "小路", "icon": "pl_path",
     "ex": "The path is in the forest."},
    {"id": "forest", "word": "forest", "cn": "森林", "icon": "pl_forest",
     "ex": "Many animals live in the forest."},
    {"id": "park", "word": "park", "cn": "公园", "icon": "pl_park",
     "ex": "We play in the park."},
    {"id": "animals", "word": "animals", "cn": "动物", "icon": "pl_animals",
     "ex": "Do not play with the animals."},
]

# ---- Phonics z / s. Book example words unverified;
# self-chosen common-life words (source_notes.md).
PHONICS = [
    {"id": "zoo", "word": "zoo", "cn": "动物园", "icon": "ph_zoo", "pat": "z",
     "ex": "We see a zebra at the zoo."},
    {"id": "zebra", "word": "zebra", "cn": "斑马", "icon": "ph_zebra", "pat": "z",
     "ex": "The zebra is black and white."},
    {"id": "zip", "word": "zip", "cn": "拉链", "icon": "ph_zip", "pat": "z",
     "ex": "Zip up your coat."},
    {"id": "buzz", "word": "buzz", "cn": "嗡嗡声", "icon": "ph_buzz", "pat": "z",
     "ex": "The bee goes buzz, buzz."},
    {"id": "sun", "word": "sun", "cn": "太阳", "icon": "ph_sun", "pat": "s",
     "ex": "The sun is hot today."},
    {"id": "sock", "word": "sock", "cn": "袜子", "icon": "ph_sock", "pat": "s",
     "ex": "My sock is blue."},
    {"id": "snake", "word": "snake", "cn": "蛇", "icon": "ph_snake", "pat": "s",
     "ex": "The snake is long and green."},
    {"id": "bus", "word": "bus", "cn": "公共汽车", "icon": "ph_bus", "pat": "s",
     "ex": "The bus is yellow."},
    {"id": "six", "word": "six", "cn": "六", "icon": "ph_six", "pat": "s",
     "ex": "I have six pencils."},
]

# ---- Sentence builders: Can I / Can we requests (pool 6, play 5) ----
LIKE_BUILDER = [
    {"pic": "ho_treehouse", "sent": "Can I build a tree house?", "distractor": "Do"},
    {"pic": "ho_camping", "sent": "Can we go camping?", "distractor": "Are"},
    {"pic": "ho_cousins", "sent": "Can I visit my cousins?", "distractor": "Does"},
    {"pic": "ho_hiking", "sent": "Can we go hiking?", "distractor": "Is"},
    {"pic": "ho_comic", "sent": "Can I read a comic?", "distractor": "Am"},
    {"pic": "ho_swim", "sent": "Can we learn to swim?", "distractor": "Did"},
]

# ---- Sentence builders: answers + would like (pool 6, play 4) ----
DOING_BUILDER = [
    {"pic": "ho_treehouse", "sent": "Yes, of course you can.", "distractor": "do"},
    {"pic": "ho_camping", "sent": "Yes, of course we can.", "distractor": "are"},
    {"pic": "ho_cousins", "sent": "Misty would like to visit her cousins.", "distractor": "his"},
    {"pic": "ho_swim", "sent": "Whisper would like to learn to swim.", "distractor": "likes"},
    {"pic": "ho_garden", "sent": "Flash would like to help in the garden.", "distractor": "helps"},
    {"pic": "ho_treehouse", "sent": "Thunder would like to build a tree house.", "distractor": "builds"},
]

# ---- Phonics spelling trainer (pool 7, play 5) ----
SPELLING = [
    {"word": "zebra", "pat": "z", "options": ["zebra", "sebra", "zibra"]},
    {"word": "zip", "pat": "z", "options": ["sip", "zip", "zib"]},
    {"word": "buzz", "pat": "z", "options": ["bus", "buzz", "buze"]},
    {"word": "sock", "pat": "s", "options": ["zock", "sock", "sok"]},
    {"word": "snake", "pat": "s", "options": ["znake", "snake", "snaik"]},
    {"word": "sun", "pat": "s", "options": ["zun", "sun", "sunn"]},
    {"word": "zoo", "pat": "z", "options": ["soo", "zoo", "zoe"]},
]

# ---- Story: ORIGINAL retelling of "Dream holidays" (Super Friends).
# Verified elements only: Flash would like to help her grandma in the
# garden; Misty would like to visit her cousins; Thunder would like to
# build a tree house; Whisper would like to learn to swim; value =
# teamwork. Dialogue below is our own retelling, NOT textbook text.
STORY = [
    {"scene": "dream", "title": "Dream holidays",
     "lines": ["It is the holiday!",
               "\"What would you like to do?\" asks Misty.",
               "Everyone has a dream holiday."],
     "q": "What does everyone have?",
     "options": ["A dream holiday.", "A tree house.", "A comic."],
     "answer": "A dream holiday.", "answer_word": "dream holiday"},
    {"scene": "garden", "title": "Flash's dream",
     "lines": ["\"I would like to help my grandma,\" says Flash.",
               "\"Help in the garden?\" asks Thunder.",
               "\"Yes! I love flowers.\""],
     "q": "Who would Flash like to help?",
     "options": ["Her grandma.", "Her cousins.", "Whisper."],
     "answer": "Her grandma.", "answer_word": "grandma"},
    {"scene": "cousins", "title": "Misty's dream",
     "lines": ["\"I would like to visit my cousins,\" says Misty.",
               "\"Can I come too?\" asks Flash.",
               "\"Yes, of course you can!\""],
     "q": "Who would Misty like to visit?",
     "options": ["Her cousins.", "Her grandma.", "Thunder."],
     "answer": "Her cousins.", "answer_word": "cousins"},
    {"scene": "treehouse", "title": "Thunder's dream",
     "lines": ["\"I would like to build a tree house,\" says Thunder.",
               "\"Can we help you?\" asks Misty.",
               "\"Yes, please! Together it is easy.\""],
     "q": "What would Thunder like to build?",
     "options": ["A tree house.", "A scrapbook.", "A tent."],
     "answer": "A tree house.", "answer_word": "tree house"},
    {"scene": "swim", "title": "Whisper's dream",
     "lines": ["\"I would like to learn to swim,\" says Whisper.",
               "\"Come with me!\" says Flash.",
               "Whisper smiles. \"Thank you!\""],
     "q": "What would Whisper like to learn?",
     "options": ["To swim.", "To ride a horse.", "To read a comic."],
     "answer": "To swim.", "answer_word": "swim"},
    {"scene": "together", "title": "Happy holidays!",
     "lines": ["The friends help each other.",
               "They work together and have fun.",
               "\"Happy holidays!\" they say."],
     "q": "How do the friends work?",
     "options": ["Together.", "Alone.", "At school."],
     "answer": "Together.", "answer_word": "together"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_gocamping", "target": "gocamping", "set": "transport",
     "options": ["gocamping", "gohiking", "learnswim", "readcomic"]},
    {"audio": "w_buildtreehouse", "target": "buildtreehouse", "set": "transport",
     "options": ["buildtreehouse", "keepscrapbook", "helpgarden", "visitcousins"]},
    {"audio": "w_recycle", "target": "recycle", "set": "actions",
     "options": ["recycle", "walkpath", "putinbin", "helpearth"]},
    {"audio": "w_forest", "target": "forest", "set": "places",
     "options": ["forest", "park", "path", "bin"]},
    {"audio": "w_zebra", "target": "zebra", "set": "phonics",
     "options": ["zebra", "zoo", "snake", "sun"]},
    {"audio": "w_ridinglessons", "target": "ridinglessons", "set": "transport",
     "options": ["ridinglessons", "gocamping", "learnswim", "gohiking"]},
]

# ---- Games ----
SCRAMBLE = ["zebra", "snake", "forest", "rubbish", "animals", "sock"]
MEMORY_TRANSPORT = ["visitcousins", "gohiking", "buildtreehouse", "readcomic", "gocamping", "learnswim"]
LISTEN_GAME = [
    {"audio": "w_gohiking", "target": "gohiking", "set": "transport",
     "options": ["gohiking", "gocamping", "visitcousins", "helpgarden"]},
    {"audio": "w_keepscrapbook", "target": "keepscrapbook", "set": "transport",
     "options": ["keepscrapbook", "readcomic", "buildtreehouse", "ridinglessons"]},
    {"audio": "w_walkpath", "target": "walkpath", "set": "actions",
     "options": ["walkpath", "recycle", "learnanimals", "takerubbish"]},
    {"audio": "w_bin", "target": "bin", "set": "places",
     "options": ["bin", "rubbish", "path", "park"]},
    {"audio": "w_snake", "target": "snake", "set": "phonics",
     "options": ["snake", "sock", "sun", "zebra"]},
    {"audio": "w_helpgarden", "target": "helpgarden", "set": "transport",
     "options": ["helpgarden", "visitcousins", "learnswim", "gocamping"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "ho_treehouse",
     "options": ["build a tree house", "go camping", "read a comic"],
     "answer": "build a tree house", "answer_word": "tree house"},
    {"q": "Listen and choose the words.", "audio": "w_gocamping",
     "options": ["go camping", "go hiking", "learn to swim"],
     "answer": "go camping", "answer_word": "camping"},
    {"q": "Can I ___ a tree house?",
     "options": ["build", "builds", "building"], "answer": "build", "answer_word": "build"},
    {"q": "Can we go ___?",
     "options": ["camping", "a comic", "in the garden"], "answer": "camping", "answer_word": "camping"},
    {"q": "Can I read a comic? Yes, of course you ___.",
     "options": ["can", "do", "are"], "answer": "can", "answer_word": "can"},
    {"q": "Misty would like to visit her ___.",
     "options": ["cousins", "grandma", "scrapbook"], "answer": "cousins", "answer_word": "cousins"},
    {"q": "Put rubbish in the ___.", "pic": "pl_bin",
     "options": ["bin", "path", "forest"], "answer": "bin", "answer_word": "bin"},
    {"q": "Walk on the ___ in the forest.",
     "options": ["path", "rubbish", "animals"], "answer": "path", "answer_word": "path"},
    {"q": "Which word has z?",
     "options": ["zebra", "sun", "sock"], "answer": "zebra", "answer_word": "zebra"},
    {"q": "Listen and choose the word.", "audio": "w_snake",
     "options": ["snake", "zebra", "zoo"], "answer": "snake", "answer_word": "snake"},
    {"q": "Who would like to learn to swim?",
     "options": ["Whisper", "Flash", "Thunder"], "answer": "Whisper", "answer_word": "Whisper"},
    {"q": "Flash would like to help her grandma in the ___.",
     "options": ["garden", "forest", "park"], "answer": "garden", "answer_word": "garden"},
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
    clips["title"] = "Super Minds 2, Unit 9. Holiday plans!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. Dream holidays."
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
    clips["q_where"] = "What makes a good holiday?"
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
