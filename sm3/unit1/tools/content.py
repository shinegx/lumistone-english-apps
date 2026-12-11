# -*- coding: utf-8 -*-
"""Single source of truth for SM3 Unit 1 'Our school' app content.
All sentences/examples are original. Textbook exercise items are NOT reused
(anagram game mechanic requested by Lucian; words/sentences are ours)."""

SUBJECTS = [
    {"id": "english", "word": "English", "cn": "英语", "icon": "english",
     "ex": "We learn new words in English."},
    {"id": "maths", "word": "Maths", "cn": "数学", "icon": "maths",
     "ex": "I like doing number puzzles in Maths."},
    {"id": "geography", "word": "Geography", "cn": "地理", "icon": "geography",
     "ex": "We learn about mountains and rivers in Geography."},
    {"id": "science", "word": "Science", "cn": "科学", "icon": "science",
     "ex": "We do experiments in Science."},
    {"id": "it", "word": "I.T.", "cn": "信息技术", "icon": "it",
     "ex": "We use computers in I.T."},
    {"id": "music", "word": "Music", "cn": "音乐", "icon": "music",
     "ex": "We sing songs in Music."},
    {"id": "art", "word": "Art", "cn": "美术", "icon": "art",
     "ex": "I love drawing pictures in Art."},
    {"id": "pe", "word": "P.E.", "cn": "体育", "icon": "pe",
     "ex": "We play football in P.E."},
    {"id": "history", "word": "History", "cn": "历史", "icon": "history",
     "ex": "We learn about old castles in History."},
]

SCHOOL_LIFE = [
    {"id": "uniform", "word": "school uniform", "cn": "校服", "icon": "uniform",
     "ex": "You have to wear a school uniform."},
    {"id": "homeworkbook", "word": "homework book", "cn": "作业本", "icon": "homeworkbook",
     "ex": "Put your homework book on the teacher's desk."},
    {"id": "teachersdesk", "word": "teacher's desk", "cn": "讲台", "icon": "teachersdesk",
     "ex": "The teacher's desk is at the front of the classroom."},
    {"id": "favourite", "word": "favourite subject", "cn": "最喜欢的科目", "icon": "favourite",
     "ex": "Science is my favourite subject."},
    {"id": "timetable", "word": "timetable", "cn": "课程表", "icon": "timetable",
     "ex": "Look at the timetable. Maths is at nine o'clock."},
    {"id": "library", "word": "library", "cn": "图书馆", "icon": "library",
     "ex": "We read books in the library."},
    {"id": "breaktime", "word": "break time", "cn": "课间休息", "icon": "breaktime",
     "ex": "We play with friends at break time."},
    {"id": "classroom", "word": "classroom", "cn": "教室", "icon": "classroom",
     "ex": "Our classroom has a big board."},
]

ACTIVITIES = [
    {"id": "listeningmusic", "phrase": "listening to music", "cn": "听音乐", "icon": "music",
     "ex": "I like listening to music."},
    {"id": "drawingpictures", "phrase": "drawing pictures", "cn": "画画", "icon": "art",
     "ex": "She loves drawing pictures."},
    {"id": "numberpuzzles", "phrase": "doing number puzzles", "cn": "做数字谜题", "icon": "maths",
     "ex": "He likes doing number puzzles."},
    {"id": "writingstories", "phrase": "writing stories", "cn": "写故事", "icon": "english",
     "ex": "I love writing stories."},
    {"id": "playingfootball", "phrase": "playing football", "cn": "踢足球", "icon": "pe",
     "ex": "They love playing football."},
    {"id": "readingbooks", "phrase": "reading books", "cn": "读书", "icon": "library",
     "ex": "We like reading books."},
    {"id": "singingsongs", "phrase": "singing songs", "cn": "唱歌", "icon": "music",
     "ex": "She likes singing songs."},
    {"id": "experiments", "phrase": "doing experiments", "cn": "做实验", "icon": "science",
     "ex": "I love doing experiments."},
    {"id": "animals", "phrase": "learning about animals", "cn": "了解动物", "icon": "animals",
     "ex": "He likes learning about animals."},
    {"id": "climbingtrees", "phrase": "climbing trees", "cn": "爬树", "icon": "tree",
     "ex": "They don't like climbing trees."},
    {"id": "computergames", "phrase": "playing computer games", "cn": "玩电脑游戏", "icon": "it",
     "ex": "I like playing computer games."},
    {"id": "projects", "phrase": "doing projects", "cn": "做项目", "icon": "projects",
     "ex": "We love doing projects."},
]

# ---- Sentence builder items (tiles in correct order; audio per tile word) ----
LIKE_BUILDER = [
    {"pic": "art", "sent": "I like drawing pictures."},
    {"pic": "music", "sent": "She loves singing songs."},
    {"pic": "maths", "sent": "He doesn't like doing number puzzles."},
    {"pic": "pe", "sent": "They love playing football."},
    {"pic": "library", "sent": "We like reading books."},
    {"pic": "animals", "sent": "Lucy loves learning about animals."},
]

HAVETO_BUILDER = [
    {"pic": "uniform", "sent": "You have to wear a school uniform."},
    {"pic": "hands", "sent": "We have to wash our hands before lunch."},
    {"pic": "homeworkbook", "sent": "I have to do my homework after dinner."},
    {"pic": "library", "sent": "We have to be quiet in the library."},
]

# ---- -ing spelling trainer ----
SPELLING = [
    {"verb": "swim", "ing": "swimming", "options": ["swiming", "swimming", "swimeing"],
     "rule": "swim → swimming: double the last letter, then add -ing."},
    {"verb": "make", "ing": "making", "options": ["makeing", "making", "makking"],
     "rule": "make → making: drop the e, then add -ing."},
    {"verb": "run", "ing": "running", "options": ["runing", "running", "runnning"],
     "rule": "run → running: double the last letter, then add -ing."},
    {"verb": "write", "ing": "writing", "options": ["writeing", "writing", "writting"],
     "rule": "write → writing: drop the e, then add -ing."},
    {"verb": "play", "ing": "playing", "options": ["plaing", "playing", "playying"],
     "rule": "play → playing: just add -ing."},
    {"verb": "sing", "ing": "singing", "options": ["singging", "singing", "singeing"],
     "rule": "sing → singing: just add -ing."},
    {"verb": "dance", "ing": "dancing", "options": ["danceing", "dancing", "dancging"],
     "rule": "dance → dancing: drop the e, then add -ing."},
    {"verb": "stop", "ing": "stopping", "options": ["stoping", "stopping", "stoppping"],
     "rule": "stop → stopping: double the last letter, then add -ing."},
    {"verb": "read", "ing": "reading", "options": ["readding", "reading", "readng"],
     "rule": "read → reading: just add -ing."},
    {"verb": "draw", "ing": "drawing", "options": ["drawwing", "drawing", "drawng"],
     "rule": "draw → drawing: just add -ing."},
]

# ---- before / after ----
BEFORE_AFTER = [
    {"sent": "Brush your teeth before you go to bed.", "blank": "Brush your teeth ___ you go to bed.", "answer": "before"},
    {"sent": "Put your homework book on the teacher's desk before the lesson.", "blank": "Put your homework book on the teacher's desk ___ the lesson.", "answer": "before"},
    {"sent": "We play football after school.", "blank": "We play football ___ school.", "answer": "after"},
    {"sent": "I do my homework after dinner.", "blank": "I do my homework ___ dinner.", "answer": "after"},
]

# ---- Story: original retelling of "Getting help" ----
STORY = [
    {"scene": "book", "title": "The old book",
     "lines": ["Ben and Lucy have an old book.",
               "It is a treasure book.",
               "But they cannot read it. The words are in a secret code."],
     "q": "Why can't Ben and Lucy read the book?",
     "options": ["It is in a secret code.", "It is too big.", "It is in the library."],
     "answer": "It is in a secret code.", "answer_word": "secret code"},
    {"scene": "library", "title": "In the library",
     "lines": ["Ben and Lucy go to the library.",
               "Mr Williams is the librarian.",
               "\"Please help us,\" says Lucy."],
     "q": "Who do Ben and Lucy ask for help?",
     "options": ["Mr Williams, the librarian.", "Their maths teacher.", "Horax."],
     "answer": "Mr Williams, the librarian.", "answer_word": "Mr Williams"},
    {"scene": "desk", "title": "A kind offer",
     "lines": ["Mr Williams looks at the book.",
               "\"This is interesting! Can I keep it tonight?\" he asks.",
               "\"No, sorry. We have to keep it safe,\" says Ben."],
     "q": "What does Mr Williams want to do?",
     "options": ["Keep the book tonight.", "Sell the book.", "Read it to the class."],
     "answer": "Keep the book tonight.", "answer_word": "Keep the book tonight"},
    {"scene": "dark", "title": "Lights out!",
     "lines": ["Suddenly, the lights go out.",
               "The hall is dark.",
               "Horax and Zelda are in the school! They want the book."],
     "q": "Who is in the school in the dark?",
     "options": ["Horax and Zelda.", "Ben's friends.", "The head teacher."],
     "answer": "Horax and Zelda.", "answer_word": "Horax and Zelda"},
    {"scene": "paper", "title": "A small paper",
     "lines": ["Ben and Lucy run.",
               "A small paper falls from the book.",
               "Lucy picks it up. \"Look! It is the key to the code!\""],
     "q": "What falls from the book?",
     "options": ["A small paper.", "A key made of metal.", "A photo."],
     "answer": "A small paper.", "answer_word": "small paper"},
    {"scene": "clues", "title": "Now they can read!",
     "lines": ["Now Ben and Lucy can read the clues.",
               "Horax and Zelda cannot read the code.",
               "\"We have to follow them!\" says Zelda."],
     "q": "What can Ben and Lucy do now?",
     "options": ["Read the clues.", "Fly home.", "Open a shop."],
     "answer": "Read the clues.", "answer_word": "Read the clues"},
]

# ---- Vocab check (listen -> tap card) ----
VOCAB_CHECK = [
    {"audio": "w_science", "target": "science", "options": ["science", "art", "music", "history"]},
    {"audio": "w_geography", "target": "geography", "options": ["geography", "english", "maths", "pe"]},
    {"audio": "w_history", "target": "history", "options": ["history", "science", "it", "art"]},
    {"audio": "w_pe", "target": "pe", "options": ["pe", "music", "english", "maths"]},
    {"audio": "w_library", "target": "library", "options": ["library", "classroom", "timetable", "uniform"]},
    {"audio": "w_timetable", "target": "timetable", "options": ["timetable", "breaktime", "homeworkbook", "favourite"]},
]

# ---- Games ----
SCRAMBLE = ["english", "maths", "science", "history", "music", "geography"]
MEMORY_SUBJECTS = ["english", "maths", "science", "music", "art", "history"]
LISTEN_GAME = [
    {"audio": "L_K", "kind": "letter", "target": "K", "options": ["K", "H", "R", "B"]},
    {"audio": "w_art", "kind": "subject", "target": "art", "options": ["art", "music", "maths", "pe"]},
    {"audio": "L_B", "kind": "letter", "target": "B", "options": ["B", "D", "P", "E"]},
    {"audio": "w_music", "kind": "subject", "target": "music", "options": ["music", "english", "history", "science"]},
    {"audio": "L_G", "kind": "letter", "target": "G", "options": ["G", "J", "C", "Q"]},
    {"audio": "w_maths", "kind": "subject", "target": "maths", "options": ["maths", "geography", "it", "art"]},
    {"audio": "L_S", "kind": "letter", "target": "S", "options": ["S", "F", "X", "Z"]},
    {"audio": "w_english", "kind": "subject", "target": "english", "options": ["english", "history", "pe", "music"]},
]

# ---- Challenge quiz (12) ----
QUIZ = [
    {"q": "In which subject do you learn about numbers?", "options": ["Maths", "Art", "Music"],
     "answer": "Maths", "answer_word": "Maths"},
    {"q": "Listen and choose the subject.", "audio": "w_geography", "options": ["Geography", "Science", "History"],
     "answer": "Geography", "answer_word": "Geography"},
    {"q": "She ___ singing songs.", "options": ["loves", "love", "loving"],
     "answer": "loves", "answer_word": "loves"},
    {"q": "I don't like ___.", "options": ["drawing pictures", "draw pictures", "draws pictures"],
     "answer": "drawing pictures", "answer_word": "drawing pictures"},
    {"q": "swim + -ing = ___", "options": ["swimming", "swiming", "swimeing"],
     "answer": "swimming", "answer_word": "swimming"},
    {"q": "We have to ___ a school uniform.", "options": ["wear", "wears", "wearing"],
     "answer": "wear", "answer_word": "wear"},
    {"q": "Put your book on the desk ___ the lesson.", "options": ["before", "after"],
     "answer": "before", "answer_word": "before"},
    {"q": "Why can't Ben and Lucy read the book?", "options": ["It is in a secret code.", "It is too big.", "It is in the library."],
     "answer": "It is in a secret code.", "answer_word": "secret code"},
    {"q": "Who is Mr Williams?", "options": ["The librarian.", "A maths teacher.", "A treasure hunter."],
     "answer": "The librarian.", "answer_word": "librarian"},
    {"q": "What falls from the book?", "options": ["A small paper.", "A metal key.", "A photo."],
     "answer": "A small paper.", "answer_word": "small paper"},
    {"q": "Listen and choose the letter.", "audio": "L_K", "options": ["K", "H", "R"],
     "answer": "K", "answer_word": "K"},
    {"q": "My favourite subject is ___. I love doing experiments.", "options": ["Science", "History", "Art"],
     "answer": "Science", "answer_word": "Science"},
]

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def tiles_of(sent):
    """Split a sentence into builder tiles (words + final punctuation tile)."""
    import re
    toks = re.findall(r"[A-Za-z']+|[.,!?]", sent)
    # merge trailing punctuation into its own tile, keep commas attached to prev word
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
    clips["title"] = "Super Minds 3, Unit 1. Our school."
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build, spell and choose!"
    clips["mode_story"] = "Story Time. Getting help."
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
    clips["q_favourite"] = "What is your favourite subject?"
    for s in SUBJECTS:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for s in SCHOOL_LIFE:
        clips["w_" + s["id"]] = s["word"]
        clips["x_" + s["id"]] = s["ex"]
    for a in ACTIVITIES:
        clips["a_" + a["id"]] = a["phrase"]
        clips["x_" + a["id"]] = a["ex"]
    for L in LETTERS:
        clips["L_" + L] = f"The letter {L}."
    # builder sentences + tile words
    for i, b in enumerate(LIKE_BUILDER):
        clips[f"lb_{i}"] = b["sent"]
    for i, b in enumerate(HAVETO_BUILDER):
        clips[f"hb_{i}"] = b["sent"]
    tile_words = set()
    for b in LIKE_BUILDER + HAVETO_BUILDER:
        for t in tiles_of(b["sent"]):
            if t not in ".,!?":
                tile_words.add(t.strip(","))
    for w in sorted(tile_words):
        clips[word_audio_id(w)] = w
    for i, s in enumerate(SPELLING):
        clips[f"sp_v{i}"] = s["verb"]
        clips[f"sp_i{i}"] = s["ing"]
    for i, b in enumerate(BEFORE_AFTER):
        clips[f"ba_{i}"] = b["sent"]
    clips["t_before"] = "before"
    clips["t_after"] = "after"
    clips["t_likes"] = "likes"
    clips["t_dont"] = "don't"
    clips["t_has"] = "has"
    # story
    for pi, p in enumerate(STORY):
        for li, line in enumerate(p["lines"]):
            clips[f"st_{pi}_{li}"] = line
        clips[f"stq_{pi}"] = p["q"]
        for oi, o in enumerate(p["options"]):
            clips[f"sto_{pi}_{oi}"] = o
    # quiz questions + options (spoken form: blanks/symbols read aloud)
    for i, q in enumerate(QUIZ):
        spoken = q["q"].replace("___", "blank").replace("+", "plus").replace("=", "equals").replace("-ing", "ing")
        clips[f"zq_{i}"] = spoken
        for j, o in enumerate(q["options"]):
            clips[f"zo_{i}_{j}"] = f"The letter {o}." if len(o) == 1 and o.isalpha() else o
    # P.E. spoken as two clear letter names
    clips["w_pe"] = "P. E."
    clips["x_pe"] = "We play football in P E."
    return clips

if __name__ == "__main__":
    c = build_clips()
    print("clips:", len(c))
