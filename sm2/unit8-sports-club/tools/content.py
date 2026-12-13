# -*- coding: utf-8 -*-
"""Single source of truth for SM2 Unit 8 'Sports club' app content.
Unit content verified in tools/source_notes.md (Super Minds 2, 2nd edition,
Unit 8 "Sports club", SB pp.94-105; Big Question "What do we need to play
sports?"). All sentences, exercises and the story retelling are ORIGINAL
writing. Textbook exercise items are NOT reused; no textbook dialogue/lyrics
invented. Phonics example words are self-chosen (book examples unverified).
Variable names keep the Unit 7 engine's slots: TRANSPORT=sports,
ACTIONS=feelings, PLACES=equipment."""

# ---- Sport vocabulary (core 10) ----
TRANSPORT = [
    {"id": "football", "word": "football", "cn": "足球", "icon": "sp_football",
     "ex": "I like playing football."},
    {"id": "basketball", "word": "basketball", "cn": "篮球", "icon": "sp_basketball",
     "ex": "Playing basketball is exciting."},
    {"id": "tennis", "word": "tennis", "cn": "网球", "icon": "sp_tennis",
     "ex": "Playing tennis is difficult."},
    {"id": "tabletennis", "word": "table tennis", "cn": "乒乓球", "icon": "sp_tabletennis",
     "ex": "We play table tennis at school."},
    {"id": "badminton", "word": "badminton", "cn": "羽毛球", "icon": "sp_badminton",
     "ex": "Badminton is fun."},
    {"id": "swimming", "word": "swimming", "cn": "游泳", "icon": "sp_swimming",
     "ex": "Swimming is fun."},
    {"id": "baseball", "word": "baseball", "cn": "棒球", "icon": "sp_baseball",
     "ex": "Playing baseball is great."},
    {"id": "volleyball", "word": "volleyball", "cn": "排球", "icon": "sp_volleyball",
     "ex": "We play volleyball on the beach."},
    {"id": "hockey", "word": "hockey", "cn": "曲棍球", "icon": "sp_hockey",
     "ex": "Playing hockey is exciting."},
    {"id": "athletics", "word": "athletics", "cn": "田径", "icon": "sp_athletics",
     "ex": "Doing athletics is great."},
]

# ---- Feeling adjectives for -ing sentences ----
ACTIONS = [
    {"id": "fun", "word": "fun", "cn": "有趣的", "icon": "act_fun",
     "ex": "Swimming is fun."},
    {"id": "great", "word": "great", "cn": "棒极了", "icon": "act_great",
     "ex": "Dancing is great."},
    {"id": "exciting", "word": "exciting", "cn": "令人兴奋的", "icon": "act_exciting",
     "ex": "Playing football is exciting."},
    {"id": "easy", "word": "easy", "cn": "容易的", "icon": "act_easy",
     "ex": "Singing is easy."},
    {"id": "difficult", "word": "difficult", "cn": "困难的", "icon": "act_difficult",
     "ex": "Playing tennis is difficult."},
    {"id": "boring", "word": "boring", "cn": "无聊的", "icon": "act_boring",
     "ex": "Table tennis is boring."},
]

# ---- Sports equipment (Think and learn) ----
PLACES = [
    {"id": "ball", "word": "ball", "cn": "球", "icon": "eq_ball",
     "ex": "We need a ball to play football."},
    {"id": "racket", "word": "racket", "cn": "球拍", "icon": "eq_racket",
     "ex": "We need a racket to play tennis."},
    {"id": "bat", "word": "bat", "cn": "球棒", "icon": "eq_bat",
     "ex": "We need a bat to play baseball."},
    {"id": "net", "word": "net", "cn": "球网", "icon": "eq_net",
     "ex": "The net is in the middle."},
    {"id": "goggles", "word": "goggles", "cn": "泳镜", "icon": "eq_goggles",
     "ex": "I wear goggles when I swim."},
    {"id": "board", "word": "board", "cn": "滑板/冲浪板", "icon": "eq_board",
     "ex": "The board is on the water."},
]

# ---- Phonics o / oa / o_e (long o). Book example words unverified;
# self-chosen common-life words (source_notes.md).
PHONICS = [
    {"id": "go", "word": "go", "cn": "去", "icon": "ph_go", "pat": "o",
     "ex": "Let's go to the park."},
    {"id": "no", "word": "no", "cn": "不；没有", "icon": "ph_no", "pat": "o",
     "ex": "No, thank you."},
    {"id": "so", "word": "so", "cn": "所以；也一样", "icon": "ph_so", "pat": "o",
     "ex": "So do I."},
    {"id": "boat", "word": "boat", "cn": "小船", "icon": "ph_boat", "pat": "oa",
     "ex": "The boat is on the sea."},
    {"id": "coat", "word": "coat", "cn": "外套", "icon": "ph_coat", "pat": "oa",
     "ex": "I wear a coat in winter."},
    {"id": "goat", "word": "goat", "cn": "山羊", "icon": "ph_goat", "pat": "oa",
     "ex": "The goat is on the hill."},
    {"id": "nose", "word": "nose", "cn": "鼻子", "icon": "ph_nose", "pat": "o_e",
     "ex": "Touch your nose."},
    {"id": "home", "word": "home", "cn": "家", "icon": "ph_home", "pat": "o_e",
     "ex": "I go home at five."},
    {"id": "rose", "word": "rose", "cn": "玫瑰", "icon": "ph_rose", "pat": "o_e",
     "ex": "The rose is red."},
]

# ---- Sentence builders: like + -ing (pool 6, play 5) ----
LIKE_BUILDER = [
    {"pic": "sp_football", "sent": "I like playing football.", "distractor": "play"},
    {"pic": "sp_swimming", "sent": "I like swimming in the sea.", "distractor": "swim"},
    {"pic": "sp_tennis", "sent": "She likes playing tennis.", "distractor": "like"},
    {"pic": "sp_basketball", "sent": "What sport do you like doing?", "distractor": "does"},
    {"pic": "sp_badminton", "sent": "We like playing badminton.", "distractor": "plays"},
    {"pic": "sp_tabletennis", "sent": "He likes playing table tennis.", "distractor": "like"},
]

# ---- Sentence builders: -ing as subject (pool 6, play 4) ----
DOING_BUILDER = [
    {"pic": "sp_swimming", "sent": "Swimming is fun.", "distractor": "Swim"},
    {"pic": "sp_tennis", "sent": "Playing tennis is difficult.", "distractor": "Play"},
    {"pic": "act_great", "sent": "Dancing is great.", "distractor": "Dance"},
    {"pic": "sp_football", "sent": "Playing football is exciting.", "distractor": "are"},
    {"pic": "act_easy", "sent": "Singing is easy.", "distractor": "Sing"},
    {"pic": "sp_baseball", "sent": "Playing baseball is boring.", "distractor": "are"},
]

# ---- Phonics spelling trainer (pool 7, play 5) ----
SPELLING = [
    {"word": "boat", "pat": "oa", "options": ["boat", "bote", "bot"]},
    {"word": "nose", "pat": "o_e", "options": ["noas", "nose", "nos"]},
    {"word": "goat", "pat": "oa", "options": ["gote", "goat", "got"]},
    {"word": "home", "pat": "o_e", "options": ["hoam", "home", "hom"]},
    {"word": "coat", "pat": "oa", "options": ["cote", "coat", "cot"]},
    {"word": "rose", "pat": "o_e", "options": ["roas", "rose", "ros"]},
    {"word": "go", "pat": "o", "options": ["goe", "go", "gow"]},
]

# ---- Story: ORIGINAL retelling of "The football club" (Super Friends).
# Verified elements only: Flash cannot join the boys' football team (team
# full); she finds table tennis boring and likes playing football; Flash
# and Misty start a new team; boys think playing with girls will be easy;
# Flash scores the first goal; Misty scores the second; value = including
# people. Dialogue below is our own retelling, NOT textbook text.
STORY = [
    {"scene": "club", "title": "The football club",
     "lines": ["Flash loves playing football.",
               "\"Can I join the football team?\" she asks.",
               "But the boys' team is full."],
     "q": "What does Flash love playing?",
     "options": ["Football.", "Table tennis.", "Tennis."],
     "answer": "Football.", "answer_word": "football"},
    {"scene": "sad", "title": "Table tennis?",
     "lines": ["Flash is sad.",
               "\"You can play table tennis,\" says Misty.",
               "\"Table tennis is boring. I like playing football.\""],
     "q": "How is Flash?",
     "options": ["Sad.", "Happy.", "Tired."],
     "answer": "Sad.", "answer_word": "sad"},
    {"scene": "newteam", "title": "A new team",
     "lines": ["\"Let's start a new team!\" says Misty.",
               "Flash smiles. \"Great idea!\"",
               "Now they have a team too."],
     "q": "Who starts a new team with Flash?",
     "options": ["Misty.", "Thunder.", "Whisper."],
     "answer": "Misty.", "answer_word": "Misty"},
    {"scene": "match", "title": "The match",
     "lines": ["Today is the match.",
               "The boys laugh. \"This is going to be easy!\"",
               "But Flash runs very fast."],
     "q": "What do the boys think?",
     "options": ["It is going to be easy.", "It is difficult.", "It is boring."],
     "answer": "It is going to be easy.", "answer_word": "easy"},
    {"scene": "goal", "title": "Goal!",
     "lines": ["Flash kicks the ball. Goal!",
               "Then Misty kicks the ball. Goal!",
               "\"Great goals!\" says Whisper."],
     "q": "Who scores the first goal?",
     "options": ["Flash.", "Misty.", "Thunder."],
     "answer": "Flash.", "answer_word": "Flash"},
    {"scene": "together", "title": "Playing together",
     "lines": ["The boys are surprised.",
               "\"You play very well!\" they say.",
               "Now everyone plays together."],
     "q": "What do they do now?",
     "options": ["Play together.", "Go home.", "Play table tennis."],
     "answer": "Play together.", "answer_word": "together"},
]

# ---- Vocab check (listen -> tap picture), 6 rounds, same-set distractors ----
VOCAB_CHECK = [
    {"audio": "w_football", "target": "football", "set": "transport",
     "options": ["football", "basketball", "tennis", "baseball"]},
    {"audio": "w_swimming", "target": "swimming", "set": "transport",
     "options": ["swimming", "athletics", "hockey", "volleyball"]},
    {"audio": "w_exciting", "target": "exciting", "set": "actions",
     "options": ["exciting", "boring", "easy", "difficult"]},
    {"audio": "w_racket", "target": "racket", "set": "places",
     "options": ["racket", "bat", "net", "ball"]},
    {"audio": "w_boat", "target": "boat", "set": "phonics",
     "options": ["boat", "coat", "goat", "nose"]},
    {"audio": "w_basketball", "target": "basketball", "set": "transport",
     "options": ["basketball", "football", "volleyball", "tennis"]},
]

# ---- Games ----
SCRAMBLE = ["tennis", "hockey", "boat", "nose", "football", "swimming"]
MEMORY_TRANSPORT = ["football", "basketball", "tennis", "swimming", "baseball", "volleyball"]
LISTEN_GAME = [
    {"audio": "w_tennis", "target": "tennis", "set": "transport",
     "options": ["tennis", "badminton", "tabletennis", "hockey"]},
    {"audio": "w_volleyball", "target": "volleyball", "set": "transport",
     "options": ["volleyball", "basketball", "football", "baseball"]},
    {"audio": "w_boring", "target": "boring", "set": "actions",
     "options": ["boring", "fun", "great", "exciting"]},
    {"audio": "w_goggles", "target": "goggles", "set": "places",
     "options": ["goggles", "racket", "bat", "net"]},
    {"audio": "w_home", "target": "home", "set": "phonics",
     "options": ["home", "nose", "rose", "goat"]},
    {"audio": "w_hockey", "target": "hockey", "set": "transport",
     "options": ["hockey", "athletics", "badminton", "swimming"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "What is this?", "pic": "sp_football",
     "options": ["football", "basketball", "tennis"], "answer": "football", "answer_word": "football"},
    {"q": "Listen and choose the word.", "audio": "w_swimming",
     "options": ["swimming", "athletics", "hockey"], "answer": "swimming", "answer_word": "swimming"},
    {"q": "I like ___ football.",
     "options": ["playing", "play", "plays"], "answer": "playing", "answer_word": "playing"},
    {"q": "What sport do you like ___?",
     "options": ["doing", "do", "does"], "answer": "doing", "answer_word": "doing"},
    {"q": "Swimming ___ fun.",
     "options": ["is", "are", "am"], "answer": "is", "answer_word": "is"},
    {"q": "Playing tennis is ___.",
     "options": ["difficult", "boring", "easy"], "answer": "difficult", "answer_word": "difficult"},
    {"q": "We need a ___ to play tennis.", "pic": "eq_racket",
     "options": ["racket", "bat", "goggles"], "answer": "racket", "answer_word": "racket"},
    {"q": "We need a ___ to play baseball.",
     "options": ["bat", "racket", "net"], "answer": "bat", "answer_word": "bat"},
    {"q": "Which word has oa?",
     "options": ["boat", "nose", "go"], "answer": "boat", "answer_word": "boat"},
    {"q": "Listen and choose the word.", "audio": "w_basketball",
     "options": ["basketball", "football", "volleyball"], "answer": "basketball", "answer_word": "basketball"},
    {"q": "Who scores the first goal?",
     "options": ["Flash", "Misty", "Thunder"], "answer": "Flash", "answer_word": "Flash"},
    {"q": "Flash and Misty start a new ___.",
     "options": ["team", "club", "match"], "answer": "team", "answer_word": "team"},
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
    clips["title"] = "Super Minds 2, Unit 8. Sports club!"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. The football club."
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
    clips["q_where"] = "What do we need to play sports?"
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
