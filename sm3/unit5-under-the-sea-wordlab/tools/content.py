# -*- coding: utf-8 -*-
"""SM3 Unit 5 'Under the sea' content.
Core vocabulary (8) and grammar (was/were) as commissioned.
All sentences/exercises/story are original writing; textbook items not reused.
Variable names mirror Unit 4: TASKS=core sea words, TIME=was/were grammar words,
ACTIONS=more sea words (expansion), PHONICS=self-chosen sh / ea examples."""

TASKS = [
    {"id": "anchor", "word": "anchor", "cn": "锚", "icon": "sea_anchor", "ex": "The anchor was under the boat."},
    {"id": "seahorse", "word": "seahorse", "cn": "海马", "icon": "sea_seahorse", "ex": "The seahorse was very small."},
    {"id": "dolphin", "word": "dolphin", "cn": "海豚", "icon": "sea_dolphin", "ex": "The dolphin was happy in the sea."},
    {"id": "shell", "word": "shell", "cn": "贝壳", "icon": "sea_shell", "ex": "The shell was on the beach."},
    {"id": "starfish", "word": "starfish", "cn": "海星", "icon": "sea_starfish", "ex": "The starfish was on the rock."},
    {"id": "turtle", "word": "turtle", "cn": "海龟", "icon": "sea_turtle", "ex": "The turtle was in the sea yesterday."},
    {"id": "seal", "word": "seal", "cn": "海豹", "icon": "sea_seal", "ex": "The seal was on the rock yesterday."},
    {"id": "octopus", "word": "octopus", "cn": "章鱼", "icon": "sea_octopus", "ex": "The octopus was under the rock."},
]

TIME = [
    {"id": "was", "word": "was", "cn": "是（过去，单数）", "icon": "gr_was", "ex": "I was at the beach yesterday."},
    {"id": "were", "word": "were", "cn": "是（过去，复数）", "icon": "gr_were", "ex": "We were at the beach last week."},
    {"id": "wasnt", "word": "wasn't", "cn": "不是（过去，单数）", "icon": "gr_wasnt", "ex": "The seal wasn't on the rock."},
    {"id": "werent", "word": "weren't", "cn": "不是（过去，复数）", "icon": "gr_werent", "ex": "They weren't on the boat last week."},
    {"id": "yesterday", "word": "yesterday", "cn": "昨天", "icon": "gr_yesterday", "ex": "The dolphins were here yesterday."},
    {"id": "lastweek", "word": "last week", "cn": "上周", "icon": "gr_lastweek", "ex": "We were on the boat last week."},
]

ACTIONS = [
    {"id": "fish", "word": "fish", "cn": "鱼", "icon": "sea_fish", "ex": "The fish was under the boat."},
    {"id": "crab", "word": "crab", "cn": "螃蟹", "icon": "sea_crab", "ex": "The crab was on the beach yesterday."},
    {"id": "whale", "word": "whale", "cn": "鲸鱼", "icon": "sea_whale", "ex": "The whale was very big."},
    {"id": "shark", "word": "shark", "cn": "鲨鱼", "icon": "sea_shark", "ex": "The shark was in the sea."},
    {"id": "beach", "word": "beach", "cn": "海滩", "icon": "sea_beach", "ex": "We were at the beach yesterday."},
    {"id": "boat", "word": "boat", "cn": "小船", "icon": "sea_boat", "ex": "The boat was on the sea last week."},
]

PHONICS = [
    {"id": "shellword", "word": "shell", "cn": "贝壳", "icon": "sea_shell", "pat": "sh /ʃ/", "ex": "The shell was on the beach."},
    {"id": "fishword", "word": "fish", "cn": "鱼", "icon": "sea_fish", "pat": "sh /ʃ/", "ex": "The fish was in the sea."},
    {"id": "sharkword", "word": "shark", "cn": "鲨鱼", "icon": "sea_shark", "pat": "sh /ʃ/", "ex": "The shark was big."},
    {"id": "ship", "word": "ship", "cn": "大船", "icon": "ph_ship", "pat": "sh /ʃ/", "ex": "The ship was on the sea."},
    {"id": "sea", "word": "sea", "cn": "大海", "icon": "ph_sea", "pat": "ea /iː/", "ex": "We were in the sea yesterday."},
    {"id": "beachword", "word": "beach", "cn": "海滩", "icon": "sea_beach", "pat": "ea /iː/", "ex": "I was at the beach last week."},
    {"id": "sealword", "word": "seal", "cn": "海豹", "icon": "sea_seal", "pat": "ea /iː/", "ex": "The seal was happy."},
    {"id": "eat", "word": "eat", "cn": "吃", "icon": "ph_eat", "pat": "ea /iː/", "ex": "We eat at the beach."},
]

TIME_BUILDER = [
    {"pic": "sea_turtle", "sent": "The turtle was in the sea yesterday.", "distractor": "were"},
    {"pic": "sea_dolphin", "sent": "The dolphins were near the boat yesterday.", "distractor": "was"},
    {"pic": "sea_beach", "sent": "I was at the beach last week.", "distractor": "were"},
    {"pic": "sea_seal", "sent": "The seal wasn't on the rock.", "distractor": "weren't"},
    {"pic": "sea_boat", "sent": "They weren't on the boat last week.", "distractor": "wasn't"},
    {"pic": "sea_shell", "sent": "We were at the beach last week.", "distractor": "was"},
]

ADVERB_BUILDER = [
    {"pic": "sea_beach", "sent": "Were you at the beach yesterday?", "distractor": "Was"},
    {"pic": "sea_dolphin", "sent": "Yes, I was.", "distractor": "were"},
    {"pic": "sea_boat", "sent": "No, I wasn't.", "distractor": "weren't"},
    {"pic": "sea_octopus", "sent": "Was the octopus under the rock?", "distractor": "Were"},
    {"pic": "sea_dolphin", "sent": "Were the dolphins in the sea yesterday?", "distractor": "Was"},
]

SPELLING = [
    {"word": "shell", "pat": "sh /ʃ/", "options": ["shell", "sell", "chell"], "rule": "shell — sh /ʃ/, like fish and shark."},
    {"word": "fish", "pat": "sh /ʃ/", "options": ["fiss", "fish", "fich"], "rule": "fish — sh /ʃ/, like shell and ship."},
    {"word": "shark", "pat": "sh /ʃ/", "options": ["sark", "shark", "chark"], "rule": "shark — sh /ʃ/, like shell."},
    {"word": "ship", "pat": "sh /ʃ/", "options": ["sip", "ship", "chip"], "rule": "ship — sh /ʃ/, like fish."},
    {"word": "sea", "pat": "ea /iː/", "options": ["see", "sea", "say"], "rule": "sea — ea /iː/, like beach and seal."},
    {"word": "beach", "pat": "ea /iː/", "options": ["beech", "beach", "betch"], "rule": "beach — ea /iː/, like sea."},
    {"word": "seal", "pat": "ea /iː/", "options": ["seel", "seal", "sell"], "rule": "seal — ea /iː/, like beach."},
    {"word": "eat", "pat": "ea /iː/", "options": ["eet", "eat", "ait"], "rule": "eat — ea /iː/, like sea and seal."},
]

STORY = [
    {"scene": "beach", "title": "At the beach",
     "lines": ["Ben and Lucy were at the beach yesterday.", "\"Were you here last week?\" asks Lucy.", "\"No, I wasn't,\" says Ben."],
     "q": "Where were Ben and Lucy yesterday?",
     "options": ["At the beach.", "At school.", "On a boat."],
     "answer": "At the beach.", "answer_word": "beach"},
    {"scene": "shell", "title": "A shell",
     "lines": ["Lucy sees a shell on the beach.", "\"Look! The shell was under the rock,\" she says.", "Ben picks up the shell."],
     "q": "Where was the shell?",
     "options": ["Under the rock.", "In the boat.", "On the anchor."],
     "answer": "Under the rock.", "answer_word": "under the rock"},
    {"scene": "turtle", "title": "The turtle",
     "lines": ["A turtle was in the sea.", "\"Was the turtle big?\" asks Ben.", "\"Yes, it was!\" says Lucy."],
     "q": "Was the turtle big?",
     "options": ["Yes, it was.", "No, it wasn't.", "Yes, they were."],
     "answer": "Yes, it was.", "answer_word": "it was"},
    {"scene": "dolphins", "title": "Dolphins",
     "lines": ["Two dolphins were near the boat.", "They were happy in the sea.", "\"The dolphins weren't near the beach,\" says Ben."],
     "q": "Where were the dolphins?",
     "options": ["Near the boat.", "On the rock.", "Under the shell."],
     "answer": "Near the boat.", "answer_word": "near the boat"},
    {"scene": "octopus", "title": "The octopus",
     "lines": ["\"Was that an octopus?\" asks Lucy.", "The octopus was under the rock.", "A starfish was on the rock too."],
     "q": "What was on the rock?",
     "options": ["A starfish.", "A seahorse.", "A seal."],
     "answer": "A starfish.", "answer_word": "starfish"},
    {"scene": "home", "title": "Last week",
     "lines": ["\"We weren't at the beach last week,\" says Ben.", "\"But we were here yesterday!\" says Lucy.", "\"It was a great day!\" they say."],
     "q": "When were Ben and Lucy at the beach?",
     "options": ["Yesterday.", "Last week.", "Today."],
     "answer": "Yesterday.", "answer_word": "yesterday"},
]

VOCAB_CHECK = [
    {"audio": "w_dolphin", "target": "dolphin", "set": "tasks", "options": ["dolphin", "turtle", "seal", "octopus"]},
    {"audio": "w_anchor", "target": "anchor", "set": "tasks", "options": ["anchor", "shell", "starfish", "seahorse"]},
    {"audio": "w_wasnt", "target": "wasnt", "set": "time", "options": ["wasnt", "were", "yesterday", "was"]},
    {"audio": "w_turtle", "target": "turtle", "set": "tasks", "options": ["turtle", "dolphin", "seal", "shell"]},
    {"audio": "w_ship", "target": "ship", "set": "phonics", "options": ["ship", "sea", "eat", "shellword"]},
    {"audio": "w_yesterday", "target": "yesterday", "set": "time", "options": ["yesterday", "lastweek", "were", "werent"]},
]

SCRAMBLE = ["shell", "seal", "turtle", "anchor", "crab", "fish"]
MEMORY_TASKS = ["anchor", "seahorse", "dolphin", "shell", "turtle", "octopus"]
LISTEN_GAME = [
    {"audio": "w_seahorse", "target": "seahorse", "set": "tasks", "options": ["seahorse", "dolphin", "turtle", "seal"]},
    {"audio": "w_octopus", "target": "octopus", "set": "tasks", "options": ["octopus", "starfish", "shell", "anchor"]},
    {"audio": "w_were", "target": "were", "set": "time", "options": ["were", "was", "wasnt", "yesterday"]},
    {"audio": "w_crab", "target": "crab", "set": "actions", "options": ["crab", "fish", "whale", "shark"]},
    {"audio": "w_starfish", "target": "starfish", "set": "tasks", "options": ["starfish", "shell", "seahorse", "seal"]},
    {"audio": "w_lastweek", "target": "lastweek", "set": "time", "options": ["lastweek", "yesterday", "was", "werent"]},
]

QUIZ = [
    {"q": "What is this?", "pic": "sea_octopus", "options": ["octopus", "turtle", "seal"], "answer": "octopus", "answer_word": "octopus"},
    {"q": "Listen and choose the word.", "audio": "w_seahorse", "options": ["seahorse", "dolphin", "starfish"], "answer": "seahorse", "answer_word": "seahorse"},
    {"q": "The turtle ___ in the sea yesterday.", "options": ["was", "were", "are"], "answer": "was", "answer_word": "was"},
    {"q": "The dolphins ___ near the boat yesterday.", "options": ["were", "was", "is"], "answer": "were", "answer_word": "were"},
    {"q": "I ___ at school last week. I was at the beach.", "options": ["wasn't", "weren't", "was"], "answer": "wasn't", "answer_word": "wasn't"},
    {"q": "They ___ on the boat last week.", "options": ["weren't", "wasn't", "was"], "answer": "weren't", "answer_word": "weren't"},
    {"q": "___ you at the beach yesterday?", "options": ["Were", "Was", "Are"], "answer": "Were", "answer_word": "Were"},
    {"q": "Were you at the beach yesterday? Yes, I ___.", "options": ["was", "were", "am"], "answer": "was", "answer_word": "was"},
    {"q": "We were at the beach ___. (the day before today)", "options": ["yesterday", "tomorrow", "today"], "answer": "yesterday", "answer_word": "yesterday"},
    {"q": "Which word has sh?", "options": ["shell", "sea", "seal"], "answer": "shell", "answer_word": "shell"},
    {"q": "Listen and choose the word.", "audio": "w_anchor", "options": ["anchor", "shell", "turtle"], "answer": "anchor", "answer_word": "anchor"},
    {"q": "Where were Ben and Lucy yesterday?", "options": ["At the beach.", "At school.", "On a boat."], "answer": "At the beach.", "answer_word": "beach"},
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
    clips["title"] = "Super Minds 3, Unit 5. Under the sea. What can we find under the sea?"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. At the beach."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_big"] = "What can we find under the sea?"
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
