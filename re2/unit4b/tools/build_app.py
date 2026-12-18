# -*- coding: utf-8 -*-
"""Build RE2 Unit 4B app index.html; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 4 Traditions and Rituals,
Reading B "The Changing Face of Kung Fu". Passage text is a multi-source
reconstruction (see source_notes.md), NOT claimed verbatim.
Shuffle: Fisher-Yates at render time for EVERY choice item; answer judged by
option identity/text, never stored position. Stored order also varied."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4b")

PASSAGE = {
 "A": [
  "According to legend, in the fifth century, an Indian master taught some monks at the Shaolin Temple a series of exercises, or forms, inspired by the movements of animals.",
  "These forms became the basis for the style of fighting known as kung fu.",
  "Over 16 centuries, the monks have used kung fu for self-defense and in war.",
  "With it, they have won many battles against their enemies.",
 ],
 "B": [
  "In Dengfeng today, ten kilometers (six miles) from the Shaolin Temple, there are over 60 martial arts schools with more than 50,000 students.",
  "They come to the schools for a variety of reasons.",
  "Some hope to become movie stars.",
  "Others come to learn skills that will ensure good jobs in the military or police force.",
  "A few are sent by their parents to learn self-control and hard work.",
 ],
 "C": [
  "Master Hu Zhengsheng teaches at a small school in Dengfeng.",
  "Recently, he was offered an important role in a kung fu movie.",
  "It would have been good publicity for his school.",
  "However, he did not accept.",
  "He doesn't agree with how kung fu is often shown in movies.",
  "He feels they show too much violence.",
  "Unlike many large schools, which teach acrobatics and kickboxing, Hu teaches his students traditional kung fu forms.",
  "He teaches them the way his master\u2014a Shaolin legend\u2014taught him.",
  "But attracting new students to this style of kung fu has become a problem.",
  "Hu is afraid his art will soon die out.",
  "He has to remind his students that kung fu was designed for fighting, not to entertain.",
 ],
 "D": [
  "Hu's students sleep in unheated rooms and train outside no matter what the temperature.",
  "They hit trees with their bare hands and take turns sitting on each other's shoulders to build leg strength.",
  "Why such hardship?",
  "To master kung fu, they must learn respect, and how to \u201ceat bitterness,\u201d a Mandarin expression meaning \u201cto endure suffering.\u201d",
 ],
 "E": [
  "Master Hu is in a difficult position.",
  "For old traditions to survive, the young must learn.",
  "Gradually, he has begun offering a few courses in kickboxing and the acrobatic kung fu forms, hoping to attract new students.",
  "Then, maybe, he'll be able to convince them to learn Shaolin kung fu the traditional way.",
 ],
}
HEADINGS = {}
CAPTIONS = []

WORDS = {
 "accept": ("accept", "v.", "接受", "he did not accept 他没有接受；accept an offer 接受提议", 1),
 "basis": ("basis", "n.", "基础；根据", "became the basis for kung fu 成为功夫的基础", 1),
 "convince": ("convince", "v.", "说服", "convince them to learn 说服他们学习", 1),
 "ensure": ("ensure", "v.", "确保；保证", "ensure good jobs 确保好工作", 1),
 "inspire": ("inspire", "v.", "激发；启发", "inspired by the movements of animals 受动物动作启发；inspired 过去分词", 1),
 "publicity": ("publicity", "n.", "宣传；公众关注", "good publicity for his school 对他的学校是很好的宣传", 1),
 "remind": ("remind", "v.", "提醒", "remind his students that... 提醒学生……", 1),
 "respect": ("respect", "n./v.", "尊重", "they must learn respect 他们必须学会尊重", 1),
 "series": ("series", "n.", "一系列；一连串", "a series of exercises 一系列练习", 1),
 "violence": ("violence", "n.", "暴力", "show too much violence 展现太多暴力", 1),
 "legend": ("legend", "n.", "传说；传奇人物", "According to legend 据传说；a Shaolin legend 少林传奇人物", 2),
 "monk": ("monk", "n.", "僧人；和尚", "taught some monks 教一些僧人；monks 复数", 2),
 "martial": ("martial", "adj.", "武术的", "martial arts schools 武术学校；martial arts 武术", 2),
 "acrobatics": ("acrobatics", "n.", "杂技（动作）", "teach acrobatics and kickboxing 教杂技和踢拳；acrobatic adj. 杂技的", 2),
 "kickboxing": ("kickboxing", "n.", "踢拳", "courses in kickboxing 踢拳课程", 2),
 "hardship": ("hardship", "n.", "艰苦；苦难", "Why such hardship? 为什么要吃这样的苦？", 2),
 "endure": ("endure", "v.", "忍受", "to endure suffering 忍受痛苦", 2),
 "suffering": ("suffering", "n.", "痛苦", "endure suffering 忍受痛苦", 2),
 "entertain": ("entertain", "v.", "娱乐；使快乐", "not to entertain 不是为了娱乐", 2),
 "traditional": ("traditional", "adj.", "传统的", "traditional kung fu forms 传统功夫套路；tradition n. 传统", 2),
 "century": ("century", "n.", "世纪", "in the fifth century 在五世纪；16 centuries 16 个世纪", 3),
 "exercise": ("exercise", "n.", "练习；锻炼", "a series of exercises 一系列练习", 3),
 "movement": ("movement", "n.", "动作；运动", "the movements of animals 动物的动作", 3),
 "style": ("style", "n.", "风格；流派", "the style of fighting 格斗流派", 3),
 "defense": ("defense", "n.", "防御", "self-defense 自卫", 3),
 "battle": ("battle", "n.", "战役；战斗", "won many battles 赢得许多战役", 3),
 "enemy": ("enemy", "n.", "敌人", "battles against their enemies 与敌人的战斗；enemies 复数", 3),
 "kilometer": ("kilometer", "n.", "千米；公里", "ten kilometers 十公里", 3),
 "variety": ("variety", "n.", "多种多样", "a variety of reasons 各种原因", 3),
 "reason": ("reason", "n.", "原因；理由", "for a variety of reasons 出于各种原因", 3),
 "skill": ("skill", "n.", "技能", "learn skills 学习技能", 3),
 "military": ("military", "n.", "军队", "jobs in the military 军队里的工作", 3),
 "police": ("police", "n.", "警察；警方", "police force 警队", 3),
 "recently": ("recently", "adv.", "最近", "Recently, he was offered a role. 最近有人请他演一个角色。", 3),
 "offer": ("offer", "v.", "提供；提议", "was offered an important role 被邀请演重要角色；offered 过去分词", 3),
 "role": ("role", "n.", "角色", "an important role in a kung fu movie 功夫电影里的重要角色", 3),
 "agree": ("agree", "v.", "同意；赞同", "doesn't agree with... 不同意……", 3),
 "master": ("master", "n.", "大师；师父", "Master Hu 胡师父；his master 他的师父", 3),
 "afraid": ("afraid", "adj.", "担心的；害怕的", "is afraid his art will die out 担心他的技艺会消亡", 3),
 "attract": ("attract", "v.", "吸引", "attracting new students 吸引新学生；attracting 现在分词", 3),
 "unheated": ("unheated", "adj.", "没有暖气的", "sleep in unheated rooms 睡在没暖气的房间里", 3),
 "temperature": ("temperature", "n.", "温度；气温", "no matter what the temperature 无论气温如何", 3),
 "bare": ("bare", "adj.", "光着的；裸露的", "hit trees with their bare hands 赤手打树", 3),
 "shoulder": ("shoulder", "n.", "肩膀", "sitting on each other's shoulders 轮流坐在彼此肩上", 3),
 "strength": ("strength", "n.", "力量", "build leg strength 增强腿部力量", 3),
 "expression": ("expression", "n.", "表达；说法", "a Mandarin expression 一个中文说法", 3),
 "position": ("position", "n.", "处境；位置", "in a difficult position 处境艰难", 3),
 "survive": ("survive", "v.", "存续；延续", "For old traditions to survive 为了让老传统延续下去", 3),
 "gradually": ("gradually", "adv.", "逐渐地", "Gradually, he has begun offering courses. 他逐渐开始开设课程。", 3),
 "course": ("course", "n.", "课程", "offering a few courses 开设几门课程；courses 复数", 3),
}
SURFACE = {
 "legend": "legend", "century": "century", "master": "master", "monks": "monk",
 "series": "series", "exercises": "exercise", "inspired": "inspire",
 "movements": "movement", "basis": "basis", "style": "style",
 "centuries": "century", "self-defense": "defense", "battles": "battle",
 "enemies": "enemy", "kilometers": "kilometer", "martial": "martial",
 "variety": "variety", "reasons": "reason", "skills": "skill",
 "ensure": "ensure", "military": "military", "police": "police",
 "recently": "recently", "offered": "offer", "role": "role",
 "publicity": "publicity", "accept": "accept", "agree": "agree",
 "violence": "violence", "acrobatics": "acrobatics", "kickboxing": "kickboxing",
 "traditional": "traditional", "attracting": "attract", "afraid": "afraid",
 "remind": "remind", "entertain": "entertain", "unheated": "unheated",
 "temperature": "temperature", "bare": "bare", "shoulders": "shoulder",
 "strength": "strength", "hardship": "hardship", "respect": "respect",
 "expression": "expression", "endure": "endure", "suffering": "suffering",
 "position": "position", "survive": "survive", "gradually": "gradually",
 "courses": "course", "convince": "convince",
}
CORE = ["accept", "basis", "convince", "ensure", "inspire", "publicity", "remind",
        "respect", "series", "violence", "legend", "monk", "martial", "acrobatics",
        "kickboxing", "hardship", "endure", "suffering", "entertain", "traditional"]
EXAMPLES = {
 "accept": "She accepted the invitation to the party.",
 "basis": "Trust is the basis of a good friendship.",
 "convince": "I tried to convince him to study harder.",
 "ensure": "Please ensure the door is locked.",
 "inspire": "Her story inspired many young students.",
 "publicity": "The new school got a lot of publicity.",
 "remind": "Remind me to call Mom tonight.",
 "respect": "Students should respect their teachers.",
 "series": "We watched a series of short videos.",
 "violence": "There is too much violence in that movie.",
 "legend": "According to legend, a dragon lived in the lake.",
 "monk": "The monks train early every morning.",
 "martial": "He learns martial arts after school.",
 "acrobatics": "The show includes amazing acrobatics.",
 "kickboxing": "She takes kickboxing classes on weekends.",
 "hardship": "Hardship can make people stronger.",
 "endure": "Athletes must endure hard training.",
 "suffering": "The medicine ended his suffering.",
 "entertain": "Music can entertain people of all ages.",
 "traditional": "We eat traditional food at the festival.",
}

MAIN_IDEAS = {
 "A": (["The monks lost many battles against their enemies.", "Kung fu began at the Shaolin Temple, inspired by animal movements, and monks used it for centuries.", "An Indian master opened 60 schools in Dengfeng."], "Kung fu began at the Shaolin Temple, inspired by animal movements, and monks used it for centuries."),
 "B": (["Students come to Dengfeng's many martial arts schools for different reasons.", "All the students want to become movie stars.", "The schools are inside the Shaolin Temple."], "Students come to Dengfeng's many martial arts schools for different reasons."),
 "C": (["Hu accepted a movie role for publicity.", "Large schools teach only traditional forms.", "Master Hu refuses movie fame and worries traditional kung fu may die out."], "Master Hu refuses movie fame and worries traditional kung fu may die out."),
 "D": (["Hu's students endure hardship to learn respect and to \u201ceat bitterness.\u201d", "The students sleep in warm, comfortable rooms.", "Training at Hu's school is easy and relaxing."], "Hu's students endure hardship to learn respect and to \u201ceat bitterness.\u201d"),
 "E": (["Hu has stopped teaching kung fu.", "To save the tradition, Hu offers some popular courses, hoping students will then learn traditional kung fu.", "Young people do not need to learn old traditions."], "To save the tradition, Hu offers some popular courses, hoping students will then learn traditional kung fu."),
}

VOC_MEANING = [
 ("These forms became the ___ for the style of fighting known as kung fu.", ["basis", "series", "publicity"], "basis", "became the basis for the style of fighting"),
 ("The master taught the monks a ___ of exercises.", ["violence", "series", "respect"], "series", "a series of exercises"),
 ("Others learn skills that will ___ good jobs.", ["remind", "ensure", "accept"], "ensure", "skills that will ensure good jobs"),
 ("It would have been good ___ for his school.", ["publicity", "hardship", "basis"], "publicity", "good publicity for his school"),
 ("He was offered a movie role. However, he did not ___.", ["convince", "accept", "inspire"], "accept", "However, he did not accept"),
 ("He feels movies show too much ___.", ["respect", "violence", "publicity"], "violence", "they show too much violence"),
 ("The forms were ___ by the movements of animals.", ["reminded", "accepted", "inspired"], "inspired", "inspired by the movements of animals"),
 ("To master kung fu, they must learn ___.", ["violence", "respect", "publicity"], "respect", "they must learn respect"),
]
VOC_BANK = ["remind", "convince", "legend", "monks", "martial", "hardship", "endure", "entertain"]
VOC_FILL = [
 ("He has to ___ his students that kung fu was designed for fighting.", "remind"),
 ("Maybe he'll be able to ___ them to learn Shaolin kung fu.", "convince"),
 ("According to ___, an Indian master taught some monks.", "legend"),
 ("An Indian master taught some ___ at the Shaolin Temple.", "monks"),
 ("There are over 60 ___ arts schools in Dengfeng.", "martial"),
 ("Why such ___?", "hardship"),
 ("\u201cEat bitterness\u201d means to ___ suffering.", "endure"),
 ("Kung fu was designed for fighting, not to ___.", "entertain"),
]
VOC_MATCH = [
 ("basis", "the foundation something is built on"),
 ("convince", "to make someone agree to do something"),
 ("ensure", "to make certain something happens"),
 ("publicity", "attention from the public"),
 ("violence", "actions that hurt people"),
 ("hardship", "difficult conditions in life"),
]
CHUNKS = [
 ("a1", ["According to legend,", "in the fifth century,", "an Indian master taught some monks at the Shaolin Temple", "a series of exercises, or forms,", "inspired by the movements of animals."],
  "according to legend = 据传说；inspired by… = 受……启发，修饰 forms = 受动物动作启发的套路。"),
 ("b4", ["Others come to learn skills", "that will ensure good jobs", "in the military or police force."],
  "that will ensure good jobs 修饰 skills = 能确保好工作的技能；military or police force = 军队或警队。"),
 ("c7", ["Unlike many large schools,", "which teach acrobatics and kickboxing,", "Hu teaches his students", "traditional kung fu forms."],
  "unlike = 与……不同；which teach… 修饰 large schools，先说别人，再说 Hu 的不同。"),
 ("c8", ["He teaches them the way", "his master\u2014a Shaolin legend\u2014", "taught him."],
  "the way his master taught him = 他师父教他的那种方式；破折号中间补充说明师父是少林传奇人物。"),
 ("d2", ["They hit trees with their bare hands", "and take turns sitting on each other's shoulders", "to build leg strength."],
  "take turns doing = 轮流做；to build leg strength = 为了增强腿部力量（目的）。"),
 ("d4", ["To master kung fu,", "they must learn respect,", "and how to \u201ceat bitterness,\u201d", "a Mandarin expression meaning \u201cto endure suffering.\u201d"],
  "learn how to do = 学会如何做；meaning… 解释 eat bitterness = 忍受痛苦。"),
 ("e3", ["Gradually, he has begun offering a few courses", "in kickboxing and the acrobatic kung fu forms,", "hoping to attract new students."],
  "begin offering = 开始开设；hoping to attract… = 希望吸引……（伴随目的）。"),
 ("e4", ["Then, maybe,", "he'll be able to convince them", "to learn Shaolin kung fu the traditional way."],
  "be able to = 能够；convince sb. to do = 说服某人做某事；the traditional way = 用传统方式。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How to become a movie star.", "How kung fu is changing, and one master's fight to keep the tradition alive.", "The history of the city of Dengfeng."],
  "How kung fu is changing, and one master's fight to keep the tradition alive.", None),
 ("DETAIL 细节", "According to legend, who taught the monks at the Shaolin Temple?",
  ["Master Hu Zhengsheng.", "A movie star.", "An Indian master."],
  "An Indian master.", "an Indian master taught some monks at the Shaolin Temple"),
 ("SCANNING 扫描", "How far is Dengfeng from the Shaolin Temple?",
  ["Ten kilometers (six miles).", "Sixty kilometers.", "Sixteen kilometers."],
  "Ten kilometers (six miles).", "ten kilometers (six miles) from the Shaolin Temple"),
 ("DETAIL 细节", "Why are a few students sent by their parents?",
  ["To become movie stars.", "To learn self-control and hard work.", "To get jobs in the police force."],
  "To learn self-control and hard work.", "sent by their parents to learn self-control and hard work"),
 ("DETAIL 细节", "Why did Master Hu refuse the movie role?",
  ["He feels movies show too much violence.", "The role was too small.", "His school was too busy."],
  "He feels movies show too much violence.", "He feels they show too much violence"),
 ("VOCAB 词义", 'In paragraph C, "die out" is closest in meaning to ___.',
  ["move to another town", "disappear forever", "become more popular"], "disappear forever", "his art will soon die out"),
 ("INFERENCE 推理", "Why has Hu begun offering kickboxing courses?",
  ["He likes kickboxing more than kung fu.", "His master told him to.", "To attract new students, then convince them to learn the traditional way."],
  "To attract new students, then convince them to learn the traditional way.", "hoping to attract new students"),
 ("DETAIL 细节", "What do Hu's students do to build leg strength?",
  ["They hit trees with their bare hands.", "They sit on each other's shoulders.", "They sleep in unheated rooms."],
  "They sit on each other's shoulders.", "sitting on each other's shoulders to build leg strength"),
]
NUMBERS = [
 ("Century of the legend (the fifth = ___)", 5, "calendar"),
 ("Miles from Dengfeng to the Shaolin Temple", 6, "signpost"),
 ("Kilometers from Dengfeng to the Shaolin Temple", 10, "road"),
 ("Centuries monks have used kung fu (over ___)", 16, "temple"),
 ("Martial arts schools in Dengfeng (over ___)", 60, "school"),
 ("Students in Dengfeng schools (more than ___)", 50000, "people"),
]
# Differentiating main ideas and supporting details: newly written items.
SKILL_FACT = [
 ("Which sentence gives the MAIN IDEA of paragraph B?",
  ["There are over 60 martial arts schools in Dengfeng.", "Some students hope to become movie stars.", "Students come to the schools for a variety of reasons."], "Students come to the schools for a variety of reasons.", "They come to the schools for a variety of reasons"),
 ("Which sentence is a SUPPORTING DETAIL in paragraph C?",
  ["He was offered an important role in a kung fu movie.", "Traditional kung fu may soon die out.", "Master Hu is worried about his art."], "He was offered an important role in a kung fu movie.", "he was offered an important role in a kung fu movie"),
 ("Which sentence gives the MAIN IDEA of paragraph D?",
  ["The students hit trees with their bare hands.", "Hard training teaches students respect and how to endure suffering.", "The students sleep in unheated rooms."], "Hard training teaches students respect and how to endure suffering.", "they must learn respect, and how to"),
 ("Which detail supports the idea that students come for different reasons?",
  ["Dengfeng is ten kilometers from the temple.", "Some hope to become movie stars.", "There are more than 50,000 students."], "Some hope to become movie stars.", "Some hope to become movie stars"),
 ("Which sentence gives the MAIN IDEA of paragraph E?",
  ["The new courses are in kickboxing and acrobatic forms.", "Hu compromises to attract students and save the tradition.", "The courses are only a few."], "Hu compromises to attract students and save the tradition.", "hoping to attract new students"),
]
SKILL_SIGNAL = [
 ("A main idea answers which question?",
  ["What is one example in the paragraph?", "What is the whole paragraph mostly about?", "How many students are there?"], "What is the whole paragraph mostly about?", "They come to the schools for a variety of reasons"),
 ("In paragraph B, \u201cSome... Others... A few...\u201d sentences are ___.",
  ["supporting details that give examples", "three different main ideas", "the title of the passage"], "supporting details that give examples", "Some hope to become movie stars"),
 ("Numbers like 60 schools and 50,000 students are usually ___.",
  ["the main idea", "supporting details", "the conclusion"], "supporting details", "over 60 martial arts schools with more than 50,000 students"),
 ("A good way to check a main idea is to ask: ___",
  ["Is it the longest sentence?", "Does it have a number in it?", "Does it cover most sentences in the paragraph?"], "Does it cover most sentences in the paragraph?", "They come to the schools for a variety of reasons"),
]
LISTEN_Q = [
 ("a2", "What did these forms become the basis for?",
  ["Kickboxing.", "The style of fighting known as kung fu.", "Acrobatics."], "The style of fighting known as kung fu."),
 ("b3", "What do some students hope to become?",
  ["Police officers.", "Monks.", "Movie stars."], "Movie stars."),
 ("c6", "What does Master Hu feel movies show too much of?",
  ["Violence.", "Respect.", "Publicity."], "Violence."),
 ("d4", "What does \u201ceat bitterness\u201d mean?",
  ["To eat bitter food.", "To endure suffering.", "To train outside."], "To endure suffering."),
 ("e3", "What courses has Hu begun offering?",
  ["Movie acting courses.", "Kickboxing and acrobatic kung fu forms.", "Traditional forms only."], "Kickboxing and acrobatic kung fu forms."),
]
SELF_Q = [
 ("The kung fu forms were inspired by the movements of ___.", ["animals", "movies", "students"], "animals", "inspired by the movements of animals"),
 ("Dengfeng has over ___ martial arts schools.", ["16", "60", "10"], "60", "over 60 martial arts schools"),
 ("Hu refused the movie role because movies show too much ___.", ["respect", "publicity", "violence"], "violence", "they show too much violence"),
 ("Hu's students hit ___ with their bare hands.", ["trees", "walls", "bags"], "trees", "They hit trees with their bare hands"),
 ("\u201cEat bitterness\u201d means to endure ___.", ["cold weather", "suffering", "hard work"], "suffering", "to endure suffering"),
 ("Hu offers kickboxing courses hoping to ___ new students.", ["remind", "attract", "accept"], "attract", "hoping to attract new students"),
]
PATTERNS = [
 ("according to legend", "据传说", "According to legend, an Indian master taught some monks."),
 ("a series of", "一系列", "a series of exercises, or forms"),
 ("become the basis for", "成为……的基础", "These forms became the basis for kung fu."),
 ("be inspired by", "受……启发", "forms inspired by the movements of animals"),
 ("remind sb. that...", "提醒某人……", "He has to remind his students that kung fu was designed for fighting."),
 ("convince sb. to do", "说服某人做某事", "He'll be able to convince them to learn Shaolin kung fu."),
 ("die out", "逐渐消失；消亡", "Hu is afraid his art will soon die out."),
 ("no matter what", "无论……", "They train outside no matter what the temperature."),
]
STAR_BREAKDOWN = {"main_idea": 5, "voc_meaning": 8, "voc_fill": 8, "voc_match": 6,
                  "chunks": 8, "read_q": 8, "numbers": 6, "number_rank": 1,
                  "skill_fact": 5, "skill_signal": 4, "listen_q": 5, "self_q": 6}

FULL = " ".join(s for p in PASSAGE.values() for s in p)

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_total"]
    assert len(MAIN_IDEAS) == 5 and len(VOC_MEANING) == 8 and len(VOC_FILL) == 8
    assert len(VOC_MATCH) == 6 and len(CHUNKS) == 8 and len(READ_Q) == 8
    assert len(NUMBERS) == 6 and len(SKILL_FACT) == 5 and len(SKILL_SIGNAL) == 4
    assert len(LISTEN_Q) == 5 and len(SELF_Q) == 6
    assert sum(1 for v in WORDS.values() if v[4] == 1) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 2) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 3) == 30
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
    for i, (q, opts, ans, ev) in enumerate(SKILL_FACT):
        ans_check(opts, ans, f"skillfact-{i}"); ev_check(ev, f"skillfact-{i}")
    for i, (q, opts, ans, ev) in enumerate(SKILL_SIGNAL):
        ans_check(opts, ans, f"skillsignal-{i}"); ev_check(ev, f"skillsignal-{i}")
    sent_by_id = {}
    for p, ss in PASSAGE.items():
        for i, s in enumerate(ss): sent_by_id[f"{p.lower()}{i+1}"] = s
    for i, (sid, q, opts, ans) in enumerate(LISTEN_Q):
        ans_check(opts, ans, f"listenq-{i}")
        assert sid in sent_by_id
        rep["scanning_evidence"].append({"where": f"listenq-{i}", "evidence": sent_by_id[sid][:60], "found": True})
    for i, (q, opts, ans, ev) in enumerate(SELF_Q):
        ans_check(opts, ans, f"selfq-{i}"); ev_check(ev, f"selfq-{i}")
    rep["stored_answer_position_counts_mod3"] = {str(i): stored_pos.count(i) for i in range(3)}
    assert stored_pos.count(0) < len(stored_pos) * 0.6, "stored order encodes correct=first"
    for sid, chunks, _ in CHUNKS:
        joined = " ".join(chunks).replace("\u2014 ", "\u2014")
        assert joined == sent_by_id[sid], f"chunks mismatch {sid}: {joined!r} vs {sent_by_id[sid]!r}"
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    vals = sorted(v for _, v, _ in NUMBERS)
    assert vals == [5, 6, 10, 16, 60, 50000], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        assert key in WORDS, (surf, key)
    rep["passage_sentences"] = len(sent_by_id)
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,",
          len(rep["answer_words"]), "answer words, sentences", len(sent_by_id), "stars", rep["star_total"],
          "stored-pos", rep["stored_answer_position_counts_mod3"])
    return rep

ICONS = {
 "calendar": '<svg viewBox="0 0 100 100"><rect x="12" y="16" width="76" height="72" rx="8" fill="#fff" stroke="#b3541e" stroke-width="4"/><path d="M12 36h76" stroke="#b3541e" stroke-width="4"/><path d="M30 8v16M70 8v16" stroke="#b3541e" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="54" r="5" fill="#e08a00"/><circle cx="50" cy="54" r="5" fill="#e08a00"/><circle cx="68" cy="54" r="5" fill="#c0392b"/><circle cx="32" cy="72" r="5" fill="#e08a00"/><circle cx="50" cy="72" r="5" fill="#e08a00"/></svg>',
 "signpost": '<svg viewBox="0 0 100 100"><path d="M48 22v68" stroke="#8a5a2b" stroke-width="7" stroke-linecap="round"/><path d="M20 26h44l10 9-10 9H20z" fill="#f2c14e" stroke="#b3541e" stroke-width="3"/><path d="M80 52H38l-10 9 10 9h42z" fill="#fff" stroke="#b3541e" stroke-width="3"/></svg>',
 "road": '<svg viewBox="0 0 100 100"><path d="M34 92 L46 14h8l12 78z" fill="#5b5b5b"/><path d="M50 84v-10M50 64V54M50 44V34M50 26v-8" stroke="#ffd166" stroke-width="5" stroke-linecap="round"/><path d="M8 92c10-14 16-30 18-48M92 92c-10-14-16-30-18-48" stroke="#7fb069" stroke-width="6" fill="none" stroke-linecap="round"/></svg>',
 "temple": '<svg viewBox="0 0 100 100"><path d="M50 8l6 10H44z" fill="#c0392b"/><path d="M22 34 Q50 20 78 34 L70 42H30z" fill="#b3541e"/><rect x="36" y="42" width="28" height="14" fill="#f2c14e" stroke="#b3541e" stroke-width="3"/><path d="M14 66 Q50 50 86 66 L76 74H24z" fill="#b3541e"/><rect x="30" y="74" width="40" height="16" fill="#fff3d6" stroke="#b3541e" stroke-width="3"/><rect x="45" y="78" width="10" height="12" fill="#8a4a1f"/></svg>',
 "school": '<svg viewBox="0 0 100 100"><path d="M12 40 L50 16 L88 40z" fill="#c0392b"/><rect x="20" y="40" width="60" height="46" fill="#fff3d6" stroke="#b3541e" stroke-width="3"/><rect x="43" y="60" width="14" height="26" fill="#8a4a1f"/><rect x="27" y="50" width="10" height="10" fill="#7fc4e0"/><rect x="63" y="50" width="10" height="10" fill="#7fc4e0"/><circle cx="50" cy="34" r="5" fill="#ffd166" stroke="#b3541e" stroke-width="2"/></svg>',
 "people": '<svg viewBox="0 0 100 100"><circle cx="30" cy="30" r="12" fill="#ffd166" stroke="#b3541e" stroke-width="3"/><circle cx="70" cy="30" r="12" fill="#f2a65a" stroke="#b3541e" stroke-width="3"/><path d="M12 84c2-16 10-24 18-24s16 8 18 24z" fill="#b3541e"/><path d="M52 84c2-16 10-24 18-24s16 8 18 24z" fill="#e08a00"/></svg>',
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
        tag = f"Paragraph {p}"
        h.append(f'<div class="para" id="para-{p}"><div class="para-head"><span class="para-tag">{tag}</span>'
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
             '<li><b>Shaolin Temple</b> 少林寺，位于河南嵩山，功夫的发源地</li>'
             '<li><b>Dengfeng</b> 登封，少林寺附近的城市，有许多武术学校</li>'
             '<li><b>martial arts</b> = fighting skills such as kung fu 武术</li>'
             '<li><b>eat bitterness</b> 吃苦（中文说法：忍受痛苦）</li></ul></div>')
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
        "skillFact": SKILL_FACT, "skillSignal": SKILL_SIGNAL, "listenQ": LISTEN_Q,
        "core": CORE, "passage": PASSAGE,
    }, ensure_ascii=False)


CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fff8ec;color:#33302a}
header{background:linear-gradient(135deg,#f2c49b,#e08a00 55%,#fff3d6);color:#6b3410;padding:16px 16px 12px;text-align:center}
.brand{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:17px}
.brand img{width:72px;height:72px;object-fit:contain}
header h1{margin:4px 0 0;font-size:25px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #b3541e;background:#fff8ec;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#b3541e;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.subhead{color:#8a4a1f;margin:20px 4px 4px;font-size:20px}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#8a4a1f;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#b3541e;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3d6}.sent.playing{background:#ffe3b3}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px;font-size:16px;line-height:1.6}
.opt{display:block;width:100%;text-align:left;background:#fffaf2;border:2px solid #f2c49b;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#2b8a3e}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.wordgrid{grid-template-columns:1fr}}
.wcard{background:#fff;border:2px solid #f2c49b;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#b3541e;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.speak:disabled{opacity:.5}
.chip{display:inline-block;background:#fff8ec;border:2px solid #e08a00;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer;text-align:left}
.chip.used{opacity:.35}.chip.sel{background:#e08a00;color:#fff}
.built{min-height:44px;background:#fffaf2;border:2px dashed #f2c49b;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.tl-item{padding:6px 0;border-bottom:1px dashed #eee;font-size:16px}
.tl-year{display:inline-block;background:#8a4a1f;color:#fff;border-radius:8px;padding:2px 9px;font-weight:700;margin-right:8px;font-size:14px}
.numrow{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.numrow svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#fffaf2;border:2px solid #f2c49b;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#2b8a3e}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#33302a;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
.finish{text-align:center}.finish img{width:80px;height:80px;object-fit:contain}
footer{text-align:center;padding:22px 16px 30px;color:#6b3410}
footer img{width:72px;height:72px;object-fit:contain}
.hero-scene{max-width:420px;margin:10px auto 2px}.hero-scene svg{width:100%;height:auto;display:block;border-radius:18px;box-shadow:0 6px 18px rgba(23,63,82,.18)}
.modecards{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}
.modecard{background:#fff;border:2px solid #f2c49b;border-radius:16px;padding:16px 12px;text-align:left;cursor:pointer;font-size:16px}
.modecard b{display:block;font-size:18px;margin-bottom:4px}.modecard span{color:#8a6a4a;font-size:13px;line-height:1.5}
#diag{background:#fff3cd;color:#7a4a00;text-align:center;padding:8px;font-size:14px}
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
let stars=JSON.parse(localStorage.getItem("re2u4b_stars")||"{}");
function star(id){ if(!stars[id]){stars[id]=1; localStorage.setItem("re2u4b_stars",JSON.stringify(stars)); updStars();} }
function updStars(){ document.getElementById("starnum").textContent=Object.keys(stars).length; }
window.showMode=function(mode,btn){
 document.querySelectorAll("nav button").forEach(x=>x.classList.toggle("on",x.dataset.mode===mode));
 document.querySelectorAll("section.mode").forEach(s=>s.classList.remove("on"));
 document.getElementById("m-"+mode).classList.add("on"); window.scrollTo(0,0); };
window.addEventListener("error",function(e){var d=document.getElementById("diag");
 if(d){d.style.display="block";d.style.background="#ffe3e3";d.textContent="程序出错："+e.message+" 请截图发给老师。";}});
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
  bw.onclick=()=>{ sel=wd; wwrap.querySelectorAll(".opt").forEach(x=>x.style.outline=""); bw.style.outline="3px solid #e08a00"; };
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
    if(pos===order.length){ document.getElementById("rankfb").textContent="✅ 排序全对！5 最小，50,000 最大。"; if(!rtried)star("rank"); play("fb_done"); } }
   else{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); } };
  rc.appendChild(b); }); })();
// main idea vs supporting detail skill (options shuffled; judged by text)
mcq(document.getElementById("skillfact"), DATA.skillFact.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "sf");
mcq(document.getElementById("skillsignal"), DATA.skillSignal.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "ss");

// listening: sequential, options locked until audio ends, Next appears after answering
(function(){ const c=document.getElementById("listenq"); let idx=0;
 function render(){ c.innerHTML=""; if(idx>=DATA.listenQ.length){ c.innerHTML="<p class='big'>🎉 听力题全部完成！</p>"; return; }
  const v=DATA.listenQ[idx]; const d=document.createElement("div");
  d.innerHTML="<div class='check-q'>听力 "+(idx+1)+" / "+DATA.listenQ.length+"："+v[1]+"</div>";
  const bp=document.createElement("button"); bp.className="speak"; bp.textContent="🔊 播放"; d.appendChild(bp);
  const fb=document.createElement("div"); fb.className="fb"; let tried=false, answered=false;
  const optBtns=[];
  shuffle(v[2]).forEach(o=>{ const b=document.createElement("button"); b.className="opt"; b.textContent=o; b.disabled=true;
   b.onclick=()=>{ if(answered)return;
    if(o===v[3]){ answered=true; b.classList.add("right"); fb.textContent="✅ 答对了！"; if(!tried)star("lq"+idx); play("fb_yes"); bn.style.display="inline-block"; }
    else{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再听一遍想想。"; play("fb_try"); } };
   optBtns.push(b); d.appendChild(b); });
  const bn=document.createElement("button"); bn.className="speak"; bn.textContent="下一题 ▶"; bn.style.display="none";
  bn.onclick=()=>{ idx++; render(); };
  bp.onclick=()=>{ optBtns.forEach(b=>b.disabled=true); if(cur)cur.pause();
   cur=new Audio(AUDIO+"s_"+v[0]+".mp3"); cur.onended=()=>{ if(!answered)optBtns.forEach(b=>b.disabled=false); };
   cur.play().catch(()=>{ optBtns.forEach(b=>b.disabled=false); }); };
  d.appendChild(fb); d.appendChild(bn); c.appendChild(d); }
 render(); })();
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
    if(answered===DATA.selfQ.length){ document.getElementById("selfscore").textContent="自查得分："+score+" / "+DATA.selfQ.length+(score>=5?" 🎉 学精学透！":score>=4?" 👍 再复习错题。":" 💪 回到课文精读再练一遍。"); play("fb_done"); } };
   d.appendChild(b); }); d.appendChild(fb); c.appendChild(d); }); })();
document.getElementById("startotal").textContent=70;
updStars();
var _d=document.getElementById("diag");if(_d)_d.style.display="none";
"""


def build():
    verify()
    icons_html = "".join(f'<span style="display:none" id="icon-{k}">{v}</span>' for k, v in ICONS.items())
    js = JS.replace("__WORDS__", words_js()).replace("__DATA__", data_js())
    html = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer 2 · Unit 4B — The Changing Face of Kung Fu</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
<h1>🥋 The Changing Face of Kung Fu</h1><p>Reading Explorer 2 · Unit 4B · Traditions and Rituals</p>
<div class="hero-scene"><svg viewBox="0 0 360 170" role="img" aria-label="Shaolin Temple pagoda among green mountains"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dff2fa"/><stop offset="1" stop-color="#fff3d6"/></linearGradient></defs><rect width="360" height="170" rx="18" fill="url(#sky)"/><circle cx="316" cy="30" r="16" fill="#ffb703"/><circle cx="316" cy="30" r="25" fill="none" stroke="#ffb703" stroke-opacity=".45" stroke-width="5"/><path d="M0 118 L58 52 L104 98 L150 40 L206 104 L252 62 L360 118 L360 170 L0 170Z" fill="#7fb069" opacity=".65"/><path d="M0 140 L76 88 L140 130 L224 84 L360 140 L360 170 L0 170Z" fill="#4e7d4a" opacity=".8"/><g><path d="M180 22l5 9h-10z" fill="#c0392b"/><path d="M148 52 Q180 38 212 52 L202 60H158z" fill="#8a4a1f"/><rect x="164" y="60" width="32" height="16" fill="#f2c14e" stroke="#8a4a1f" stroke-width="2"/><path d="M138 92 Q180 74 222 92 L210 101H150z" fill="#8a4a1f"/><rect x="156" y="101" width="48" height="30" fill="#fff3d6" stroke="#8a4a1f" stroke-width="2"/><rect x="173" y="110" width="14" height="21" fill="#6b3410"/><rect x="162" y="108" width="8" height="9" fill="#7fc4e0"/><rect x="191" y="108" width="8" height="9" fill="#7fc4e0"/></g><g stroke="#2e5b34" stroke-width="4" stroke-linecap="round"><path d="M66 146v-26M52 132l14-10 14 10M54 120l12-9 12 9"/><path d="M298 148v-28M283 133l15-11 15 11M285 120l13-10 13 10"/></g><g><circle cx="104" cy="124" r="7" fill="#f2c49b"/><path d="M104 131v18M104 137l-16 8M104 137l18-6M104 149l-11 14M104 149l13 12" stroke="#e08a00" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M84 112l44 34" stroke="#8a5a2b" stroke-width="4" stroke-linecap="round"/></g><g><circle cx="258" cy="128" r="7" fill="#f2c49b"/><path d="M258 135v16M258 140l-17-4M258 140l16 7M258 151l-12 12M258 151l12 11" stroke="#c0392b" stroke-width="6" stroke-linecap="round" fill="none"/></g></svg></div>
<div class="stars">⭐ <span id="starnum">0</span> / <span id="startotal">70</span></div></header>
<div id="diag">正在加载训练程序…如果长时间停在这里，请截图发给老师。</div>
<nav>
<button data-mode="read" class="on" onclick="showMode('read',this)">课文精读</button><button data-mode="vocab" onclick="showMode('vocab',this)">词汇工坊</button>
<button data-mode="chunk" onclick="showMode('chunk',this)">拆句训练</button><button data-mode="comp" onclick="showMode('comp',this)">阅读理解</button>
<button data-mode="skill" onclick="showMode('skill',this)">技能攻略</button><button data-mode="self" onclick="showMode('self',this)">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read">
<div class="card"><p class="big">点句子听朗读，点黄色生词看意思听发音。每段有「整段跟读」，跟着读一遍！</p>
<button class="speak" data-audio="title">🔊 听标题</button>
<div class="modecards">
<button class="modecard" onclick="showMode('read',this)"><b>📖 课文精读</b><span>整段跟读 + 生词点读 + 每段主旨</span></button>
<button class="modecard" onclick="showMode('vocab',this)"><b>🔤 词汇工坊</b><span>生词卡片 + 选词填空 + 配对</span></button>
<button class="modecard" onclick="showMode('chunk',this)"><b>🧩 拆句训练</b><span>长句拆语块，再拼回来</span></button>
<button class="modecard" onclick="showMode('comp',this)"><b>🔍 阅读理解</b><span>理解题 + 听力题 + 数字侦探</span></button>
<button class="modecard" onclick="showMode('skill',this)"><b>🧭 技能攻略</b><span>区分主旨与支撑细节</span></button>
<button class="modecard" onclick="showMode('self',this)"><b>⭐ 分层自查</b><span>知识点分层 + 终极自查</span></button>
</div></div>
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
<div class="card"><h2>🎧 听力题：先听，再选</h2><p class="hint">点播放听句子，听完才能选答案。答完点「下一题」。</p><div id="listenq"></div></div>
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2><p class="hint">先猜一猜，再点数字。答对后做排序挑战。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：区分主旨与支撑细节（Differentiating Main Ideas and Supporting Details）</h2>
<p class="big">每一段都有一个<b>主旨（main idea）</b>：这一段整体在讲什么。其他句子是<b>支撑细节（supporting details）</b>：例子、数字、具体事实，用来证明或说明主旨。</p>
<p class="big">例：B 段主旨是 <b>They come to the schools for a variety of reasons.</b>（学生们出于各种原因来上学。）后面的 <b>Some hope to become movie stars. Others... A few...</b> 都是细节——一个个具体例子。60 所学校、50,000 名学生这样的<b>数字</b>也几乎总是细节。</p>
<p class="big">判断方法：先问「这一段整体在讲什么？」再检查：这个主旨能不能<b>盖住</b>段里大多数句子？只能盖住一两句的，就是细节，不是主旨。</p></div>
<div class="card"><h2>练习 1：主旨还是细节？</h2><div id="skillfact"></div></div>
<div class="card"><h2>练习 2：怎样区分主旨与细节</h2><div id="skillsignal"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（6 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div>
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
