# -*- coding: utf-8 -*-
"""SM3 Unit 4 'Around town' content. Verified in source_notes.md.
Original sentences/exercises/story retelling; textbook items not reused.
Variable names mirror Unit 3: TASKS=core places, TIME=prepositions,
ACTIONS=more places (expansion)."""

TASKS = [
    {"id": "bank", "word": "bank", "cn": "银行", "icon": "pl_bank", "ex": "The bank is near the park."},
    {"id": "tower", "word": "tower", "cn": "塔；高塔", "icon": "pl_tower", "ex": "The tower is very high."},
    {"id": "library", "word": "library", "cn": "图书馆", "icon": "pl_library", "ex": "I read books in the library."},
    {"id": "marketsquare", "word": "market square", "cn": "集市广场", "icon": "pl_marketsquare", "ex": "The market square is busy."},
    {"id": "supermarket", "word": "supermarket", "cn": "超市", "icon": "pl_supermarket", "ex": "We buy food in the supermarket."},
    {"id": "busstation", "word": "bus station", "cn": "汽车站", "icon": "pl_busstation", "ex": "The bus station is opposite the bank."},
    {"id": "sportscentre", "word": "sports centre", "cn": "体育中心", "icon": "pl_sportscentre", "ex": "I swim at the sports centre."},
    {"id": "map", "word": "map", "cn": "地图", "icon": "pl_map", "ex": "Look at the map."},
]

TIME = [
    {"id": "opposite", "word": "opposite", "cn": "在……对面", "icon": "pp_opposite", "ex": "The bank is opposite the park."},
    {"id": "near", "word": "near", "cn": "在……附近", "icon": "pp_near", "ex": "The library is near my school."},
    {"id": "between", "word": "between", "cn": "在……中间", "icon": "pp_between", "ex": "The shop is between the bank and the café."},
    {"id": "nextto", "word": "next to", "cn": "紧挨着", "icon": "pp_nextto", "ex": "The cinema is next to the tower."},
    {"id": "behind", "word": "behind", "cn": "在……后面", "icon": "pp_behind", "ex": "The car park is behind the museum."},
    {"id": "infrontof", "word": "in front of", "cn": "在……前面", "icon": "pp_infrontof", "ex": "The bus is in front of the school."},
]

ACTIONS = [
    {"id": "cinema", "word": "cinema", "cn": "电影院", "icon": "pl_cinema", "ex": "We watch films at the cinema."},
    {"id": "cafe", "word": "café", "cn": "咖啡馆", "icon": "pl_cafe", "ex": "Mum drinks coffee at the café."},
    {"id": "park", "word": "park", "cn": "公园", "icon": "pl_park", "ex": "We play in the park."},
    {"id": "shop", "word": "shop", "cn": "商店", "icon": "pl_shop", "ex": "I buy bread at the shop."},
    {"id": "museum", "word": "museum", "cn": "博物馆", "icon": "pl_museum", "ex": "The museum is below the tower."},
    {"id": "postoffice", "word": "post office", "cn": "邮局", "icon": "pl_postoffice", "ex": "The post office is near the bank."},
]

PHONICS = [
    {"id": "car", "word": "car", "cn": "汽车", "icon": "ph_car", "pat": "ar /aː/", "ex": "The car is red."},
    {"id": "parkword", "word": "park", "cn": "公园", "icon": "pl_park", "pat": "ar /aː/", "ex": "The park is near the tower."},
    {"id": "garden", "word": "garden", "cn": "花园", "icon": "ph_garden", "pat": "ar /aː/", "ex": "The garden is behind the house."},
    {"id": "market", "word": "market", "cn": "市场", "icon": "ph_market", "pat": "ar /aː/", "ex": "The market is in the square."},
    {"id": "robot", "word": "robot", "cn": "机器人", "icon": "ph_robot", "pat": "r /r/", "ex": "The robot is in the supermarket."},
    {"id": "river", "word": "river", "cn": "河", "icon": "ph_river", "pat": "r /r/", "ex": "The river is below the bridge."},
    {"id": "red", "word": "red", "cn": "红色", "icon": "ph_red", "pat": "r /r/", "ex": "The bus is red."},
    {"id": "run", "word": "run", "cn": "跑", "icon": "ph_run", "pat": "r /r/", "ex": "I run in the park."},
]

TIME_BUILDER = [
    {"pic": "pp_opposite", "sent": "The bank is opposite the park.", "distractor": "behind"},
    {"pic": "pp_near", "sent": "The library is near the school.", "distractor": "below"},
    {"pic": "pp_between", "sent": "The shop is between the bank and the café.", "distractor": "opposite"},
    {"pic": "pp_nextto", "sent": "The cinema is next to the tower.", "distractor": "behind"},
    {"pic": "pp_behind", "sent": "The car park is behind the museum.", "distractor": "near"},
    {"pic": "pp_infrontof", "sent": "The bus is in front of the school.", "distractor": "between"},
]

ADVERB_BUILDER = [
    {"pic": "pl_shop", "sent": "I'm going to the shop to buy bread.", "distractor": "buying"},
    {"pic": "pl_library", "sent": "She's going to the library to read a book.", "distractor": "reads"},
    {"pic": "pl_sportscentre", "sent": "We're going to the sports centre to swim.", "distractor": "swimming"},
    {"pic": "pl_cinema", "sent": "He's going to the cinema to watch a film.", "distractor": "watches"},
    {"pic": "pl_bank", "sent": "Dad is going to the bank to get money.", "distractor": "getting"},
]

SPELLING = [
    {"word": "car", "pat": "ar /aː/", "options": ["car", "cer", "carr"], "rule": "car — ar /aː/, like park and garden."},
    {"word": "park", "pat": "ar /aː/", "options": ["perk", "park", "parc"], "rule": "park — ar /aː/, like car and market."},
    {"word": "garden", "pat": "ar /aː/", "options": ["gorden", "garden", "gardin"], "rule": "garden — ar /aː/, like car and park."},
    {"word": "market", "pat": "ar /aː/", "options": ["merket", "market", "markit"], "rule": "market — ar /aː/, like garden."},
    {"word": "robot", "pat": "r /r/", "options": ["wobot", "robot", "robit"], "rule": "robot — r /r/, like river and red."},
    {"word": "river", "pat": "r /r/", "options": ["wiver", "river", "rivver"], "rule": "river — r /r/, like robot and run."},
    {"word": "red", "pat": "r /r/", "options": ["wed", "red", "rid"], "rule": "red — r /r/, like robot."},
    {"word": "run", "pat": "r /r/", "options": ["wun", "run", "ren"], "rule": "run — r /r/, like red and river."},
]

STORY = [
    {"scene": "town", "title": "In the town",
     "lines": ["Ben and Lucy are in the town.", "The clue says: Go up high in the town.", "\"Up high? Where?\" asks Lucy."],
     "q": "What does the clue say?",
     "options": ["Go up high in the town.", "Go under the sea.", "Go to the library."],
     "answer": "Go up high in the town.", "answer_word": "up high"},
    {"scene": "tower", "title": "The tower",
     "lines": ["\"Look! The tower!\" says Ben.", "The letter is on top of the tower.", "\"It's too high to climb,\" says Lucy."],
     "q": "Where is the letter?",
     "options": ["On top of the tower.", "In the library.", "Behind the bank."],
     "answer": "On top of the tower.", "answer_word": "tower"},
    {"scene": "ship", "title": "The pirate ship",
     "lines": ["Lucy sees a pirate ship at the fair.", "\"The pirate ship is higher!\" she says.", "\"Let's go on the ship!\" says Ben."],
     "q": "What is higher than the tower?",
     "options": ["The pirate ship.", "The bus station.", "The market square."],
     "answer": "The pirate ship.", "answer_word": "pirate ship"},
    {"scene": "above", "title": "Above the tower",
     "lines": ["The ship goes up, up, up.", "\"We're above the tower!\" says Ben.", "\"It's really high. It's scary!\" says Lucy."],
     "q": "Where are Ben and Lucy now?",
     "options": ["Above the tower.", "Below the tower.", "In the supermarket."],
     "answer": "Above the tower.", "answer_word": "above"},
    {"scene": "letter", "title": "The letter R",
     "lines": ["\"There's the letter! Look!\" says Ben.", "Lucy takes the letter R.", "\"It's an R. Great!\" she says."],
     "q": "What letter do they find?",
     "options": ["The letter R.", "The letter F.", "The letter S."],
     "answer": "The letter R.", "answer_word": "letter R"},
    {"scene": "wrong", "title": "The wrong place",
     "lines": ["Horax and Zelda are at the tower.", "\"Oh no!\" says Horax.", "\"We're in the wrong place!\" says Zelda."],
     "q": "Where are Horax and Zelda?",
     "options": ["In the wrong place.", "On the pirate ship.", "Above the tower."],
     "answer": "In the wrong place.", "answer_word": "wrong place"},
]

VOCAB_CHECK = [
    {"audio": "w_tower", "target": "tower", "set": "tasks", "options": ["tower", "bank", "library", "map"]},
    {"audio": "w_busstation", "target": "busstation", "set": "tasks", "options": ["busstation", "supermarket", "sportscentre", "marketsquare"]},
    {"audio": "w_opposite", "target": "opposite", "set": "time", "options": ["opposite", "near", "behind", "between"]},
    {"audio": "w_library", "target": "library", "set": "tasks", "options": ["library", "bank", "tower", "supermarket"]},
    {"audio": "w_car", "target": "car", "set": "phonics", "options": ["car", "robot", "garden", "river"]},
    {"audio": "w_between", "target": "between", "set": "time", "options": ["between", "nextto", "infrontof", "near"]},
]

SCRAMBLE = ["tower", "bank", "map", "river", "garden", "robot"]
MEMORY_TASKS = ["bank", "tower", "library", "supermarket", "busstation", "map"]
LISTEN_GAME = [
    {"audio": "w_bank", "target": "bank", "set": "tasks", "options": ["bank", "library", "tower", "map"]},
    {"audio": "w_supermarket", "target": "supermarket", "set": "tasks", "options": ["supermarket", "marketsquare", "sportscentre", "busstation"]},
    {"audio": "w_near", "target": "near", "set": "time", "options": ["near", "opposite", "behind", "infrontof"]},
    {"audio": "w_robot", "target": "robot", "set": "phonics", "options": ["robot", "car", "red", "garden"]},
    {"audio": "w_sportscentre", "target": "sportscentre", "set": "tasks", "options": ["sportscentre", "busstation", "library", "bank"]},
    {"audio": "w_map", "target": "map", "set": "tasks", "options": ["map", "tower", "bank", "library"]},
]

QUIZ = [
    {"q": "What is this?", "pic": "pl_tower", "options": ["tower", "bank", "library"], "answer": "tower", "answer_word": "tower"},
    {"q": "Listen and choose the words.", "audio": "w_busstation", "options": ["bus station", "sports centre", "market square"], "answer": "bus station", "answer_word": "bus station"},
    {"q": "The bank is ___ the park. (face to face)", "options": ["opposite", "behind", "below"], "answer": "opposite", "answer_word": "opposite"},
    {"q": "The shop is ___ the bank and the café.", "options": ["between", "opposite", "above"], "answer": "between", "answer_word": "between"},
    {"q": "I'm going to the library ___ a book.", "options": ["to read", "reading", "reads"], "answer": "to read", "answer_word": "to read"},
    {"q": "She's going to the sports centre ___.", "options": ["to swim", "swimming", "swims"], "answer": "to swim", "answer_word": "to swim"},
    {"q": "We're going ___ the cinema to watch a film.", "options": ["to", "at", "in"], "answer": "to", "answer_word": "to"},
    {"q": "Which word has ar /aː/?", "options": ["garden", "robot", "river"], "answer": "garden", "answer_word": "garden"},
    {"q": "Listen and choose the word.", "audio": "w_robot", "options": ["robot", "garden", "market"], "answer": "robot", "answer_word": "robot"},
    {"q": "What is higher than the tower?", "options": ["The pirate ship.", "The bank.", "The bus station."], "answer": "The pirate ship.", "answer_word": "pirate ship"},
    {"q": "The museum is ___ the tower. (lower)", "options": ["below", "above", "opposite"], "answer": "below", "answer_word": "below"},
    {"q": "What letter do Ben and Lucy find?", "options": ["The letter R.", "The letter F.", "The letter S."], "answer": "The letter R.", "answer_word": "letter R"},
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
    clips["title"] = "Super Minds 3, Unit 4. Around town. What do we find in towns?"
    clips["mode_vocab"] = "Word Explorer. Tap a card and listen!"
    clips["mode_workshop"] = "Sentence Workshop. Build and spell!"
    clips["mode_story"] = "Story Time. Up high."
    clips["mode_games"] = "Game Zone. Play and win stars!"
    clips["mode_quiz"] = "Challenge Quiz. Show what you know!"
    clips["g_scramble"] = "Word Scramble. Tap the letters in order!"
    clips["g_memory"] = "Memory Match. Find the pairs!"
    clips["g_listen"] = "Listen and Tap. Listen and tap the right one!"
    clips["fb_yes"] = "Yes! That's right!"
    clips["fb_try"] = "Try again!"
    clips["fb_done"] = "Great job! You did it!"
    clips["fb_perfect"] = "Perfect! Well done!"
    clips["q_big"] = "What do we find in towns?"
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
