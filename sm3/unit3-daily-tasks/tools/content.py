# -*- coding: utf-8 -*-
"""Single source of truth for SM3 Unit 3 'Daily tasks' app content.
Unit content verified in tools/source_notes.md (Super Minds 3, 2nd edition,
Unit 3 "Daily tasks", SB pp.34-45; Big Question "What's it like to work
at night?"). All sentences, exercises and the story retelling are ORIGINAL
writing. Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Phonics example words are self-chosen common words (book examples
unverified). Expansion words (my-day routines) are labelled as expansion in
source_notes.md."""

# ---- Daily tasks vocabulary (core 8) ----
TASKS = [
    {"id": "tidyup", "word": "tidy up", "cn": "收拾；整理", "icon": "tk_tidyup",
     "ex": "I tidy up my room."},
    {"id": "shopping", "word": "do the shopping", "cn": "买东西；购物", "icon": "tk_shopping",
     "ex": "We do the shopping on Saturday."},
    {"id": "dogwalk", "word": "take the dog for a walk", "cn": "遛狗", "icon": "tk_dogwalk",
     "ex": "I take the dog for a walk."},
    {"id": "sweep", "word": "sweep", "cn": "扫地", "icon": "tk_sweep",
     "ex": "I sweep the floor."},
    {"id": "cook", "word": "cook", "cn": "做饭", "icon": "tk_cook",
     "ex": "Dad can cook dinner."},
    {"id": "drydishes", "word": "dry the dishes", "cn": "擦干碗碟", "icon": "tk_drydishes",
     "ex": "I dry the dishes."},
    {"id": "washup", "word": "wash up", "cn": "洗碗碟", "icon": "tk_washup",
     "ex": "We wash up after dinner."},
    {"id": "feeddog", "word": "feed the dog", "cn": "喂狗", "icon": "tk_feeddog",
     "ex": "I feed the dog."},
]

# ---- Telling the time (grammar support phrases) ----
TIME = [
    {"id": "time800", "word": "eight o'clock", "cn": "八点整", "icon": "ck_800",
     "ex": "It's eight o'clock."},
    {"id": "time815", "word": "quarter past eight", "cn": "八点一刻", "icon": "ck_815",
     "ex": "It's quarter past eight."},
    {"id": "time830", "word": "half past eight", "cn": "八点半", "icon": "ck_830",
     "ex": "It's half past eight."},
    {"id": "time845", "word": "quarter to nine", "cn": "差一刻九点", "icon": "ck_845",
     "ex": "It's quarter to nine."},
    {"id": "time915", "word": "quarter past nine", "cn": "九点一刻", "icon": "ck_915",
     "ex": "It's quarter past nine."},
    {"id": "time1030", "word": "half past ten", "cn": "十点半", "icon": "ck_1030",
     "ex": "It's half past ten."},
]

# ---- My day (expansion, common-life only) ----
ACTIONS = [
    {"id": "getup", "word": "get up", "cn": "起床", "icon": "act_getup",
     "ex": "I get up at seven."},
    {"id": "breakfast", "word": "have breakfast", "cn": "吃早餐", "icon": "act_breakfast",
     "ex": "I have breakfast at home."},
    {"id": "school", "word": "go to school", "cn": "去学校", "icon": "act_school",
     "ex": "I go to school by bus."},
    {"id": "homework", "word": "do my homework", "cn": "做作业", "icon": "act_homework",
     "ex": "I do my homework after school."},
    {"id": "shower", "word": "have a shower", "cn": "洗澡", "icon": "act_shower",
     "ex": "I have a shower at night."},
    {"id": "bed", "word": "go to bed", "cn": "上床睡觉", "icon": "act_bed",
     "ex": "I go to bed at nine."},
]

# ---- Phonics f /f/ and v /v/. Book example words are unverified
# (source_notes.md); these are self-chosen common-life words.
PHONICS = [
    {"id": "fan", "word": "fan", "cn": "风扇", "icon": "ph_fan", "pat": "f /f/",
     "ex": "The fan is on the table."},
    {"id": "fish", "word": "fish", "cn": "鱼", "icon": "ph_fish", "pat": "f /f/",
     "ex": "The fish is in the water."},
    {"id": "leaf", "word": "leaf", "cn": "叶子", "icon": "ph_leaf", "pat": "f /f/",
     "ex": "The leaf is green."},
    {"id": "roof", "word": "roof", "cn": "屋顶", "icon": "ph_roof", "pat": "f /f/",
     "ex": "The cat is on the roof."},
    {"id": "van", "word": "van", "cn": "面包车", "icon": "ph_van", "pat": "v /v/",
     "ex": "The van is blue."},
    {"id": "vet", "word": "vet", "cn": "兽医", "icon": "ph_vet", "pat": "v /v/",
     "ex": "The vet helps the dog."},
    {"id": "seven", "word": "seven", "cn": "七", "icon": "ph_seven", "pat": "v /v/",
     "ex": "I get up at seven."},
    {"id": "river", "word": "river", "cn": "河", "icon": "ph_river", "pat": "v /v/",
     "ex": "The river is long."},
]

# ---- Sentence builders: telling the time (pool 6, play 5) ----
TIME_BUILDER = [
    {"pic": "ck_800", "sent": "It's eight o'clock.", "distractor": "half"},
    {"pic": "ck_830", "sent": "It's half past eight.", "distractor": "quarter"},
    {"pic": "ck_815", "sent": "It's quarter past eight.", "distractor": "to"},
    {"pic": "ck_845", "sent": "It's quarter to nine.", "distractor": "past"},
    {"pic": "ck_915", "sent": "It's quarter past nine.", "distractor": "half"},
    {"pic": "ck_1030", "sent": "It's half past ten.", "distractor": "quarter"},
]

# ---- Sentence builders: adverbs always/usually/sometimes/never (pool 5, play 4) ----
ADVERB_BUILDER = [
    {"pic": "tk_tidyup", "sent": "I always tidy up.", "distractor": "never"},
    {"pic": "tk_cook", "sent": "She usually cooks dinner.", "distractor": "sometimes"},
    {"pic": "tk_sweep", "sent": "He sometimes sweeps the floor.", "distractor": "always"},
    {"pic": "tk_shopping", "sent": "Dad usually does the shopping.", "distractor": "never"},
    {"pic": "tk_feeddog", "sent": "Lucy always feeds the dog.", "distractor": "sometimes"},
]

# ---- Phonics spelling trainer (pool 8, play 5) ----
SPELLING = [
    {"word": "fan", "pat": "f /f/", "options": ["fan", "van", "fen"],
     "rule": "fan — f /f/, like fish and leaf."},
    {"word": "fish", "pat": "f /f/", "options": ["vish", "fish", "fesh"],
     "rule": "fish — f /f/, like fan and roof."},
    {"word": "leaf", "pat": "f /f/", "options": ["leav", "leaf", "leef"],
     "rule": "leaf — f /f/ at the end, like roof."},
    {"word": "roof", "pat": "f /f/", "options": ["roov", "roof", "ruff"],
     "rule": "roof — f /f/ at the end, like leaf."},
    {"word": "van", "pat": "v /v/", "options": ["fan", "van", "vun"],
     "rule": "van — v /v/, like vet and river."},
    {"word": "vet", "pat": "v /v/", "options": ["fet", "vet", "vit"],
     "rule": "vet — v /v/, like van and seven."},
    {"word": "seven", "pat": "v /v/", "options": ["sefen", "seven", "sevun"],
     "rule": "seven — v /v/ in the middle, like river."},
    {"word": "river", "pat": "v /v/", "options": ["rifer", "river", "rivver"],
     "rule": "river — v /v/ in the middle, like seven."},
]

# ---- Story: ORIGINAL retelling of "Tidying up".
# Verified elements only (source_notes.md): Ben and Lucy in the village
# looking for a letter; Lucy tidies up the rubbish, looks in the rubbish
# bin first; Ben looks under the table first; quarter past nine, Ben tired,
# look in the morning; Horax hiding behind the bush listening; Zelda
# doesn't like the village; Horax and Zelda look after dark, go home at
# half past ten, don't find the letter; Ben turns the table over; Lucy
# finds the letter on the table; second letter F; value = Being kind to
# others. Dialogue below is our own retelling, NOT textbook text.
STORY = [
    {"scene": "village", "title": "In the village",
     "lines": ["Ben and Lucy are in the village.",
               "There is a letter in the village.",
               "\"Let's look for it!\" says Lucy."],
     "q": "Where are Ben and Lucy?",
     "options": ["In the village.", "At school.", "In a hut."],
     "answer": "In the village.", "answer_word": "village"},
    {"scene": "rubbish", "title": "Tidying up",
     "lines": ["Lucy tidies up the rubbish.",
               "She looks in the rubbish bin first.",
               "Ben looks under the table."],
     "q": "Who tidies up the rubbish?",
     "options": ["Lucy.", "Ben.", "Zelda."],
     "answer": "Lucy.", "answer_word": "Lucy"},
    {"scene": "tired", "title": "Quarter past nine",
     "lines": ["It's quarter past nine.",
               "Ben is tired.",
               "\"Let's look in the morning,\" he says."],
     "q": "What time is it?",
     "options": ["It's quarter past nine.", "It's half past ten.", "It's eight o'clock."],
     "answer": "It's quarter past nine.", "answer_word": "quarter past nine"},
    {"scene": "bush", "title": "Behind the bush",
     "lines": ["Horax is hiding behind the bush.",
               "He listens to Ben and Lucy.",
               "Zelda doesn't like the village."],
     "q": "Where is Horax hiding?",
     "options": ["Behind the bush.", "Under the table.", "In the rubbish bin."],
     "answer": "Behind the bush.", "answer_word": "bush"},
    {"scene": "night", "title": "After dark",
     "lines": ["Horax and Zelda look after dark.",
               "They don't find the letter.",
               "At half past ten, they go home."],
     "q": "What time do Horax and Zelda go home?",
     "options": ["At half past ten.", "At quarter past nine.", "At eight o'clock."],
     "answer": "At half past ten.", "answer_word": "half past ten"},
    {"scene": "letter", "title": "The letter F",
     "lines": ["Ben turns the table over.",
               "Lucy finds the letter on the table.",
               "It's the letter F!"],
     "q": "What letter does Lucy find?",
     "options": ["The letter F.", "The letter I.", "The letter M."],
     "answer": "The letter F.", "answer_word": "letter F"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_sweep", "target": "sweep", "set": "tasks",
     "options": ["sweep", "cook", "washup", "tidyup"]},
    {"audio": "w_dogwalk", "target": "dogwalk", "set": "tasks",
     "options": ["dogwalk", "feeddog", "shopping", "drydishes"]},
    {"audio": "w_time830", "target": "time830", "set": "time",
     "options": ["time830", "time800", "time815", "time845"]},
    {"audio": "w_feeddog", "target": "feeddog", "set": "tasks",
     "options": ["feeddog", "dogwalk", "tidyup", "cook"]},
    {"audio": "w_fan", "target": "fan", "set": "phonics",
     "options": ["fan", "van", "leaf", "river"]},
    {"audio": "w_time845", "target": "time845", "set": "time",
     "options": ["time845", "time915", "time1030", "time800"]},
]

# ---- Games ----
SCRAMBLE = ["sweep", "cook", "river", "seven", "leaf", "roof"]
MEMORY_TASKS = ["tidyup", "sweep", "cook", "washup", "feeddog", "dogwalk"]
LISTEN_GAME = [
    {"audio": "w_cook", "target": "cook", "set": "tasks",
     "options": ["cook", "sweep", "tidyup", "washup"]},
    {"audio": "w_washup", "target": "washup", "set": "tasks",
     "options": ["washup", "drydishes", "cook", "shopping"]},
    {"audio": "w_time815", "target": "time815", "set": "time",
     "options": ["time815", "time845", "time830", "time915"]},
    {"audio": "w_van", "target": "van", "set": "phonics",
     "options": ["van", "fan", "vet", "fish"]},
    {"audio": "w_drydishes", "target": "drydishes", "set": "tasks",
     "options": ["drydishes", "washup", "feeddog", "tidyup"]},
    {"audio": "w_shopping", "target": "shopping", "set": "tasks",
     "options": ["shopping", "dogwalk", "cook", "sweep"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "tk_sweep",
     "options": ["sweep", "cook", "wash up"], "answer": "sweep", "answer_word": "sweep"},
    {"q": "Listen and choose the words.", "audio": "w_feeddog",
     "options": ["feed the dog", "take the dog for a walk", "tidy up"],
     "answer": "feed the dog", "answer_word": "feed the dog"},
    {"q": "What time is it?", "pic": "ck_830",
     "options": ["It's half past eight.", "It's quarter past eight.", "It's eight o'clock."],
     "answer": "It's half past eight.", "answer_word": "half past eight"},
    {"q": "It's quarter ___ nine.",
     "options": ["to", "past", "half"], "answer": "to", "answer_word": "to"},
    {"q": "I tidy up every day. I ___ tidy up.",
     "options": ["always", "never", "sometimes"], "answer": "always", "answer_word": "always"},
    {"q": "She never ___ up late.",
     "options": ["washes", "wash", "washing"], "answer": "washes", "answer_word": "washes"},
    {"q": "Dad usually ___ the shopping.",
     "options": ["does", "do", "doing"], "answer": "does", "answer_word": "does"},
    {"q": "Which word has v /v/?",
     "options": ["van", "fan", "leaf"], "answer": "van", "answer_word": "van"},
    {"q": "Listen and choose the word.", "audio": "w_river",
     "options": ["river", "leaf", "roof"], "answer": "river", "answer_word": "river"},
    {"q": "Who tidies up the rubbish?",
     "options": ["Lucy.", "Ben.", "Zelda."], "answer": "Lucy.", "answer_word": "Lucy"},
    {"q": "What time is it?", "pic": "ck_845",
     "options": ["It's quarter to nine.", "It's quarter past nine.", "It's half past eight."],
     "answer": "It's quarter to nine.", "answer_word": "quarter to nine"},
    {"q": "What letter does Lucy find?",
     "options": ["The letter F.", "The letter I.", "The letter M."],
     "answer": "The letter F.", "answer_word": "letter F"},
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
    clips["title"] = "Super Minds 3, Unit 3. Daily tasks. What's it like to work at night?"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. Tidying up."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_big"] = "What's it like to work at night?"
    for s in TASKS + TIME + ACTIONS + PHONICS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    # builders: sentences + tile words + distractor words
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
    # spelling words reuse w_<word> phonics clips (same spoken word);
    # spelling rules are shown as text only (not spoken), like Unit 2.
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
