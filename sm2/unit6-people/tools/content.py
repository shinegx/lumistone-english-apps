# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 6 'People' app content.
Unit content verified in tools/source_notes.md (Super Minds 2, 2nd edition,
Unit 6 "People", SB pp.70-81; Big Question "How are faces different?").
All sentences, exercises and the story retelling are ORIGINAL writing.
Textbook exercise items are NOT reused; no textbook dialogue/lyrics invented."""

# ---- Face vocabulary (core 9) ----
FACE = [
    {"id": "eyes", "word": "eyes", "cn": "眼睛", "icon": "face_eyes",
     "ex": "I have two eyes."},
    {"id": "hair", "word": "hair", "cn": "头发", "icon": "face_hair",
     "ex": "Her hair is long."},
    {"id": "ears", "word": "ears", "cn": "耳朵", "icon": "face_ears",
     "ex": "We hear with our ears."},
    {"id": "glasses", "word": "glasses", "cn": "眼镜", "icon": "face_glasses",
     "ex": "Dad wears glasses."},
    {"id": "nose", "word": "nose", "cn": "鼻子", "icon": "face_nose",
     "ex": "Touch your nose."},
    {"id": "mouth", "word": "mouth", "cn": "嘴巴", "icon": "face_mouth",
     "ex": "Open your mouth."},
    {"id": "cheeks", "word": "cheeks", "cn": "脸颊", "icon": "face_cheeks",
     "ex": "Her cheeks are pink."},
    {"id": "chin", "word": "chin", "cn": "下巴", "icon": "face_chin",
     "ex": "This is my chin."},
    {"id": "face", "word": "face", "cn": "脸", "icon": "face_face",
     "ex": "Wash your face."},
]

# ---- Feelings adjectives (6) ----
FEELINGS = [
    {"id": "happy", "word": "happy", "cn": "开心", "icon": "feel_happy",
     "ex": "I am happy today."},
    {"id": "sad", "word": "sad", "cn": "难过", "icon": "feel_sad",
     "ex": "She is sad."},
    {"id": "angry", "word": "angry", "cn": "生气", "icon": "feel_angry",
     "ex": "He is angry."},
    {"id": "scared", "word": "scared", "cn": "害怕", "icon": "feel_scared",
     "ex": "Mia is scared."},
    {"id": "tired", "word": "tired", "cn": "累", "icon": "feel_tired",
     "ex": "Dad is tired."},
    {"id": "excited", "word": "excited", "cn": "兴奋", "icon": "feel_excited",
     "ex": "We are excited."},
]

# ---- Months (12), taught with birthdays ----
MONTHS = [
    {"id": "january", "word": "January", "cn": "一月", "num": 1,
     "ex": "New Year is in January."},
    {"id": "february", "word": "February", "cn": "二月", "num": 2,
     "ex": "Her birthday is in February."},
    {"id": "march", "word": "March", "cn": "三月", "num": 3,
     "ex": "My birthday is in March."},
    {"id": "april", "word": "April", "cn": "四月", "num": 4,
     "ex": "It rains in April."},
    {"id": "may", "word": "May", "cn": "五月", "num": 5,
     "ex": "Our birthdays are in May."},
    {"id": "june", "word": "June", "cn": "六月", "num": 6,
     "ex": "Their birthdays are in June."},
    {"id": "july", "word": "July", "cn": "七月", "num": 7,
     "ex": "We swim in July."},
    {"id": "august", "word": "August", "cn": "八月", "num": 8,
     "ex": "It is hot in August."},
    {"id": "september", "word": "September", "cn": "九月", "num": 9,
     "ex": "School starts in September."},
    {"id": "october", "word": "October", "cn": "十月", "num": 10,
     "ex": "His birthday is in October."},
    {"id": "november", "word": "November", "cn": "十一月", "num": 11,
     "ex": "It is cold in November."},
    {"id": "december", "word": "December", "cn": "十二月", "num": 12,
     "ex": "Their birthdays are in December."},
]

# ---- Phonics a_e / ai / ay (long a). Word list single-sourced in
# source_notes.md; common-life words chosen, "play" added as a common ay word.
PHONICS = [
    {"id": "cake", "word": "cake", "cn": "蛋糕", "icon": "ph_cake", "pat": "a_e",
     "ex": "I like cake."},
    {"id": "face", "word": "face", "cn": "脸", "icon": "face_face", "pat": "a_e",
     "ex": "Wash your face."},
    {"id": "plane", "word": "plane", "cn": "飞机", "icon": "ph_plane", "pat": "a_e",
     "ex": "The plane is big."},
    {"id": "train", "word": "train", "cn": "火车", "icon": "ph_train", "pat": "ai",
     "ex": "The train is fast."},
    {"id": "snail", "word": "snail", "cn": "蜗牛", "icon": "ph_snail", "pat": "ai",
     "ex": "The snail is slow."},
    {"id": "mail", "word": "mail", "cn": "邮件", "icon": "ph_mail", "pat": "ai",
     "ex": "Mum reads her mail."},
    {"id": "day", "word": "day", "cn": "天", "icon": "ph_day", "pat": "ay",
     "ex": "Today is a sunny day."},
    {"id": "play", "word": "play", "cn": "玩", "icon": "ph_play", "pat": "ay",
     "ex": "We play football."},
    {"id": "may", "word": "May", "cn": "五月", "icon": "month_5", "pat": "ay",
     "ex": "Our birthdays are in May."},
]

# ---- Sentence builders: am/is/are + adjective (pool 6, play 5) ----
FEEL_BUILDER = [
    {"pic": "feel_happy", "sent": "I am happy.", "distractor": "is"},
    {"pic": "feel_tired", "sent": "She is tired.", "distractor": "are"},
    {"pic": "feel_angry", "sent": "Are you angry?", "distractor": "Is"},
    {"pic": "feel_sad", "sent": "No, I'm not sad.", "distractor": "isn't"},
    {"pic": "feel_excited", "sent": "They are excited.", "distractor": "is"},
    {"pic": "feel_scared", "sent": "Is he scared?", "distractor": "Are"},
]

# ---- Sentence builders: our/their + birthdays + month (pool 5, play 4) ----
# clue names the people so our (= Mia and I) vs their (= Mia and Tom) is decidable.
BDAY_BUILDER = [
    {"clue": "Mia and I", "sent": "Our birthdays are in May.", "distractor": "Their"},
    {"clue": "Mia and Tom", "sent": "Their birthdays are in June.", "distractor": "Our"},
    {"clue": "Tom and I", "sent": "Our birthdays are in September.", "distractor": "Their"},
    {"clue": "Mia and Ben", "sent": "Their birthdays are in December.", "distractor": "Our"},
    {"clue": "Ben and I", "sent": "Our birthdays are in March.", "distractor": "Their"},
]

# ---- Phonics spelling trainer (pool 7, play 5) ----
SPELLING = [
    {"word": "cake", "pat": "a_e", "options": ["cake", "caik", "cayk"]},
    {"word": "train", "pat": "ai", "options": ["trane", "train", "trayn"]},
    {"word": "day", "pat": "ay", "options": ["dai", "day", "dae"]},
    {"word": "snail", "pat": "ai", "options": ["snale", "snail", "snayl"]},
    {"word": "plane", "pat": "a_e", "options": ["plane", "plaine", "playne"]},
    {"word": "play", "pat": "ay", "options": ["plai", "play", "plae"]},
    {"word": "mail", "pat": "ai", "options": ["mael", "mail", "mayl"]},
]

# ---- Story: ORIGINAL retelling of "Thunder's birthday" (Super Friends).
# Verified elements only: birthday party, tug of war, three-legged race,
# pin the tail on the donkey, blindfold, winner, value = being a good loser.
# Dialogue and game outcomes below are our own simple-English retelling,
# NOT textbook text (exact SB dialogue/winners unverified, source_notes.md).
STORY = [
    {"scene": "party", "title": "Thunder's birthday",
     "lines": ["Today is Thunder's birthday.",
               "He is excited.",
               "Flash, Misty and Whisper come to his party."],
     "q": "How does Thunder feel?",
     "options": ["Excited.", "Tired.", "Angry."],
     "answer": "Excited.", "answer_word": "excited"},
    {"scene": "tug", "title": "Tug of war",
     "lines": ["First, they play tug of war.",
               "Thunder is strong. He pulls and pulls.",
               "His team wins!"],
     "q": "Who wins the tug of war?",
     "options": ["Thunder's team.", "Misty's team.", "Nobody."],
     "answer": "Thunder's team.", "answer_word": "Thunder"},
    {"scene": "race", "title": "Three-legged race",
     "lines": ["Next, the three-legged race.",
               "Thunder and Flash run fast. Oh no! They fall down.",
               "Misty and Whisper win."],
     "q": "Who wins the three-legged race?",
     "options": ["Misty and Whisper.", "Thunder and Flash.", "Thunder and Misty."],
     "answer": "Misty and Whisper.", "answer_word": "Misty and Whisper"},
    {"scene": "donkey", "title": "Pin the tail",
     "lines": ["Then, pin the tail on the donkey.",
               "Thunder wears a blindfold.",
               "He pins the tail on the donkey's nose! Everyone laughs."],
     "q": "Where does Thunder pin the tail?",
     "options": ["On the donkey's nose.", "On the donkey's tail.", "On the wall."],
     "answer": "On the donkey's nose.", "answer_word": "nose"},
    {"scene": "angry", "title": "Thunder is angry",
     "lines": ["Thunder does not win.",
               "He feels angry.",
               "\"It is my birthday!\" he says."],
     "q": "How does Thunder feel now?",
     "options": ["Angry.", "Happy.", "Excited."],
     "answer": "Angry.", "answer_word": "angry"},
    {"scene": "smile", "title": "A good loser",
     "lines": ["Misty says, \"Good game, Thunder!\"",
               "Thunder smiles. \"Well done!\" he says.",
               "He is a good loser. Happy birthday, Thunder!"],
     "q": "What does Thunder say?",
     "options": ["Well done!", "Go away!", "I am tired."],
     "answer": "Well done!", "answer_word": "Well done"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_nose", "target": "nose", "set": "face",
     "options": ["nose", "ears", "chin", "mouth"]},
    {"audio": "w_happy", "target": "happy", "set": "feelings",
     "options": ["happy", "sad", "angry", "tired"]},
    {"audio": "w_march", "target": "march", "set": "months",
     "options": ["march", "may", "june", "april"]},
    {"audio": "w_cake", "target": "cake", "set": "phonics",
     "options": ["cake", "train", "snail", "plane"]},
    {"audio": "w_ears", "target": "ears", "set": "face",
     "options": ["ears", "eyes", "hair", "glasses"]},
    {"audio": "w_excited", "target": "excited", "set": "feelings",
     "options": ["excited", "scared", "tired", "sad"]},
]

# ---- Games ----
SCRAMBLE = ["nose", "hair", "happy", "mouth", "train", "cake"]
MEMORY_FEELINGS = ["happy", "sad", "angry", "scared", "tired", "excited"]
LISTEN_GAME = [
    {"audio": "w_glasses", "target": "glasses", "set": "face",
     "options": ["glasses", "hair", "face", "cheeks"]},
    {"audio": "w_scared", "target": "scared", "set": "feelings",
     "options": ["scared", "happy", "angry", "excited"]},
    {"audio": "w_june", "target": "june", "set": "months",
     "options": ["june", "july", "may", "march"]},
    {"audio": "w_snail", "target": "snail", "set": "phonics",
     "options": ["snail", "mail", "day", "play"]},
    {"audio": "w_cheeks", "target": "cheeks", "set": "face",
     "options": ["cheeks", "chin", "nose", "mouth"]},
    {"audio": "w_october", "target": "october", "set": "months",
     "options": ["october", "august", "december", "september"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "Touch your ___.", "pic": "face_nose",
     "options": ["nose", "ears", "chin"], "answer": "nose", "answer_word": "nose"},
    {"q": "Listen and choose the word.", "audio": "w_glasses",
     "options": ["glasses", "hair", "face"], "answer": "glasses", "answer_word": "glasses"},
    {"q": "No, I ___ not angry.",
     "options": ["am", "is", "are"], "answer": "am", "answer_word": "am"},
    {"q": "She ___ tired.",
     "options": ["is", "are", "am"], "answer": "is", "answer_word": "is"},
    {"q": "They ___ excited.",
     "options": ["are", "is", "am"], "answer": "are", "answer_word": "are"},
    {"q": "How does she feel?", "pic": "feel_happy",
     "options": ["happy", "sad", "scared"], "answer": "happy", "answer_word": "happy"},
    {"q": "Our birthdays are in ___.", "pic": "month_5",
     "options": ["May", "June", "July"], "answer": "May", "answer_word": "May"},
    {"q": "Mia and Tom: ___ birthdays are in June.",
     "options": ["Their", "Our", "My"], "answer": "Their", "answer_word": "Their"},
    {"q": "Which word has ai?",
     "options": ["train", "cake", "day"], "answer": "train", "answer_word": "train"},
    {"q": "Listen and choose the month.", "audio": "w_october",
     "options": ["October", "August", "December"], "answer": "October", "answer_word": "October"},
    {"q": "What game do they play first?",
     "options": ["Tug of war.", "Three-legged race.", "Pin the tail on the donkey."],
     "answer": "Tug of war.", "answer_word": "tug of war"},
    {"q": "Thunder is a good ___.",
     "options": ["loser", "angry", "cake"], "answer": "loser", "answer_word": "loser"},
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
    clips["title"] = "Super Minds 2, Unit 6. People."
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. Thunder's birthday."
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
    clips["q_feel"] = "How do you feel?"
    for s in FACE + FEELINGS + MONTHS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for s in PHONICS:
        # face/may already have w_/x_ clips from FACE/MONTHS with same text
        clips.setdefault("w_" + s["id"], s["word"])
        clips.setdefault("x_" + s["id"], s["ex"])
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    # builders: sentences + tile words + distractor words
    for i, b in enumerate(FEEL_BUILDER):
        clips[f"fb_{i}"] = b["sent"]
    for i, b in enumerate(BDAY_BUILDER):
        clips[f"bb_{i}"] = b["sent"]
        clips[f"clue_{i}"] = b["clue"]
    tile_words = set()
    for b in FEEL_BUILDER + BDAY_BUILDER:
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
