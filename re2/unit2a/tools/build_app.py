# -*- coding: utf-8 -*-
"""Build RE2 Unit 2A app index.html; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 2A "Song of the Humpback".
Text dual-verified by parent (Scribd scan pp.22-25 + handout); see source_notes.md.
Shuffle: Fisher-Yates at render time for EVERY choice item; answer judged by
option identity/text, never stored position. Stored order also varied."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")

PASSAGE = {
 "A": [
  'Herman Melville, the writer of the famous whale story Moby Dick, once wrote that humpback whales were "the most lighthearted of all the whales."',
  "A favorite of whale watchers everywhere, they often swim in ocean areas close to land and are active at the surface.",
  "They can often be seen breaching, or rising out of the water, and then coming down with a great splash.",
  "Humpbacks are intelligent animals, and can be seen working together to hunt schools of small fish.",
  "And, if you listen closely, you might even hear one singing.",
 ],
 "B": [
  "Marine biologist Jim Darling has studied the songs of humpback whales for more than 25 years.",
  "While recording whale songs on a boat near Hawaii, he invited author Douglas Chadwick to experience diving with a humpback.",
  "In the water, Chadwick heard the whale's songs in a way he had never heard them before.",
  '"Suddenly, I no longer heard the whale\'s voice in my ears," he said.',
  '"I felt it inside my head and bones."',
 ],
 "C": [
  "When swimming with the whale, Chadwick could see that it was aware of him, but not worried by his presence.",
  "The 13-meter-long giant looked him over curiously, but never harmed him.",
  "The whale then swam under the boat.",
  "It pointed its head down to the ocean floor and, with flippers extended out to its sides, began to sing.",
  "Up in the boat, Darling recorded the whale's song.",
  "Humpback whale songs can be long and complex, sometimes lasting for 30 minutes or more.",
  "They are perhaps the longest songs sung by any animal.",
 ],
 "D": [
  "Darling says that only male humpbacks sing, but for unknown reasons.",
  "One idea is that they sing to attract females.",
  "However, when a group of scientists played recordings of whale songs in the ocean, female whales did not respond.",
  "Another idea is that male humpbacks use their songs to let other males know they are in the area.",
 ],
 "E": [
  "Researchers have also found that humpback whale songs are different in different parts of the world, perhaps like whale national anthems.",
  "They may also be like hit tunes on the radio, changing over time\u2014from one year to the next, or even over a single breeding season.",
 ],
 "F": [
  "There is still so much the scientists don't know, and years of study lie ahead for whale researchers like Jim Darling.",
  '"Why do I do it?" he wonders aloud.',
  '"Human beings like puzzles. I want to know."',
 ],
 "G": [
  "Another member of the research team, photographer Flip Nicklin, recalls a special moment he had while interacting with a humpback.",
  "While he was snorkeling some distance from the huge animal, it approached him until it was just a few meters away.",
  "It then gently carried Nicklin toward its eye with a flipper, as if examining him.",
  "Apparently, the desire to understand a different species goes both ways.",
 ],
}
HEADINGS = {"B": "Recording Gentle Giants", "D": "Why Do They Sing?"}
FULL = " ".join(s for p in PASSAGE.values() for s in p)

# key: (word, pos, gloss, family, tier)  tier1=target 10, tier2=10, tier3=28
WORDS = {
 "lighthearted": ("lighthearted", "adj.", "轻松愉快的；无忧无虑的", "the most lighthearted of all the whales 所有鲸鱼中最快乐的", 1),
 "recording": ("recording", "n.", "录音；记录", "play recordings of whale songs 播放鲸歌录音；record v. 录制", 1),
 "experience": ("experience", "v.", "体验；经历", "experience diving with a humpback 体验与座头鲸潜水", 1),
 "aware": ("aware", "adj.", "意识到的；察觉的", "be aware of him 察觉到他", 1),
 "curiously": ("curiously", "adv.", "好奇地", "looked him over curiously 好奇地打量他；curious adj. 好奇的", 1),
 "complex": ("complex", "adj.", "复杂的", "long and complex songs 又长又复杂的歌", 1),
 "unknown": ("unknown", "adj.", "未知的；不明的", "for unknown reasons 出于未知的原因；know v. 知道", 1),
 "attract": ("attract", "v.", "吸引", "attract females 吸引雌鲸", 1),
 "interacting": ("interacting", "v.", "互动；交流", "interact with a humpback 与座头鲸互动", 1),
 "apparently": ("apparently", "adv.", "显然；看来", "Apparently, … 显然，……；apparent adj. 明显的", 1),
 "breach": ("breach", "v.", "跃出水面", "be seen breaching 被看见跃出水面", 2),
 "surface": ("surface", "n.", "表面；水面", "active at the surface 在水面活跃", 2),
 "intelligent": ("intelligent", "adj.", "聪明的；有智慧的", "intelligent animals 聪明的动物", 2),
 "giant": ("giant", "n./adj.", "巨人；巨大的", "a 13-meter-long giant 一个13米长的庞然大物", 2),
 "harm": ("harm", "v.", "伤害", "never harmed him 从未伤害他", 2),
 "female": ("female", "n./adj.", "雌性（的）", "attract females 吸引雌鲸；male 雄性", 2),
 "respond": ("respond", "v.", "回应；作出反应", "did not respond 没有回应", 2),
 "breeding": ("breeding", "adj.", "繁殖的", "a breeding season 一个繁殖季节", 2),
 "tune": ("tune", "n.", "曲调；歌曲", "hit tunes 热门歌曲", 2),
 "species": ("species", "n.", "物种", "a different species 另一个物种", 2),
 "favorite": ("favorite", "n.", "最喜欢的人/物", "a favorite of whale watchers 观鲸者的最爱", 3),
 "whale": ("whale", "n.", "鲸鱼", "humpback whale 座头鲸", 3),
 "watcher": ("watcher", "n.", "观看者；观察者", "whale watchers 观鲸者", 3),
 "splash": ("splash", "n.", "水花；溅起的水", "a great splash 一大片水花", 3),
 "hunt": ("hunt", "v.", "猎食；捕猎", "hunt schools of small fish 猎食成群的小鱼", 3),
 "closely": ("closely", "adv.", "仔细地；靠近地", "listen closely 仔细听", 3),
 "marine": ("marine", "adj.", "海洋的", "marine biologist 海洋生物学家", 3),
 "biologist": ("biologist", "n.", "生物学家", "marine biologist 海洋生物学家", 3),
 "author": ("author", "n.", "作者；作家", "author Douglas Chadwick 作家道格拉斯·查德威克", 3),
 "presence": ("presence", "n.", "在场；存在", "worried by his presence 因他的在场而不安", 3),
 "extended": ("extended", "adj.", "伸展的；展开的", "flippers extended out 鳍伸展到两侧", 3),
 "flipper": ("flipper", "n.", "鳍（鲸、海豹等的）", "with a flipper 用一只鳍", 3),
 "longest": ("longest", "adj.", "最长的", "the longest songs 最长的歌", 3),
 "male": ("male", "n./adj.", "雄性（的）", "only male humpbacks sing 只有雄性座头鲸唱歌", 3),
 "reason": ("reason", "n.", "原因；理由", "for unknown reasons 出于未知的原因", 3),
 "area": ("area", "n.", "地区；区域", "in the area 在这一带", 3),
 "hit": ("hit", "adj.", "走红的；热门的", "hit tunes 热门歌曲", 3),
 "radio": ("radio", "n.", "收音机；广播", "on the radio 在广播里", 3),
 "season": ("season", "n.", "季节", "a breeding season 繁殖季节", 3),
 "puzzle": ("puzzle", "n.", "谜题；难题", "Human beings like puzzles. 人类喜欢解谜。", 3),
 "photographer": ("photographer", "n.", "摄影师", "photographer Flip Nicklin 摄影师弗利普·尼克林", 3),
 "snorkel": ("snorkel", "v.", "浮潜", "go snorkeling 去浮潜", 3),
 "distance": ("distance", "n.", "距离", "some distance from… 离……有一段距离", 3),
 "huge": ("huge", "adj.", "巨大的", "the huge animal 这头巨兽", 3),
 "gently": ("gently", "adv.", "轻轻地；温柔地", "gently carried Nicklin 轻轻地托着尼克林", 3),
 "eye": ("eye", "n.", "眼睛", "toward its eye 朝它的眼睛", 3),
 "desire": ("desire", "n.", "愿望；渴望", "the desire to understand 理解的渴望", 3),
 "understand": ("understand", "v.", "理解；懂", "understand a different species 理解另一个物种", 3),
}
SURFACE = {
 "lighthearted": "lighthearted", "favorite": "favorite", "whale": "whale",
 "watchers": "watcher", "areas": "area", "surface": "surface",
 "breaching": "breach", "splash": "splash", "intelligent": "intelligent",
 "hunt": "hunt", "closely": "closely", "marine": "marine",
 "biologist": "biologist", "recording": "recording", "author": "author",
 "experience": "experience", "aware": "aware", "presence": "presence",
 "giant": "giant", "curiously": "curiously", "harmed": "harm",
 "flippers": "flipper", "extended": "extended", "recorded": "recording",
 "complex": "complex", "longest": "longest", "male": "male",
 "unknown": "unknown", "reasons": "reason", "attract": "attract",
 "females": "female", "recordings": "recording", "female": "female",
 "respond": "respond", "males": "male", "area": "area",
 "hit": "hit", "tunes": "tune", "radio": "radio",
 "breeding": "breeding", "season": "season", "puzzles": "puzzle",
 "photographer": "photographer", "interacting": "interacting",
 "snorkeling": "snorkel", "distance": "distance", "huge": "huge",
 "gently": "gently", "eye": "eye", "flipper": "flipper",
 "apparently": "apparently", "desire": "desire", "understand": "understand",
 "species": "species", "whales": "whale",
}
CORE = ["lighthearted", "recording", "experience", "aware", "curiously",
        "complex", "unknown", "attract", "interacting", "apparently",
        "breach", "surface", "intelligent", "giant", "harm",
        "female", "respond", "breeding", "tune", "species"]
# new simple example sentences for CORE cards (audio x_* matches this text)
EXAMPLES = {
 "lighthearted": "The children were lighthearted and happy.",
 "recording": "I listened to a recording of whale songs.",
 "experience": "We experienced a wonderful day at sea.",
 "aware": "The whale was aware of the boat.",
 "curiously": "The cat looked at me curiously.",
 "complex": "This is a complex problem.",
 "unknown": "The reason is still unknown.",
 "attract": "Flowers attract bees.",
 "interacting": "The children are interacting with the dolphins.",
 "apparently": "Apparently, the whale wanted to look at him.",
 "breach": "The whale breached near our boat.",
 "surface": "The whale came to the surface.",
 "intelligent": "Dolphins are intelligent animals.",
 "giant": "A giant whale swam past us.",
 "harm": "We must not harm wild animals.",
 "female": "The female whale stayed with her calf.",
 "respond": "The whale did not respond to the song.",
 "breeding": "Spring is the breeding season for many birds.",
 "tune": "I know this tune very well.",
 "species": "This species of whale is very large.",
}

# Stored answer positions are deliberately varied; render-time shuffle decides display order.
MAIN_IDEAS = {
 "A": (["Humpbacks live far from land and rarely come to the surface.", "Humpbacks are cheerful, active, intelligent whales that people love to watch.", "Humpbacks are the largest animals in the ocean."], "Humpbacks are cheerful, active, intelligent whales that people love to watch."),
 "B": (["A researcher and a writer experience a humpback's song in the water.", "Jim Darling teaches whales to sing near Hawaii.", "Whale songs can only be heard on a boat."], "A researcher and a writer experience a humpback's song in the water."),
 "C": (["The whale attacked the swimmers near the boat.", "Darling stopped recording because the song was too short.", "The whale sang a long, complex song and did not harm the swimmer."], "The whale sang a long, complex song and did not harm the swimmer."),
 "D": (["Scientists have two ideas about why male humpbacks sing, but neither is proven.", "Female humpbacks sing to attract males.", "Scientists now know exactly why humpbacks sing."], "Scientists have two ideas about why male humpbacks sing, but neither is proven."),
 "E": (["Whale songs are the same everywhere in the world.", "Whale songs differ by place and change over time, like popular songs.", "Whales learn songs from the radio."], "Whale songs differ by place and change over time, like popular songs."),
 "F": (["Researchers have answered every question about whale songs.", "Darling wants to stop studying whales.", "Much is still unknown, and Darling studies whales because he loves puzzles."], "Much is still unknown, and Darling studies whales because he loves puzzles."),
 "G": (["A whale seemed to examine a photographer, so curiosity goes both ways.", "Nicklin swam away because the whale was dangerous.", "Photographers should never go near whales."], "A whale seemed to examine a photographer, so curiosity goes both ways."),
}

VOC_MEANING = [
 ("Melville called humpbacks the most ___ of all the whales.", ["dangerous", "lighthearted", "silent"], "lighthearted", "the most lighthearted of all the whales"),
 ("Chadwick was invited to ___ diving with a humpback.", ["experience", "attract", "record"], "experience", "to experience diving with a humpback"),
 ("The whale was ___ of Chadwick, but not worried by him.", ["afraid", "tired", "aware"], "aware", "it was aware of him"),
 ("The giant looked Chadwick over ___.", ["curiously", "angrily", "quickly"], "curiously", "looked him over curiously"),
 ("Humpback songs can be long and ___.", ["simple", "complex", "quiet"], "complex", "can be long and complex"),
 ("Only males sing, but for ___ reasons.", ["known", "simple", "unknown"], "unknown", "for unknown reasons"),
 ("One idea is that males sing to ___ females.", ["attract", "frighten", "follow"], "attract", "they sing to attract females"),
 ("___, the desire to understand goes both ways.", ["Sadly", "Apparently", "Finally"], "Apparently", "Apparently, the desire to understand"),
]
VOC_BANK = ["recording", "interacting", "aware", "complex", "unknown", "attract", "apparently", "experience"]
VOC_FILL = [
 ("While ___ whale songs, Darling invited Chadwick into the water.", "recording"),
 ("Nicklin recalls a moment while ___ with a humpback.", "interacting"),
 ("The whale knew Chadwick was there; it was ___ of him.", "aware"),
 ("A song with many different parts is ___.", "complex"),
 ("Nobody knows the reason yet; it is still ___.", "unknown"),
 ("Bright flowers ___ bees and butterflies.", "attract"),
 ("___, both humans and whales are curious about each other.", "apparently"),
 ("Diving with a whale is an amazing thing to ___.", "experience"),
]
VOC_MATCH = [
 ("lighthearted", "cheerful and happy"),
 ("aware", "knowing that something is there"),
 ("complex", "having many parts; not simple"),
 ("unknown", "not known"),
 ("attract", "to make someone come closer or be interested"),
 ("apparently", "as it seems; clearly"),
]
CHUNKS = [
 ("a1", ["Herman Melville,", "the writer of the famous whale story Moby Dick,", "once wrote that humpback whales were", '"the most lighthearted of all the whales."'],
  "the writer of… 是插入语，补充说明 Melville 是谁；once wrote that… = 曾经写道……"),
 ("b2", ["While recording whale songs on a boat near Hawaii,", "he invited author Douglas Chadwick", "to experience diving with a humpback."],
  "While recording… = 在录鲸歌的时候（while + -ing）；invite sb. to do sth. = 邀请某人做某事。"),
 ("c4", ["It pointed its head down to the ocean floor", "and, with flippers extended out to its sides,", "began to sing."],
  "point…down = 把……朝下；with flippers extended = 鳍向两侧伸展着（with + 名词 + 过去分词）。"),
 ("c6", ["Humpback whale songs can be long and complex,", "sometimes lasting for 30 minutes or more."],
  "lasting for 30 minutes = 持续 30 分钟；sometimes lasting… 是现在分词短语补充说明。"),
 ("d3", ["However,", "when a group of scientists played recordings of whale songs in the ocean,", "female whales did not respond."],
  "However = 然而（转折）；when 引导时间状语从句；respond = 作出回应。"),
 ("e2", ["They may also be like hit tunes on the radio,", "changing over time\u2014", "from one year to the next,", "or even over a single breeding season."],
  "be like = 像……一样；changing over time = 随时间变化；from one year to the next = 从一年到下一年。"),
 ("g2", ["While he was snorkeling some distance from the huge animal,", "it approached him", "until it was just a few meters away."],
  "While he was snorkeling = 当他浮潜时（过去进行时）；until = 直到……为止；a few meters away = 几米远。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How to swim safely with whales.", "Humpback whale songs and the mystery of why males sing.", "The life of Herman Melville."],
  "Humpback whale songs and the mystery of why males sing.", None),
 ("DETAIL 细节", "How did Chadwick feel the whale's song in the water?",
  ["Only in his ears, like music on the radio.", "He could not hear it at all.", "Inside his head and bones."],
  "Inside his head and bones.", "I felt it inside my head and bones"),
 ("DETAIL 细节", "What did the whale do before it began to sing?",
  ["It pointed its head down and extended its flippers.", "It jumped out of the water near the boat.", "It swam away from the boat."],
  "It pointed its head down and extended its flippers.", "with flippers extended out to its sides, began to sing"),
 ("SCANNING 扫描", "How long can a humpback song last?",
  ["About 13 minutes.", "30 minutes or more.", "More than 25 years."],
  "30 minutes or more.", "lasting for 30 minutes or more"),
 ("DETAIL 细节", "What happened when scientists played whale-song recordings in the ocean?",
  ["Female whales swam toward the sound.", "Male whales began to sing back.", "Female whales did not respond."],
  "Female whales did not respond.", "female whales did not respond"),
 ("DETAIL 细节", "How are whale songs like hit tunes?",
  ["They change over time.", "They are played on the radio.", "They are always the same."],
  "They change over time.", "changing over time"),
 ("VOCAB 词义", 'In paragraph C, "looked him over" is closest in meaning to ___.',
  ["examined him for a short time", "jumped over him", "ignored him"], "examined him for a short time", "looked him over curiously"),
 ("DETAIL 细节", "What did the whale do to Nicklin?",
  ["It carried him toward its eye with a flipper.", "It pushed him back to the boat.", "It sang to him for 30 minutes."],
  "It carried him toward its eye with a flipper.", "gently carried Nicklin toward its eye with a flipper"),
]
NUMBERS = [  # (label, value, icon)
 ("Ideas scientists have about why males sing", 2, "bulb"),
 ("Years until a young humpback stops growing", 10, "calf"),
 ("Length of the giant whale Chadwick met (meters)", 13, "whale"),
 ("Years Darling has studied whale songs (more than ___)", 25, "calendar"),
 ("Minutes a humpback song can last (or more)", 30, "clock"),
]
# Pronoun Reference skill: newly written items (not textbook REFERENCE items)
# (sentence with **pronoun**, question, options, answer, evidence)
SKILL_Q = [
 ("A favorite of whale watchers everywhere, **they** often swim in ocean areas close to land.",
  "“they” refers to ___.", ["whale watchers", "humpback whales", "ocean areas"], "humpback whales",
  "they often swim in ocean areas close to land"),
 ("Chadwick could see that **it** was aware of him.",
  "“it” refers to ___.", ["the whale", "Chadwick", "the boat"], "the whale",
  "it was aware of him"),
 ("One idea is that **they** sing to attract females.",
  "“they” refers to ___.", ["females", "scientists", "male humpbacks"], "male humpbacks",
  "they sing to attract females"),
 ("Humpback whale songs are different in different parts of the world. **They** may also be like hit tunes on the radio.",
  "“They” refers to ___.", ["humpback whale songs", "different parts of the world", "hit tunes"], "humpback whale songs",
  "They may also be like hit tunes"),
 ("While he was snorkeling some distance from the huge animal, **it** approached him.",
  "“it” refers to ___.", ["the distance", "Nicklin", "the huge animal (the humpback)"], "the huge animal (the humpback)",
  "it approached him until it was just a few meters away"),
]
SKILL_TIMED = [
 ("While recording whale songs on a boat near Hawaii, **he** invited author Douglas Chadwick to experience diving with a humpback.",
  "“he” refers to ___.", ["Douglas Chadwick", "Jim Darling", "the humpback"], "Jim Darling",
  "he invited author Douglas Chadwick"),
 ("The 13-meter-long giant looked **him** over curiously, but never harmed him.",
  "“him” refers to ___.", ["Chadwick", "Darling", "the giant"], "Chadwick",
  "looked him over curiously"),
 ("It then gently carried Nicklin toward **its** eye with a flipper.",
  "“its” refers to ___.", ["Nicklin's", "the flipper's", "the whale's"], "the whale's",
  "toward its eye with a flipper"),
]
SELF_Q = [
 ("Melville called humpbacks the most ___ of all the whales.", ["lighthearted", "dangerous", "intelligent"], "lighthearted", "the most lighthearted of all the whales"),
 ("Humpbacks can be seen ___ out of the water with a great splash.", ["breaching", "singing", "hunting"], "breaching", "be seen breaching"),
 ("Darling has studied whale songs for more than ___ years.", ["10", "25", "30"], "25", "for more than 25 years"),
 ("In the water, Chadwick felt the song inside his ___ and bones.", ["ears", "head", "hands"], "head", "inside my head and bones"),
 ("The giant that looked Chadwick over was ___ meters long.", ["13", "10", "30"], "13", "The 13-meter-long giant"),
 ("A humpback song can last for ___ minutes or more.", ["13", "25", "30"], "30", "lasting for 30 minutes or more"),
 ("Only ___ humpbacks sing.", ["female", "young", "male"], "male", "only male humpbacks sing"),
 ("When recordings were played, female whales ___.", ["sang back", "did not respond", "swam closer"], "did not respond", "female whales did not respond"),
 ("Whale songs in different parts of the world are ___.", ["the same", "different", "always short"], "different", "songs are different in different parts of the world"),
 ("Darling studies whales because human beings like ___.", ["puzzles", "songs", "boats"], "puzzles", "Human beings like puzzles"),
 ("The whale carried Nicklin toward its ___ with a flipper.", ["mouth", "eye", "tail"], "eye", "toward its eye with a flipper"),
 ("Young humpbacks do not stop growing until they are ___ years old.", ["two", "ten", "thirteen"], "ten", None),
]
PATTERNS = [
 ("be aware of", "察觉到；意识到", "It was aware of him, but not worried by his presence."),
 ("look over", "打量；检查", "The giant looked him over curiously."),
 ("no longer", "不再", "I no longer heard the whale's voice in my ears."),
 ("attract sb.", "吸引某人/某物", "They sing to attract females."),
 ("let sb. know", "让某人知道", "Songs let other males know they are in the area."),
 ("lie ahead", "在前方；即将到来", "Years of study lie ahead for whale researchers."),
 ("as if", "好像；仿佛", "It carried Nicklin toward its eye, as if examining him."),
 ("go both ways", "双向的；彼此都一样", "The desire to understand a different species goes both ways."),
]
STAR_BREAKDOWN = {"main_idea": 7, "voc_meaning": 8, "voc_fill": 8, "voc_match": 6,
                  "chunks": 7, "read_q": 8, "numbers": 5, "number_rank": 1,
                  "skill": 5, "skill_timed": 3, "self_q": 12}

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_total"]
    assert len(MAIN_IDEAS) == 7 and len(VOC_MEANING) == 8 and len(VOC_FILL) == 8
    assert len(VOC_MATCH) == 6 and len(CHUNKS) == 7 and len(READ_Q) == 8
    assert len(NUMBERS) == 5 and len(SKILL_Q) == 5 and len(SKILL_TIMED) == 3 and len(SELF_Q) == 12
    assert sum(1 for v in WORDS.values() if v[4] == 1) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 2) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 3) == 28
    assert len(CORE) == 20 and set(EXAMPLES) == set(CORE)
    def ev_check(ev, where):
        if ev is None: return
        ok = ev.lower() in FULL.lower()
        rep["scanning_evidence"].append({"where": where, "evidence": ev, "found": ok})
        assert ok, f"evidence not found: {where} {ev}"
    stored_pos = []
    def ans_check(opts, ans, where):
        ok = ans in opts and len(set(opts)) == len(opts)
        rep["answer_words"].append({"where": where, "answer": ans, "in_options": ok})
        assert ok, f"answer problem: {where} {ans} {opts}"
        stored_pos.append(opts.index(ans))
    for p, (opts, ans) in MAIN_IDEAS.items(): ans_check(opts, ans, f"mainidea-{p}")
    for i, (s, opts, ans, ev) in enumerate(VOC_MEANING):
        ans_check(opts, ans, f"vocmeaning-{i}"); ev_check(ev, f"vocmeaning-{i}")
    for i, (s, ans) in enumerate(VOC_FILL):
        assert ans in VOC_BANK
        rep["answer_words"].append({"where": f"vocfill-{i}", "answer": ans, "in_options": True})
        stored_pos.append(VOC_BANK.index(ans) % 3)
    for i, (t, q, opts, ans, ev) in enumerate(READ_Q):
        ans_check(opts, ans, f"readq-{i}"); ev_check(ev, f"readq-{i}")
    for i, (s, q, opts, ans, ev) in enumerate(SKILL_Q + SKILL_TIMED):
        ans_check(opts, ans, f"skill-{i}"); ev_check(ev, f"skill-{i}")
    for i, (q, opts, ans, ev) in enumerate(SELF_Q):
        ans_check(opts, ans, f"selfq-{i}"); ev_check(ev, f"selfq-{i}")
    rep["stored_answer_position_counts_mod3"] = {str(i): stored_pos.count(i) for i in range(3)}
    assert stored_pos.count(0) < len(stored_pos) * 0.6, "stored order encodes correct=first"
    sent_by_id = {}
    for p, ss in PASSAGE.items():
        for i, s in enumerate(ss): sent_by_id[f"{p.lower()}{i+1}"] = s
    for sid, chunks, _ in CHUNKS:
        joined = " ".join(chunks).replace("\u2014 ", "\u2014")
        assert joined == sent_by_id[sid], f"chunks mismatch {sid}: {joined!r} vs {sent_by_id[sid]!r}"
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    vals = sorted(v for _, v, _ in NUMBERS)
    assert vals == [2, 10, 13, 25, 30], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        assert key in WORDS, (surf, key)
    FP = {"a1":(24,"Herman","whales"),"a2":(21,"A","surface"),"a3":(20,"They","splash"),"a4":(16,"Humpbacks","fish"),"a5":(11,"And","singing"),
          "b1":(16,"Marine","years"),"b2":(20,"While","humpback"),"b3":(17,"In","before"),"b4":(13,"Suddenly","said"),"b5":(8,"I","bones"),
          "c1":(20,"When","presence"),"c2":(11,"The","him"),"c3":(7,"The","boat"),"c4":(20,"It","sing"),"c5":(9,"Up","song"),"c6":(15,"Humpback","more"),"c7":(10,"They","animal"),
          "d1":(11,"Darling","reasons"),"d2":(9,"One","females"),"d3":(19,"However","respond"),"d4":(19,"Another","area"),
          "e1":(21,"Researchers","anthems"),"e2":(25,"They","season"),
          "f1":(21,"There","Darling"),"f2":(8,"Why","aloud"),"f3":(8,"Human","know"),
          "g1":(20,"Another","humpback"),"g2":(21,"While","away"),"g3":(15,"It","him"),"g4":(11,"Apparently","ways")}
    assert len(FP) == 30
    for sid, (n, f, l) in FP.items():
        toks = sent_by_id[sid].split()
        assert len(toks) == n, (sid, len(toks), n)
        assert toks[0].strip('",') == f, (sid, toks[0], f)
        assert toks[-1].strip('."') == l, (sid, toks[-1], l)
    rep["fingerprint"] = "30/30 sentences match fingerprint (word count + first/last word)"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,",
          len(rep["answer_words"]), "answer words, fingerprint 30/30, stars", rep["star_total"],
          "stored-pos", rep["stored_answer_position_counts_mod3"])
    return rep

ICONS = {
 "whale": '<svg viewBox="0 0 100 100"><path d="M12 58c10-18 30-28 50-24 10 2 18 8 22 16l6-8c1 10-2 20-10 26-14 12-38 14-56 4-6-4-10-8-12-14z" fill="#4dabf7" stroke="#1971c2" stroke-width="4"/><path d="M20 66c14 8 34 8 48-2" stroke="#d0ebff" stroke-width="4" fill="none"/><circle cx="34" cy="52" r="3.5" fill="#123"/><path d="M46 72c2 6 8 9 14 8-3-5-8-8-14-8z" fill="#1971c2"/><path d="M38 30c0-6 4-10 8-12M48 32c2-6 6-9 11-10" stroke="#74c0fc" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "boat": '<svg viewBox="0 0 100 100"><path d="M14 62h72l-10 18H26z" fill="#c96f2e" stroke="#8a4b12" stroke-width="4"/><rect x="38" y="40" width="26" height="22" fill="#fff" stroke="#666" stroke-width="3"/><path d="M51 40V16l16 20H51z" fill="#ffd166" stroke="#b97d35" stroke-width="3"/><path d="M8 88c8-6 16-6 24 0s16 6 24 0 16-6 24 0" stroke="#4dabf7" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "flipper": '<svg viewBox="0 0 100 100"><path d="M24 20c22 4 40 20 50 44 2 6-4 12-10 10C40 66 26 48 22 28c0-5 0-8 2-8z" fill="#4dabf7" stroke="#1971c2" stroke-width="4"/><path d="M30 30c14 8 26 20 34 36" stroke="#d0ebff" stroke-width="4" fill="none"/></svg>',
 "note": '<svg viewBox="0 0 100 100"><path d="M38 74V26l36-8v42" stroke="#7048e8" stroke-width="6" fill="none"/><ellipse cx="30" cy="76" rx="11" ry="8" fill="#9775fa" stroke="#7048e8" stroke-width="3"/><ellipse cx="66" cy="62" rx="11" ry="8" fill="#9775fa" stroke="#7048e8" stroke-width="3"/></svg>',
 "eye": '<svg viewBox="0 0 100 100"><path d="M8 50c12-18 26-26 42-26s30 8 42 26c-12 18-26 26-42 26S20 68 8 50z" fill="#fff" stroke="#1971c2" stroke-width="4"/><circle cx="50" cy="50" r="14" fill="#4dabf7" stroke="#1971c2" stroke-width="3"/><circle cx="50" cy="50" r="6" fill="#123"/></svg>',
 "bulb": '<svg viewBox="0 0 100 100"><circle cx="50" cy="42" r="24" fill="#ffe066" stroke="#b97d35" stroke-width="4"/><rect x="42" y="66" width="16" height="10" fill="#adb5bd" stroke="#666" stroke-width="3"/><path d="M44 82h12" stroke="#666" stroke-width="4" stroke-linecap="round"/><path d="M50 8v6M18 24l5 5M82 24l-5 5" stroke="#f08c00" stroke-width="4" stroke-linecap="round"/></svg>',
 "calf": '<svg viewBox="0 0 100 100"><path d="M16 60c8-14 24-22 40-18 8 2 14 6 18 12l5-6c1 8-2 16-8 21-11 9-30 11-45 3-5-3-8-7-10-12z" fill="#a5d8ff" stroke="#1971c2" stroke-width="4"/><circle cx="34" cy="54" r="3" fill="#123"/><path d="M62 34c4-8 12-12 20-10-2 8-8 13-16 14z" fill="#ffd6e8" stroke="#d65d82" stroke-width="3"/></svg>',
 "calendar": '<svg viewBox="0 0 100 100"><rect x="16" y="22" width="68" height="62" rx="8" fill="#fff" stroke="#1971c2" stroke-width="4"/><rect x="16" y="22" width="68" height="16" fill="#4dabf7"/><path d="M32 14v14M68 14v14" stroke="#666" stroke-width="5" stroke-linecap="round"/><circle cx="34" cy="54" r="4" fill="#ffd166"/><circle cx="50" cy="54" r="4" fill="#ffd166"/><circle cx="66" cy="54" r="4" fill="#ff8fab"/><circle cx="34" cy="70" r="4" fill="#a9d8a9"/><circle cx="50" cy="70" r="4" fill="#a9d8a9"/></svg>',
 "clock": '<svg viewBox="0 0 100 100"><circle cx="50" cy="52" r="36" fill="#fff" stroke="#7048e8" stroke-width="5"/><path d="M50 52V32M50 52l14 8" stroke="#333" stroke-width="5" stroke-linecap="round"/><path d="M38 12h24" stroke="#7048e8" stroke-width="6" stroke-linecap="round"/></svg>',
}

def wrap_sentence(s):
    s = s.replace("\u2014", " \u2014 ")
    out = []
    for tok in re.split(r"(\s+)", s):
        if tok.strip() == "":
            out.append(tok); continue
        m = re.match(r"^([^\w]*)([\w'-]+)([^\w]*)$", tok)
        if not m:
            out.append(tok); continue
        pre, core, post = m.groups()
        key = SURFACE.get(core.lower().strip("'"))
        if key:
            out.append(f'{pre}<button class="w" data-w="{key}">{core}</button>{post}')
        else:
            out.append(tok)
    return "".join(out).replace(" \u2014 ", "\u2014")

def passage_html():
    h = []
    for p, ss in PASSAGE.items():
        if p in HEADINGS:
            h.append(f'<h2 class="subhead">{HEADINGS[p]}</h2>')
        h.append(f'<div class="para" id="para-{p}"><div class="para-head"><span class="para-tag">Paragraph {p}</span>'
                 f'<button class="play-para" data-audio="p_{p.lower()}">▶ 整段跟读</button></div><p class="ptext">')
        for i, s in enumerate(ss):
            h.append(f'<span class="sent" data-audio="s_{p.lower()}{i+1}">{wrap_sentence(s)}</span> ')
        h.append('</p>')
        opts, ans = MAIN_IDEAS[p]
        h.append(f'<div class="check" data-para="{p}"><div class="check-q">这一段主要讲什么？（Main idea）</div><div class="opts">')
        for o in opts:
            h.append(f'<button class="opt" data-ans="{1 if o==ans else 0}">{o}</button>')
        h.append('</div><div class="fb"></div></div></div>')
    h.append('<div class="card"><h3>课文小注（Footnotes）</h3><ul class="big">'
             '<li><b>lighthearted</b> = cheerful and happy</li>'
             '<li><b>marine biologist</b> = a scientist who studies ocean life</li>'
             '<li><b>look over</b> = examine for a short period</li>'
             '<li><b>flippers</b> = the two flat body parts that stick out from the side of a whale, seal, etc.</li>'
             '<li><b>national anthem</b> = a country\'s song, chosen to represent its people</li></ul>'
             '<p class="hint">图片说明：A humpback whale breaches at sunrise off the coast of Petersburg, Alaska. / '
             'A humpback whale calf. Young humpbacks do not stop growing until they are ten years old.</p></div>')
    return "".join(h)

def words_js():
    d = {}
    for k, (w, pos, gloss, fam, tier) in WORDS.items():
        d[k] = {"word": w, "pos": pos, "gloss": gloss, "family": fam, "tier": tier,
                "example": EXAMPLES.get(k, "")}
    return json.dumps(d, ensure_ascii=False)

def data_js():
    return json.dumps({
        "vocMeaning": VOC_MEANING, "vocFill": VOC_FILL, "vocBank": VOC_BANK,
        "vocMatch": VOC_MATCH, "chunks": CHUNKS, "readQ": READ_Q,
        "numbers": NUMBERS, "selfQ": SELF_Q, "patterns": PATTERNS,
        "skillQ": SKILL_Q, "skillTimed": SKILL_TIMED, "core": CORE,
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#eef6ff;color:#263238}
header{background:linear-gradient(135deg,#74c0fc,#a5d8ff 55%,#ffe8cc);color:#123a5c;padding:16px 16px 12px;text-align:center}
.brand{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:17px}
.brand img{width:72px;height:72px;object-fit:contain}
header h1{margin:4px 0 0;font-size:25px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #1971c2;background:#e7f5ff;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#1971c2;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.subhead{color:#1971c2;margin:20px 4px 4px;font-size:20px}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#1971c2;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#1971c2;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#d0ebff}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px;font-size:16px;line-height:1.6}
.opt{display:block;width:100%;text-align:left;background:#f1f8ff;border:2px solid #a5d8ff;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#2b8a3e}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.wordgrid{grid-template-columns:1fr}}
.wcard{background:#fff;border:2px solid #a5d8ff;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#1971c2;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.speak:disabled{opacity:.5}
.chip{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}
.chip.used{opacity:.35}.chip.sel{background:#4dabf7;color:#fff}
.built{min-height:44px;background:#f1f8ff;border:2px dashed #a5d8ff;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.numrow{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.numrow svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#f1f8ff;border:2px solid #a5d8ff;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#2b8a3e}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#263238;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
.pron{background:#ffe066;border-radius:4px;padding:0 4px;font-weight:800}
.finish{text-align:center}.finish img{width:80px;height:80px;object-fit:contain}
footer{text-align:center;padding:22px 16px 30px;color:#123a5c}
footer img{width:72px;height:72px;object-fit:contain}
"""

JS = r"""
const WORDS=__WORDS__;
const DATA=__DATA__;
const AUDIO="assets/audio/";
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t;}return a;}
let cur=null;
function play(id,el){ if(cur){cur.pause();} cur=new Audio(AUDIO+id+".mp3"); cur.play().catch(()=>{});
 document.querySelectorAll(".sent.playing").forEach(s=>s.classList.remove("playing"));
 if(el&&el.classList.contains("sent")){el.classList.add("playing"); cur.onended=()=>el.classList.remove("playing");} }
let stars=JSON.parse(localStorage.getItem("re2u2a_stars")||"{}");
function star(id){ if(!stars[id]){stars[id]=1; localStorage.setItem("re2u2a_stars",JSON.stringify(stars)); updStars();} }
function updStars(){ document.getElementById("starnum").textContent=Object.keys(stars).length; }
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{
 document.querySelectorAll("nav button").forEach(x=>x.classList.remove("on")); b.classList.add("on");
 document.querySelectorAll("section.mode").forEach(s=>s.classList.remove("on"));
 document.getElementById("m-"+b.dataset.mode).classList.add("on"); window.scrollTo(0,0); });
document.querySelectorAll("[data-audio]").forEach(el=>el.addEventListener("click",e=>{ if(e.target.classList.contains("w"))return; play(el.dataset.audio,el); }));
document.querySelectorAll("button.w").forEach(b=>b.onclick=e=>{ e.stopPropagation(); showWord(b.dataset.w); });
function showWord(k){ const w=WORDS[k]; if(!w)return; play("w_"+k);
 document.getElementById("popbody").innerHTML="<b>"+w.word+"</b> <span>"+w.pos+"</span><br>"+w.gloss+"<br><small>"+w.family+"</small>"+(w.example?"<br><i>"+w.example+"</i>":"")+'<br><button class="speak" onclick="play(\'w_'+k+'\')">🔊 再听一遍</button>';
 document.getElementById("popup").style.display="block"; }
function mcq(container, items, prefix){ items.forEach((it,i)=>{ const d=document.createElement("div"); d.className="card";
 d.innerHTML="<div class='check-q'>"+(i+1)+". "+it.q+"</div>"; const fb=document.createElement("div"); fb.className="fb"; let tried=false;
 shuffle(it.opts).forEach(o=>{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
  b.onclick=()=>{ if(o===it.ans){ b.classList.add("right"); fb.textContent="✅ 答对了！"; if(!tried)star(prefix+i); play("fb_yes"); }
   else{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再想想，回课文找找线索。"; play("fb_try"); } };
  d.appendChild(b); }); d.appendChild(fb); container.appendChild(d); }); }
// paragraph main idea checks: shuffle static option buttons at render time
document.querySelectorAll(".check").forEach(c=>{ const wrap=c.querySelector(".opts");
 shuffle(Array.from(wrap.children)).forEach(b=>wrap.appendChild(b));
 let tried=false; const fb=c.querySelector(".fb");
 c.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{ if(b.dataset.ans==="1"){ b.classList.add("right"); fb.textContent="✅ 对！这就是本段大意。"; if(!tried)star("mi-"+c.dataset.para); play("fb_yes"); }
  else{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再读读第一句和最后一句。"; play("fb_try"); } }); });
// vocab cards (20 core words)
const wg=document.getElementById("wordgrid");
DATA.core.forEach(k=>{ const w=WORDS[k]; const d=document.createElement("div"); d.className="wcard";
 d.innerHTML="<b>"+w.word+"</b> <span class='pos'>"+w.pos+"</span><div class='gloss'>"+w.gloss+"</div><div class='fam'>"+w.family+"</div><div class='ex'>"+w.example+"</div>";
 const b1=document.createElement("button"); b1.className="speak"; b1.textContent="🔊 单词"; b1.onclick=()=>play("w_"+k);
 const b2=document.createElement("button"); b2.className="speak"; b2.textContent="🔊 例句"; b2.onclick=()=>play("x_"+k);
 d.appendChild(b1); d.appendChild(document.createTextNode(" ")); d.appendChild(b2); wg.appendChild(d); });
mcq(document.getElementById("vocmeaning"), DATA.vocMeaning.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "vm");
(function(){ const c=document.getElementById("vocfill");
 DATA.vocFill.forEach((v,i)=>{ const d=document.createElement("div"); d.className="card"; d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>";
  const fb=document.createElement("div"); fb.className="fb"; let tried=false;
  shuffle(DATA.vocBank).forEach(o=>{ const b=document.createElement("button"); b.className="chip"; b.textContent=o;
   b.onclick=()=>{ if(o===v[1]){ b.classList.add("sel"); fb.textContent="✅ 答对了！"; if(!tried)star("vf"+i); play("fb_yes"); } else{ b.classList.add("used"); tried=true; fb.textContent="❌ 不对，再试一个。"; play("fb_try"); } };
   d.appendChild(b); }); d.appendChild(fb); c.appendChild(d); }); })();
(function(){ const c=document.getElementById("vocmatch"); let sel=null, done=0;
 const words=shuffle(DATA.vocMatch.map(m=>m[0]));
 const defs=shuffle(DATA.vocMatch.map(m=>m[1]));
 const wwrap=document.createElement("div"); wwrap.id="matchwords"; c.appendChild(wwrap);
 words.forEach(wd=>{ const row=document.createElement("div"); row.className="matchrow";
  const bw=document.createElement("button"); bw.className="opt"; bw.textContent=wd;
  bw.onclick=()=>{ sel=wd; wwrap.querySelectorAll(".opt").forEach(x=>x.style.outline=""); bw.style.outline="3px solid #4dabf7"; };
  row.appendChild(bw); wwrap.appendChild(row); });
 const dwrap=document.createElement("div"); dwrap.id="matchdefs"; c.appendChild(dwrap);
 defs.forEach(df=>{ const b=document.createElement("button"); b.className="opt"; b.textContent=df;
  b.onclick=()=>{ const m=DATA.vocMatch.find(x=>x[1]===df);
   if(sel&&m[0]===sel){ b.classList.add("right"); done++; star("match-"+sel); play("fb_yes"); if(done===DATA.vocMatch.length)play("fb_done"); }
   else{ b.classList.add("wrong"); play("fb_try"); setTimeout(()=>b.classList.remove("wrong"),800); } };
  dwrap.appendChild(b); }); })();
// chunks
(function(){ const c=document.getElementById("chunks");
 DATA.chunks.forEach((ch,i)=>{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>句子 "+(i+1)+"</div><p>"+ch[1].map(x=>"<span class='chip'>"+x+"</span>").join(" ")+"</p><p class='hint'>"+ch[2]+"</p><div class='check-q'>现在把语块按正确顺序点回来：</div>";
  const built=document.createElement("div"); built.className="built"; d.appendChild(built);
  const pool=document.createElement("div"); pool.className="pool"; d.appendChild(pool);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb);
  let pos=0, tried=false;
  shuffle(ch[1]).forEach(x=>{ const b=document.createElement("button"); b.className="chip"; b.textContent=x;
   b.onclick=()=>{ if(x===ch[1][pos]){ b.classList.add("used"); b.disabled=true; built.textContent+=(pos?" ":"")+x; pos++;
     if(pos===ch[1].length){ fb.textContent="✅ 拼对了！点句子听一遍。"; if(!tried)star("ch"+i); play("s_"+ch[0]); } }
    else{ tried=true; fb.textContent="❌ 顺序不对，想想谁先谁后。"; play("fb_try"); } };
   pool.appendChild(b); });
  const bp=document.createElement("button"); bp.className="speak"; bp.textContent="🔊 听整句"; bp.onclick=()=>play("s_"+ch[0]); d.appendChild(bp);
  c.appendChild(d); }); })();
mcq(document.getElementById("readq"), DATA.readQ.map(v=>({q:"["+v[0]+"] "+v[1],opts:v[2],ans:v[3]})), "rq");
// number detective
(function(){ const c=document.getElementById("numbers"); const opts=DATA.numbers.map(s=>s[1]);
 DATA.numbers.forEach((s,i)=>{ const d=document.createElement("div"); d.className="numrow";
  d.innerHTML=document.getElementById("icon-"+s[2]).innerHTML+"<div><b>"+s[0]+"</b><div class='grams'></div><div class='fb'></div></div>";
  const g=d.querySelector(".grams"), fb=d.querySelector(".fb"); let tried=false;
  shuffle(opts).forEach(gr=>{ const b=document.createElement("button"); b.textContent=gr;
   b.onclick=()=>{ if(gr===s[1]){ b.classList.add("right"); fb.textContent="✅ "+s[1]+"！"; if(!tried)star("nm"+i); play("fb_yes"); }
    else{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 不对，再猜。"; play("fb_try"); } };
   g.appendChild(b); }); c.appendChild(d); });
 const rc=document.getElementById("numrank"); const order=DATA.numbers.slice().sort((a,b)=>a[1]-b[1]).map(s=>s[0]); let pos=0, rtried=false;
 shuffle(DATA.numbers).forEach(s=>{ const b=document.createElement("button"); b.className="chip"; b.textContent=s[0];
  b.onclick=()=>{ if(s[0]===order[pos]){ b.classList.add("used"); b.disabled=true; pos++;
    if(pos===order.length){ document.getElementById("rankfb").textContent="✅ 排序全对！2 最小，30 最大。"; if(!rtried)star("rank"); play("fb_done"); } }
   else{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); } };
  rc.appendChild(b); }); })();
// pronoun reference skill
function pronHtml(s){ return s.replace(/\*\*(.+?)\*\*/g,'<span class="pron">$1</span>'); }
mcq(document.getElementById("skillq"), DATA.skillQ.map(v=>({q:pronHtml(v[0])+"<br>"+v[1],opts:v[2],ans:v[3]})), "sk");
// timed pronoun challenge: sentence shown, then hidden, choose referent
(function(){ const c=document.getElementById("skilltimed");
 DATA.skillTimed.forEach((v,i)=>{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>挑战 "+(i+1)+"</div>";
  const body=document.createElement("div"); body.className="ptext"; body.style.display="none"; body.innerHTML=pronHtml(v[0]); d.appendChild(body);
  const q=document.createElement("div"); q.className="check-q"; q.textContent=v[1]; q.style.display="none"; d.appendChild(q);
  const start=document.createElement("button"); start.className="speak"; start.textContent="▶ 开始（看 8 秒）"; d.appendChild(start);
  const opts=document.createElement("div"); opts.className="timed-opts"; opts.style.display="none"; d.appendChild(opts);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb); let tried=false;
  shuffle(v[2]).forEach(o=>{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{ if(o===v[3]){ b.classList.add("right"); fb.textContent="✅ 找对了！代词指的就是它。"; if(!tried)star("skt"+i); play("fb_yes"); body.style.display="block"; }
    else{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 往前找：这个代词代替了前面哪个名词？"; play("fb_try"); } };
   opts.appendChild(b); });
  let iv=null;
  function reveal(){ if(iv)clearInterval(iv); body.style.display="none"; q.style.display="block"; opts.style.display="block"; start.textContent="时间到！选指代对象："; start.disabled=true; }
  start.onclick=()=>{ body.style.display="block"; start.textContent="我看完了，开始选"; let t=8;
   iv=setInterval(()=>{ t--; if(t<=0)reveal(); else start.textContent="我看完了，开始选（"+t+"）"; },1000);
   start.onclick=reveal; };
  c.appendChild(d); }); })();
// tiers + patterns
(function(){ const t=document.getElementById("tiers"); const names={1:"⭐ 必须掌握",2:"🔥 高频",3:"👀 先认识"};
 [1,2,3].forEach(lv=>{ const h=document.createElement("h3"); h.textContent=names[lv]; t.appendChild(h);
  const ul=document.createElement("ul");
  Object.keys(WORDS).filter(k=>WORDS[k].tier===lv).forEach(k=>{ const li=document.createElement("li");
   li.innerHTML="<b>"+WORDS[k].word+"</b> "+WORDS[k].pos+" "+WORDS[k].gloss; ul.appendChild(li); });
  t.appendChild(ul); });
 const pc=document.getElementById("patterns");
 DATA.patterns.forEach(p=>{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<b>"+p[0]+"</b> — "+p[1]+"<br><i>"+p[2]+"</i>"; pc.appendChild(d); }); })();
// self check (options shuffled; judged by text)
(function(){ const c=document.getElementById("selfq"); let score=0, answered=0;
 DATA.selfQ.forEach((v,i)=>{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>"; const fb=document.createElement("div"); fb.className="fb"; let done=false;
  shuffle(v[1]).forEach(o=>{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{ if(done)return; done=true; answered++;
    if(o===v[2]){ b.classList.add("right"); score++; star("self"+i); fb.textContent="✅"; play("fb_yes"); }
    else{ b.classList.add("wrong"); fb.textContent="❌ 正确答案："+v[2]; play("fb_try"); }
    if(answered===DATA.selfQ.length){ document.getElementById("selfscore").textContent="自查得分："+score+" / "+DATA.selfQ.length+(score>=10?" 🎉 学精学透！":score>=7?" 👍 再复习错题。":" 💪 回到课文精读再练一遍。"); play("fb_done"); } };
   d.appendChild(b); }); d.appendChild(fb); c.appendChild(d); }); })();
document.getElementById("startotal").textContent=70;
updStars();
"""

def build():
    verify()
    icons_html = "".join(f'<span style="display:none" id="icon-{k}">{v}</span>' for k, v in ICONS.items())
    js = JS.replace("__WORDS__", words_js()).replace("__DATA__", data_js())
    html = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer 2 · Unit 2A — Song of the Humpback</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
<h1>🐋 Song of the Humpback</h1><p>Reading Explorer 2 · Unit 2A · Call of the Wild</p>
<div class="stars">⭐ <span id="starnum">0</span> / <span id="startotal">70</span></div></header>
<nav>
<button data-mode="read" class="on">课文精读</button><button data-mode="vocab">词汇工坊</button>
<button data-mode="chunk">拆句训练</button><button data-mode="comp">阅读理解</button>
<button data-mode="skill">技能攻略</button><button data-mode="self">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read">
<div class="card"><p class="big">点句子听朗读，点黄色生词看意思听发音。每段有「整段跟读」，跟着读一遍！</p>
<button class="speak" data-audio="title">🔊 听标题</button></div>
__PASSAGE__
</section>
<section class="mode" id="m-vocab">
<div class="card"><h2>生词卡片</h2><p class="hint">点 🔊 听发音，点例句听整句。</p><div class="wordgrid" id="wordgrid"></div></div>
<div class="card"><h2>练习 1：选词填空（看句子选意思）</h2><div id="vocmeaning"></div></div>
<div class="card"><h2>练习 2：词库填空</h2><div id="vocfill"></div></div>
<div class="card"><h2>练习 3：配对（词 ↔ 英文解释）</h2><p class="hint">先点一个词，再点它的英文解释。</p><div id="vocmatch"></div></div>
</section>
<section class="mode" id="m-chunk">
<div class="card"><h2>拆句训练</h2><p class="big">长句子拆开看就不难了。先看拆解，再把语块按顺序点回来。</p><div id="chunks"></div></div>
</section>
<section class="mode" id="m-comp">
<div class="card"><h2>阅读理解</h2><div id="readq"></div></div>
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2><p class="hint">先猜一猜，再点数字。答对后做排序挑战。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：代词指代（Understanding Pronoun Reference）</h2>
<p class="big">代词（<b>it, they, he, him, its, one</b> 等）会<b>代替前面出现过的名词</b>，避免重复。读的时候问自己：这个代词指的到底是谁/什么？往前找最近的、意思对得上的名词。</p>
<p class="big">例：<i>The whale then swam under the boat. <span class="pron">It</span> pointed <span class="pron">its</span> head down…</i> —— It 和 its 都指前一句的 <b>the whale</b>。</p>
<p class="big">再如：<i>…you might even hear <span class="pron">one</span> singing.</i> —— one 指 <b>a humpback whale</b>（一只座头鲸）。</p></div>
<div class="card"><h2>练习 1：代词指谁？</h2><div id="skillq"></div></div>
<div class="card"><h2>练习 2：限时挑战</h2><p class="hint">点开始看句子（黄色是代词），8 秒后句子消失，选它指代的对象。也可以点「我看完了」提前选。</p><div id="skilltimed"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（12 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div>
<div class="finish"><img src="assets/mascot.png" alt="LumiStone mascot">
<p><b>LumiStone语言学苑出品</b></p><p>语言之中，遇见文化根脉 / Where Language Meets Heritage</p></div></div>
</section>
</main>
<footer><img src="assets/mascot.png" alt="LumiStone mascot">
<p><b>LumiStone语言学苑出品</b></p><p>语言之中，遇见文化根脉 / Where Language Meets Heritage</p></footer>
__ICONS__
<div id="popup"><button class="x" onclick="document.getElementById('popup').style.display='none'">✕</button><div id="popbody"></div></div>
<noscript><p style="padding:16px">课文在「课文精读」页可直接阅读；练习需要开启 JavaScript。</p></noscript>
<script>__JS__</script></body></html>"""
    html = (html.replace("__CSS__", CSS).replace("__PASSAGE__", passage_html())
                .replace("__ICONS__", icons_html).replace("__JS__", js))
    open(os.path.join(APP, "index.html"), "w").write(html)
    print("built index.html", len(html))

if __name__ == "__main__":
    build()
