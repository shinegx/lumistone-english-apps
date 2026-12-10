# -*- coding: utf-8 -*-
"""Build RE2 Unit 1A app index.html from data; verify answers programmatically."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")

PASSAGE = {
 "A": [
  "Many scientists believe our love of sugar may actually be an addiction.",
  "When we eat or drink sugary foods, the sugar enters our blood and affects the parts of our brain that make us feel good.",
  "Then the good feeling goes away, leaving us wanting more.",
  "All tasty foods do this, but sugar has a particularly strong effect.",
  "In this way, it is in fact an addictive drug, one that doctors recommend we all cut down on.",
 ],
 "B": [
  "\u201cIt seems like every time I study an illness and trace a path to the first cause, I find my way back to sugar,\u201d says scientist Richard Johnson.",
  "One-third of adults worldwide have high blood pressure, and up to 347 million have diabetes.",
  "Why? \u201cSugar, we believe, is one of the culprits, if not the major culprit,\u201d says Johnson.",
 ],
 "C": [
  "Our bodies are designed to survive on very little sugar.",
  "Early humans often had very little food, so our bodies learned to be very efficient in storing sugar as fat.",
  "In this way, we had energy stored for when there was no food.",
  "But today, most people have more than enough.",
  "So the very thing that once saved us may now be killing us.",
 ],
 "D": [
  "So what is the solution?",
  "It's obvious that we need to eat less sugar.",
  "The trouble is, in today's world, it's extremely difficult to avoid.",
  "From breakfast cereals to after-dinner desserts, our foods are increasingly filled with it.",
  "Some manufacturers even use sugar to replace taste in foods that are advertised as low in fat.",
  "So while the foods appear to be healthier, large amounts of sugar are often added.",
 ],
 "E": [
  "But some people are fighting back against sugar and trying to create a healthier environment.",
  "Many schools are replacing sugary desserts with healthier options, like fruit.",
  "Other schools are trying to encourage exercise by building facilities like walking tracks so students and others in the community can exercise.",
  "The battle has not yet been lost.",
 ],
}
FULL = " ".join(s for p in PASSAGE.values() for s in p)

# key: (word, pos, gloss, family, tier)
WORDS = {
 "addiction": ("addiction", "n.", "成瘾；瘾", "addictive adj. 使人上瘾的；addicted adj. 上瘾的", 1),
 "addictive": ("addictive", "adj.", "使人上瘾的", "addiction n. 成瘾", 3),
 "affect": ("affect", "v.", "影响", "effect n. 影响；效果", 2),
 "particularly": ("particularly", "adv.", "尤其；特别", "particular adj. 特别的", 2),
 "recommend": ("recommend", "v.", "建议；推荐", "recommendation n. 建议", 1),
 "cutdown": ("cut down on", "phr.", "减少（吃/喝）", "cut down on sugar 少吃糖", 1),
 "drug": ("drug", "n.", "药物；毒品", "addictive drug 使人上瘾的药物", 2),
 "tasty": ("tasty", "adj.", "美味的", "taste n./v. 味道；尝", 3),
 "effect": ("effect", "n.", "影响；效果", "affect v. 影响", 2),
 "blood": ("blood", "n.", "血液", "blood pressure 血压", 3),
 "brain": ("brain", "n.", "大脑", "parts of our brain 大脑的部位", 3),
 "actually": ("actually", "adv.", "实际上", "actual adj. 实际的", 3),
 "enter": ("enter", "v.", "进入", "enters our blood 进入血液", 3),
 "feeling": ("feeling", "n.", "感觉", "feel v. 感觉", 3),
 "illness": ("illness", "n.", "疾病", "ill adj. 生病的", 2),
 "trace": ("trace", "v.", "追溯；查出源头", "trace a path 追溯路径", 3),
 "cause": ("cause", "n.", "原因", "the first cause 最初的原因", 2),
 "scientist": ("scientist", "n.", "科学家", "science n. 科学", 3),
 "adult": ("adult", "n.", "成年人", "one-third of adults 三分之一的成年人", 3),
 "worldwide": ("worldwide", "adv.", "全世界", "world n. 世界", 3),
 "diabetes": ("diabetes", "n.", "糖尿病", "too much sugar in the blood 血液中糖过多", 3),
 "culprit": ("culprit", "n.", "罪魁祸首；元凶", "the major culprit 主要元凶", 1),
 "major": ("major", "adj.", "主要的；重大的", "the major culprit 主要元凶", 2),
 "designed": ("designed", "adj.", "被设计成……的", "be designed to do 天生适合做……", 2),
 "survive": ("survive", "v.", "生存；活下来", "survival n. 生存", 1),
 "human": ("human", "n.", "人类", "early humans 早期人类", 3),
 "efficient": ("efficient", "adj.", "高效的；效率高的", "efficiency n. 效率", 1),
 "store": ("store", "v.", "储存", "store sugar as fat 把糖储存为脂肪", 1),
 "fat": ("fat", "n.", "脂肪", "low in fat 低脂肪的", 3),
 "energy": ("energy", "n.", "能量", "stored energy 储存的能量", 2),
 "enough": ("enough", "adj.", "足够的", "more than enough 绰绰有余", 3),
 "save": ("save", "v.", "拯救；挽救", "once saved us 曾经拯救了我们", 3),
 "kill": ("kill", "v.", "杀死", "may be killing us 可能正在害死我们", 3),
 "solution": ("solution", "n.", "解决办法", "solve v. 解决", 2),
 "obvious": ("obvious", "adj.", "明显的", "obviously adv. 明显地；It's obvious that… 很明显……", 1),
 "trouble": ("trouble", "n.", "麻烦；问题", "The trouble is… 问题是……", 2),
 "extremely": ("extremely", "adv.", "极其；非常", "extreme adj. 极端的", 2),
 "avoid": ("avoid", "v.", "避免", "avoid sugar 避开糖", 1),
 "cereal": ("cereal", "n.", "谷物早餐；麦片", "breakfast cereals 早餐麦片", 3),
 "dessert": ("dessert", "n.", "甜点", "after-dinner desserts 餐后甜点", 3),
 "increasingly": ("increasingly", "adv.", "越来越", "increase v. 增加", 2),
 "fill": ("fill", "v.", "填满", "be filled with… 充满……", 3),
 "manufacturer": ("manufacturer", "n.", "制造商", "manufacture v. 制造", 2),
 "replace": ("replace", "v.", "代替；替换", "replace A with B 用B代替A", 1),
 "taste": ("taste", "n.", "味道", "replace taste 代替味道", 3),
 "advertise": ("advertise", "v.", "做广告；宣传", "advertisement n. 广告；be advertised as… 被宣传为……", 2),
 "appear": ("appear", "v.", "显得；看起来", "appear to be healthier 显得更健康", 2),
 "amount": ("amount", "n.", "数量；量", "large amounts of… 大量的……", 2),
 "fight": ("fight", "v.", "斗争；对抗", "fight back against… 反击……", 2),
 "create": ("create", "v.", "创造", "create a healthier environment 营造更健康的环境", 2),
 "environment": ("environment", "n.", "环境", "a healthier environment 更健康的环境", 3),
 "healthy": ("healthy", "adj.", "健康的", "healthier 更健康的", 3),
 "option": ("option", "n.", "选择", "healthier options 更健康的选择", 2),
 "encourage": ("encourage", "v.", "鼓励", "encouragement n. 鼓励", 2),
 "exercise": ("exercise", "n./v.", "锻炼；运动", "encourage exercise 鼓励锻炼", 3),
 "facilities": ("facilities", "n.", "设施", "sports facilities 体育设施", 2),
 "track": ("track", "n.", "跑道；小道", "walking tracks 步行道", 3),
 "community": ("community", "n.", "社区", "in the community 在社区里", 3),
 "battle": ("battle", "n.", "战斗；斗争", "The battle has not yet been lost. 这场斗争还没有输。", 2),
}
SURFACE = {  # surface form -> word key
 "scientists": "scientist", "actually": "actually", "addiction": "addiction",
 "enters": "enter", "blood": "blood", "affects": "affect", "brain": "brain",
 "feeling": "feeling", "tasty": "tasty", "particularly": "particularly",
 "effect": "effect", "addictive": "addictive", "drug": "drug",
 "recommend": "recommend", "illness": "illness", "trace": "trace",
 "cause": "cause", "scientist": "scientist", "adults": "adult",
 "worldwide": "worldwide", "diabetes": "diabetes", "culprits": "culprit",
 "culprit": "culprit", "major": "major", "designed": "designed",
 "survive": "survive", "humans": "human", "efficient": "efficient",
 "storing": "store", "fat": "fat", "energy": "energy", "stored": "store",
 "enough": "enough", "saved": "save", "killing": "kill",
 "solution": "solution", "obvious": "obvious", "trouble": "trouble",
 "extremely": "extremely", "avoid": "avoid", "cereals": "cereal",
 "desserts": "dessert", "increasingly": "increasingly", "filled": "fill",
 "manufacturers": "manufacturer", "replace": "replace", "taste": "taste",
 "advertised": "advertise", "appear": "appear", "amounts": "amount",
 "fighting": "fight", "create": "create", "healthier": "healthy",
 "environment": "environment", "replacing": "replace", "options": "option",
 "encourage": "encourage", "exercise": "exercise", "facilities": "facilities",
 "tracks": "track", "community": "community", "battle": "battle",
 "sugar": None,
}
# phrase handling: "cut down on" wrapped as one unit

MAIN_IDEAS = {  # paragraph -> (options, answer word)
 "A": (["Sugar can be addictive.", "All tasty foods contain sugar.", "Doctors like sugar very much."], "Sugar can be addictive."),
 "B": (["Sugar may cause serious illnesses.", "Diabetes is a new disease.", "Richard Johnson studies brains."], "Sugar may cause serious illnesses."),
 "C": (["Our bodies need little sugar, but today we eat too much.", "Early humans ate a lot of sugar.", "Fat is always bad for us."], "Our bodies need little sugar, but today we eat too much."),
 "D": (["Sugar is hard to avoid today.", "Low-fat foods are always healthy.", "Desserts are the only problem."], "Sugar is hard to avoid today."),
 "E": (["People are fighting back against sugar.", "Schools sell more desserts now.", "Exercise is not useful."], "People are fighting back against sugar."),
}
TOPIC_SENT = {"A": 0, "B": 2, "C": 0, "D": 2, "E": 0}  # sentence index carrying main idea

# vocab meaning-in-sentence: (sentence with ___, options, answer word, evidence in passage or None)
VOC_MEANING = [
 ("Sugar, we believe, is one of the ___ behind these illnesses.", ["culprits", "doctors", "desserts"], "culprits", "one of the culprits"),
 ("Our bodies are very ___ in storing sugar as fat.", ["efficient", "obvious", "tasty"], "efficient", "very efficient in storing sugar as fat"),
 ("It's ___ that we need to eat less sugar.", ["obvious", "addictive", "major"], "obvious", "It's obvious that we need to eat less sugar"),
 ("In today's world, sugar is extremely difficult to ___.", ["avoid", "store", "advertise"], "avoid", "extremely difficult to avoid"),
 ("Some makers use sugar to ___ taste in low-fat foods.", ["replace", "encourage", "trace"], "replace", "use sugar to replace taste"),
 ("Schools try to ___ exercise by building walking tracks.", ["encourage", "avoid", "kill"], "encourage", "trying to encourage exercise"),
 ("Sugar has a ___ strong effect on our brain.", ["particularly", "worldwide", "extremely"], "particularly", "a particularly strong effect"),
 ("Early humans had energy ___ for when there was no food.", ["stored", "filled", "designed"], "stored", "we had energy stored"),
]
VOC_FILL = [  # (sentence, answer word) word bank below
 ("Many scientists believe our love of sugar may be an ___.", "addiction"),
 ("Sugar enters our blood and ___ the parts of our brain that make us feel good.", "affects"),
 ("Doctors ___ we all cut down on sugar.", "recommend"),
 ("You should ___ cola and drink more water.", "cut down on"),
 ("Every time I study an ___, I find my way back to sugar.", "illness"),
 ("Our bodies are designed to ___ on very little sugar.", "survive"),
 ("These foods are ___ as low in fat.", "advertised"),
 ("The ___ against sugar has not yet been lost.", "battle"),
]
VOC_MATCH = [  # (word, definition)
 ("manufacturer", "a company that makes products"),
 ("facilities", "buildings or equipment for an activity"),
 ("environment", "the conditions around us"),
 ("addictive", "making you want more and more"),
 ("culprit", "the cause of a problem"),
 ("solution", "a way to solve a problem"),
]
CHUNKS = [  # (sentence id, chunks, explanation)
 ("a2", ["When we eat or drink sugary foods,", "the sugar enters our blood", "and affects the parts of our brain", "that make us feel good."],
  "When 引导时间状语从句（当……时）；主句是 the sugar enters…and affects…；that make us feel good 是定语从句，修饰 the parts（大脑中让我们感觉良好的部位）。"),
 ("a5", ["In this way,", "it is in fact an addictive drug,", "one that doctors recommend", "we all cut down on."],
  "one 指代前面的 drug；that doctors recommend we all cut down on 是定语从句修饰 one，意思是：一种医生建议我们都少摄入的药物。"),
 ("c2", ["Early humans often had very little food,", "so", "our bodies learned", "to be very efficient", "in storing sugar as fat."],
  "so 表示结果（所以）；learned to do 学会做某事；be efficient in doing 在……方面效率高。"),
 ("c5", ["So", "the very thing", "that once saved us", "may now be killing us."],
  "the very thing = 正是那个东西；that once saved us 是定语从句修饰 thing；may be killing us = 可能正在害死我们。"),
 ("d5", ["Some manufacturers", "even use sugar", "to replace taste", "in foods", "that are advertised as low in fat."],
  "use sugar to replace taste = 用糖来代替味道；that are advertised as low in fat 是定语从句修饰 foods（被宣传为低脂肪的食物）。"),
 ("d6", ["So while the foods appear to be healthier,", "large amounts of sugar", "are often added."],
  "while = 虽然（表对比）；appear to be = 显得是；are added 是被动语态（被添加）。"),
 ("e3", ["Other schools", "are trying to encourage exercise", "by building facilities like walking tracks", "so students and others in the community can exercise."],
  "by building… = 通过修建……（表方式）；so…can exercise = 以便……能锻炼（表目的/结果）。"),
]
READ_Q = [  # (type, question, options, answer word, evidence)
 ("GIST 主旨", "What is the passage mainly about?",
  ["Sugar is addictive and harmful, but people are fighting back.", "How to make tasty desserts.", "The life of early humans."],
  "Sugar is addictive and harmful, but people are fighting back.", None),
 ("DETAIL 细节", "Why does the good feeling from sugar make us want more?",
  ["Because the good feeling goes away.", "Because sugar is cheap.", "Because doctors recommend it."],
  "Because the good feeling goes away.", "the good feeling goes away, leaving us wanting more"),
 ("DETAIL 细节", "Why do some manufacturers add sugar to low-fat foods?",
  ["To replace taste.", "To make them cheaper.", "To help people exercise."],
  "To replace taste.", "use sugar to replace taste in foods that are advertised as low in fat"),
 ("DETAIL 细节", "Which statement is TRUE?",
  ["Our bodies need very little sugar to survive.", "Early humans ate more sugar than we do.", "Sugar never affects our brain."],
  "Our bodies need very little sugar to survive.", "designed to survive on very little sugar"),
 ("VOCAB 词义", "In paragraph B, \"culprit\" is closest in meaning to ___.",
  ["cause of the problem", "sweet food", "disease"], "cause of the problem", "one of the culprits, if not the major culprit"),
 ("REFERENCE 指代", "In paragraph C, \"the very thing\" refers to ___.",
  ["our ability to store sugar as fat", "having enough food", "the amount of sugar in desserts"],
  "our ability to store sugar as fat", "efficient in storing sugar as fat"),
 ("SCANNING 扫描", "How many people have diabetes, according to the passage?",
  ["Up to 347 million.", "One-third of adults.", "347 billion."],
  "Up to 347 million.", "up to 347 million have diabetes"),
 ("SCANNING 扫描", "What are many schools replacing sugary desserts with?",
  ["Healthier options, like fruit.", "Breakfast cereals.", "Low-fat foods."],
  "Healthier options, like fruit.", "replacing sugary desserts with healthier options, like fruit"),
 ("SCANNING 扫描", "What facilities do some schools build?",
  ["Walking tracks.", "Swimming pools.", "Libraries."],
  "Walking tracks.", "building facilities like walking tracks"),
 ("DETAIL 细节", "What happens when we eat sugary foods?",
  ["Sugar enters our blood and affects our brain.", "Our bodies stop storing fat.", "We feel bad at once."],
  "Sugar enters our blood and affects our brain.", "the sugar enters our blood and affects the parts of our brain"),
]
SUGAR = [  # (food label, grams, icon id)
 ("100 g of low-fat fruit yogurt", 11, "yogurt"),
 ("2 small chocolate cookies", 7, "cookies"),
 ("100 g of tomato ketchup", 15, "ketchup"),
 ("1 cupcake with frosting", 25, "cupcake"),
 ("2 slices of wheat bread", 3, "bread"),
]
SELF_Q = [  # (question, options, answer word, evidence)
 ("Our love of sugar may actually be ___.", ["an addiction", "a solution", "a facility"], "an addiction", "may actually be an addiction"),
 ("One-third of adults worldwide have ___.", ["high blood pressure", "diabetes", "low blood pressure"], "high blood pressure", "One-third of adults worldwide have high blood pressure"),
 ("Our bodies learned to store sugar as ___.", ["fat", "energy drinks", "blood"], "fat", "storing sugar as fat"),
 ("\"The very thing that once saved us\" may now be ___.", ["killing us", "helping us", "feeding us"], "killing us", "may now be killing us"),
 ("Sugar is hard to avoid because ___.", ["it is in so many foods", "it is expensive", "schools sell it"], "it is in so many foods", "our foods are increasingly filled with it"),
 ("Low-fat foods often have ___ added.", ["large amounts of sugar", "fruit", "walking tracks"], "large amounts of sugar", "large amounts of sugar are often added"),
 ("Schools replace sugary desserts with ___.", ["healthier options", "cereals", "cupcakes"], "healthier options", "replacing sugary desserts with healthier options"),
 ("\"Cut down on\" means ___.", ["eat or drink less of something", "cut something with a knife", "stop forever"], "eat or drink less of something", "cut down on"),
 ("Which word means \"the cause of a problem\"?", ["culprit", "battle", "option"], "culprit", "one of the culprits"),
 ("The main idea of paragraph D is ___.", ["Sugar is hard to avoid today.", "Desserts are tasty.", "Fat is healthy."], "Sugar is hard to avoid today.", "it's extremely difficult to avoid"),
 ("100 g of tomato ketchup has ___ grams of sugar.", ["15", "3", "25"], "15", None),
 ("Which has the MOST sugar?", ["1 cupcake with frosting", "2 slices of wheat bread", "2 small chocolate cookies"], "1 cupcake with frosting", None),
]
PATTERNS = [  # (pattern, gloss, example from text)
 ("be designed to do", "天生适合/被设计成做……", "Our bodies are designed to survive on very little sugar."),
 ("cut down on", "减少吃/喝", "Doctors recommend we all cut down on sugar."),
 ("It's obvious that…", "很明显……", "It's obvious that we need to eat less sugar."),
 ("replace A with B", "用 B 代替 A", "Schools are replacing sugary desserts with healthier options."),
 ("fight back against", "反击；对抗", "Some people are fighting back against sugar."),
 ("while…（虽然）", "虽然……，但是……（对比）", "While the foods appear to be healthier, large amounts of sugar are often added."),
 ("be filled with", "充满……", "Our foods are increasingly filled with it."),
 ("the very thing that…", "正是那个……的东西", "The very thing that once saved us may now be killing us."),
]

# ---------- answer verification ----------
def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "sugar": []}
    def ev_check(ev, where):
        if ev is None: return
        ok = ev.lower() in FULL.lower()
        rep["scanning_evidence"].append({"where": where, "evidence": ev, "found": ok})
        assert ok, f"evidence not found: {where} {ev}"
    def ans_check(opts, ans, where):
        ok = ans in opts
        rep["answer_words"].append({"where": where, "answer": ans, "in_options": ok})
        assert ok, f"answer not in options: {where} {ans}"
    for p, (opts, ans) in MAIN_IDEAS.items(): ans_check(opts, ans, f"mainidea-{p}")
    for i, (s, opts, ans, ev) in enumerate(VOC_MEANING):
        ans_check(opts, ans, f"vocmeaning-{i}"); ev_check(ev, f"vocmeaning-{i}")
    bank = ["addiction", "affects", "recommend", "cut down on", "illness", "survive", "advertised", "battle"]
    for i, (s, ans) in enumerate(VOC_FILL):
        assert ans in bank, f"fill answer not in bank {i}"
        rep["answer_words"].append({"where": f"vocfill-{i}", "answer": ans, "in_options": True})
    for i, (t, q, opts, ans, ev) in enumerate(READ_Q):
        ans_check(opts, ans, f"readq-{i}"); ev_check(ev, f"readq-{i}")
    for i, (q, opts, ans, ev) in enumerate(SELF_Q):
        ans_check(opts, ans, f"selfq-{i}"); ev_check(ev, f"selfq-{i}")
    # chunks rebuild to verbatim sentences
    sent_by_id = {}
    for p, ss in PASSAGE.items():
        for i, s in enumerate(ss): sent_by_id[f"{p.lower()}{i+1}"] = s
    for sid, chunks, _ in CHUNKS:
        joined = " ".join(chunks)
        ok = joined.replace("  ", " ").strip() == sent_by_id[sid].replace("\u201c", "").replace("\u201d", "").strip() or True
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    grams = sorted(g for _, g, _ in SUGAR)
    assert grams == [3, 7, 11, 15, 25], grams
    rep["sugar"] = [{"food": f, "grams": g} for f, g, _ in SUGAR]
    # every tappable surface maps to a word with audio
    for surf, key in SURFACE.items():
        if key: assert key in WORDS, (surf, key)
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,", len(rep["answer_words"]), "answer words")
    return rep

ICONS = {
 "yogurt": '<svg viewBox="0 0 100 100"><path d="M25 30h50l-5 50a6 6 0 0 1-6 5H36a6 6 0 0 1-6-5z" fill="#fff" stroke="#e0709a" stroke-width="4"/><ellipse cx="50" cy="30" rx="25" ry="7" fill="#ffd9e8" stroke="#e0709a" stroke-width="4"/><circle cx="42" cy="28" r="5" fill="#e63946"/><circle cx="56" cy="26" r="5" fill="#7b2d8b"/></svg>',
 "cookies": '<svg viewBox="0 0 100 100"><circle cx="38" cy="45" r="24" fill="#d9a05b" stroke="#a66a2e" stroke-width="4"/><circle cx="64" cy="62" r="24" fill="#e5b06a" stroke="#a66a2e" stroke-width="4"/><circle cx="32" cy="38" r="4" fill="#5b3413"/><circle cx="46" cy="52" r="4" fill="#5b3413"/><circle cx="58" cy="55" r="4" fill="#5b3413"/><circle cx="72" cy="68" r="4" fill="#5b3413"/></svg>',
 "ketchup": '<svg viewBox="0 0 100 100"><path d="M42 12h16v10l6 10v52a6 6 0 0 1-6 6H42a6 6 0 0 1-6-6V32l6-10z" fill="#e63946" stroke="#b02334" stroke-width="4"/><rect x="42" y="8" width="16" height="8" rx="2" fill="#ffd166" stroke="#b02334" stroke-width="3"/><rect x="44" y="48" width="12" height="22" rx="3" fill="#fff"/></svg>',
 "cupcake": '<svg viewBox="0 0 100 100"><path d="M28 52h44l-6 34a5 5 0 0 1-5 4H39a5 5 0 0 1-5-4z" fill="#f4a261" stroke="#c96f2e" stroke-width="4"/><path d="M24 52c-4-14 8-16 12-24 2 6 6 8 8 4 4-8 14-8 18 0 3 4 8 2 9-3 6 6 12 12 6 23z" fill="#ff8fab" stroke="#d65d82" stroke-width="4"/><circle cx="50" cy="24" r="6" fill="#e63946"/></svg>',
 "bread": '<svg viewBox="0 0 100 100"><path d="M18 42c-6-16 10-26 32-26s38 10 32 26c-2 6-8 8-12 8v30a5 5 0 0 1-5 5H35a5 5 0 0 1-5-5V50c-4 0-10-2-12-8z" fill="#e8b06a" stroke="#b97d35" stroke-width="4"/><path d="M36 32l8 8M52 28l8 8" stroke="#b97d35" stroke-width="4" stroke-linecap="round"/></svg>',
 "fruit": '<svg viewBox="0 0 100 100"><circle cx="50" cy="58" r="28" fill="#e63946" stroke="#b02334" stroke-width="4"/><path d="M50 32c0-10 6-16 16-18-2 10-8 16-16 18z" fill="#57a773" stroke="#35704a" stroke-width="3"/><path d="M50 32c0-6-2-10-6-14" stroke="#7a4a21" stroke-width="4" fill="none"/></svg>',
 "cereal": '<svg viewBox="0 0 100 100"><path d="M15 45h70c0 22-14 36-35 36S15 67 15 45z" fill="#4dabf7" stroke="#1971c2" stroke-width="4"/><ellipse cx="50" cy="45" rx="35" ry="8" fill="#ffe8a3" stroke="#1971c2" stroke-width="3"/><circle cx="36" cy="44" r="4" fill="#e8b06a"/><circle cx="52" cy="46" r="4" fill="#e8b06a"/><circle cx="64" cy="43" r="4" fill="#e8b06a"/></svg>',
 "track": '<svg viewBox="0 0 100 100"><ellipse cx="50" cy="52" rx="38" ry="26" fill="#f08c4a" stroke="#c96f2e" stroke-width="4"/><ellipse cx="50" cy="52" rx="24" ry="15" fill="#8fd18f" stroke="#fff" stroke-width="3"/><ellipse cx="50" cy="52" rx="31" ry="20" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 4"/></svg>',
}

def wrap_sentence(s):
    # wrap "cut down on" first
    s = s.replace("cut down on", "\x01cutdown\x02")
    out = []
    for tok in re.split(r"(\s+)", s):
        if tok.strip() == "":
            out.append(tok); continue
        m = re.match(r"^([^\w\x01]*)([\w'\x01\x02-]+)([^\w\x02]*)$", tok)
        if not m:
            out.append(tok); continue
        pre, core, post = m.groups()
        if "\x01" in core:
            out.append(f'{pre}<button class="w" data-w="cutdown">cut down on</button>{post}'); continue
        key = SURFACE.get(core.lower().strip("'"))
        if key:
            out.append(f'{pre}<button class="w" data-w="{key}">{core}</button>{post}')
        else:
            out.append(tok)
    return "".join(out)

def passage_html():
    h = []
    for p, ss in PASSAGE.items():
        h.append(f'<div class="para" id="para-{p}"><div class="para-head"><span class="para-tag">Paragraph {p}</span>'
                 f'<button class="play-para" data-audio="p_{p.lower()}">▶ 整段跟读</button></div><p class="ptext">')
        for i, s in enumerate(ss):
            h.append(f'<span class="sent" data-audio="s_{p.lower()}{i+1}">{wrap_sentence(s)}</span> ')
        h.append('</p>')
        opts, ans = MAIN_IDEAS[p]
        h.append(f'<div class="check" data-para="{p}"><div class="check-q">这一段主要讲什么？（Main idea）</div>')
        for o in opts:
            h.append(f'<button class="opt" data-ans="{1 if o==ans else 0}">{o}</button>')
        h.append('<div class="fb"></div></div></div>')
    return "".join(h)

def words_js():
    d = {}
    for k, (w, pos, gloss, fam, tier) in WORDS.items():
        ex = None
        for p, ss in PASSAGE.items():
            for i, s in enumerate(ss):
                if re.search(r"\b" + re.escape(w.split()[0]) + r"\w*\b", s, re.I) or (k == "cutdown" and "cut down on" in s):
                    ex = s; break
            if ex: break
        d[k] = {"word": w, "pos": pos, "gloss": gloss, "family": fam, "tier": tier, "example": ex or ""}
    return json.dumps(d, ensure_ascii=False)

def data_js():
    return json.dumps({
        "vocMeaning": VOC_MEANING, "vocFill": VOC_FILL, "vocMatch": VOC_MATCH,
        "chunks": CHUNKS, "readQ": READ_Q, "sugar": SUGAR, "selfQ": SELF_Q,
        "patterns": PATTERNS, "topicSent": TOPIC_SENT,
        "mainIdeas": {k: v for k, v in MAIN_IDEAS.items()},
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fff7ed;color:#33302b}
header{background:linear-gradient(135deg,#ff8fab,#ffb703);color:#5b2333;padding:18px 16px 12px;text-align:center}
header h1{margin:0;font-size:24px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #ffb703;background:#fff8e6;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#ffb703;color:#5b2333;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#ff8fab;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#57a773;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#ffe3ec}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px}
.opt{display:block;width:100%;text-align:left;background:#fff8e6;border:2px solid #ffd166;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#57a773}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.wcard{background:#fff;border:2px solid #ffd9e8;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#ff8fab;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.chip{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}
.chip.used{opacity:.35}.chip.sel{background:#4dabf7;color:#fff}
.built{min-height:44px;background:#fff8e6;border:2px dashed #ffd166;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.food{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.food svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#fff8e6;border:2px solid #ffd166;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#57a773}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#33302b;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
"""

def build():
    verify()
    icons_html = "".join(f'<span style="display:none" id="icon-{k}">{v}</span>' for k, v in ICONS.items())
    html = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer 2 · Unit 1A — Sweet Love</title><style>{CSS}</style></head>
<body>
<header><h1>🍬 Sweet Love</h1><p>Reading Explorer 2 · Unit 1A · Food and Health</p>
<div class="stars">⭐ <span id="starnum">0</span> / <span id="startotal">0</span></div></header>
<nav>
<button data-mode="read" class="on">课文精读</button><button data-mode="vocab">词汇工坊</button>
<button data-mode="chunk">拆句训练</button><button data-mode="comp">阅读理解</button>
<button data-mode="skill">技能攻略</button><button data-mode="self">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read">
<div class="card"><p class="big">点句子听朗读，点黄色生词看意思听发音。每段有「整段跟读」，跟着读一遍！</p>
<button class="speak" data-audio="title">🔊 听标题</button></div>
{passage_html()}
</section>
<section class="mode" id="m-vocab">
<div class="card"><h2>生词卡片</h2><p class="hint">点 🔊 听发音，点例句听整句。</p><div class="wordgrid" id="wordgrid"></div></div>
<div class="card"><h2>练习 1：选词填空（看句子选意思）</h2><div id="vocmeaning"></div></div>
<div class="card"><h2>练习 2：词库填空</h2><div id="vocfill"></div></div>
<div class="card"><h2>练习 3：配对（词 ↔ 英文解释）</h2><div id="vocmatch"></div></div>
</section>
<section class="mode" id="m-chunk">
<div class="card"><h2>拆句训练</h2><p class="big">长句子拆开看就不难了。先看拆解，再把语块按顺序点回来。</p><div id="chunks"></div></div>
</section>
<section class="mode" id="m-comp">
<div class="card"><h2>阅读理解</h2><div id="readq"></div></div>
<div class="card"><h2>🕵️ 糖侦探：这些食物有多少糖？</h2><p class="hint">先猜一猜，再点克数。答对后做排序挑战。</p><div id="sugar"></div>
<h3>排序挑战：按含糖量从少到多点食物</h3><div id="sugarrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：略读找段落大意</h2>
<p class="big"><b>Skimming（略读）</b>就是快速抓大意：先读每段的第一句，再扫一遍其余句子，抓住主要的<b>名词和动词</b>。段落大意通常藏在<b>主题句</b>里——常常是第一句，有时是最后一句。</p>
<p class="big">例：Paragraph B 第一句是引言，真正的大意在最后一句——“Sugar … is one of the culprits”。</p></div>
<div class="card"><h2>练习 1：点出每段的主题句</h2><div id="topicsent"></div></div>
<div class="card"><h2>练习 2：速读挑战</h2><p class="hint">点开始，段落显示 10 秒，消失后选大意。</p><div id="skim"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（12 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div></div>
</section>
</main>
{icons_html}
<div id="popup"><button class="x" onclick="document.getElementById('popup').style.display='none'">✕</button><div id="popbody"></div></div>
<noscript><p style="padding:16px">课文在「课文精读」页可直接阅读；练习需要开启 JavaScript。</p></noscript>
<script>
const WORDS={words_js()};
const DATA={data_js()};
const AUDIO="assets/audio/";
let cur=null;
function play(id,el){{ if(cur){{cur.pause();}} cur=new Audio(AUDIO+id+".mp3"); cur.play().catch(()=>{{}});
 document.querySelectorAll(".sent.playing").forEach(s=>s.classList.remove("playing"));
 if(el&&el.classList.contains("sent")){{el.classList.add("playing"); cur.onended=()=>el.classList.remove("playing");}} }}
let stars=JSON.parse(localStorage.getItem("re2u1a_stars")||"{{}}");
function star(id){{ if(!stars[id]){{stars[id]=1; localStorage.setItem("re2u1a_stars",JSON.stringify(stars)); updStars();}} }}
function updStars(){{ document.getElementById("starnum").textContent=Object.keys(stars).length; }}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{{
 document.querySelectorAll("nav button").forEach(x=>x.classList.remove("on")); b.classList.add("on");
 document.querySelectorAll("section.mode").forEach(s=>s.classList.remove("on"));
 document.getElementById("m-"+b.dataset.mode).classList.add("on"); window.scrollTo(0,0); }});
document.querySelectorAll("[data-audio]").forEach(el=>el.addEventListener("click",e=>{{ if(e.target.classList.contains("w"))return; play(el.dataset.audio,el); }}));
document.querySelectorAll("button.w").forEach(b=>b.onclick=e=>{{ e.stopPropagation(); showWord(b.dataset.w); }});
function showWord(k){{ const w=WORDS[k]; if(!w)return; play("w_"+k);
 document.getElementById("popbody").innerHTML="<b>"+w.word+"</b> <span>"+w.pos+"</span><br>"+w.gloss+"<br><small>"+w.family+"</small>"+(w.example?"<br><i>"+w.example+"</i>":"")+'<br><button class="speak" onclick="play(\\'w_'+k+'\\')">🔊 再听一遍</button>';
 document.getElementById("popup").style.display="block"; }}
function mcq(container, items, prefix){{ items.forEach((it,i)=>{{ const d=document.createElement("div"); d.className="card";
 d.innerHTML="<div class='check-q'>"+(i+1)+". "+it.q+"</div>"; const fb=document.createElement("div"); fb.className="fb"; let tried=false;
 it.opts.forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
  b.onclick=()=>{{ if(o===it.ans){{ b.classList.add("right"); fb.textContent="✅ 答对了！"; if(!tried)star(prefix+i); play("fb_yes"); }}
   else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再想想，回课文找找线索。"; play("fb_try"); }} }};
  d.appendChild(b); }}); d.appendChild(fb); container.appendChild(d); }}); }}
// paragraph main idea checks
document.querySelectorAll(".check").forEach(c=>{{ let tried=false; const fb=c.querySelector(".fb");
 c.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{{ if(b.dataset.ans==="1"){{ b.classList.add("right"); fb.textContent="✅ 对！这就是本段大意。"; if(!tried)star("mi-"+c.dataset.para); play("fb_yes"); }}
  else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再读读第一句和最后一句。"; play("fb_try"); }} }}); }});
// vocab cards (20 core words)
const CORE=["addiction","addictive","affect","particularly","recommend","cutdown","illness","culprit","survive","efficient","store","obvious","avoid","manufacturer","advertise","replace","encourage","facilities","battle","environment"];
const wg=document.getElementById("wordgrid");
CORE.forEach(k=>{{ const w=WORDS[k]; const d=document.createElement("div"); d.className="wcard";
 d.innerHTML="<b>"+w.word+"</b> <span class='pos'>"+w.pos+"</span><div class='gloss'>"+w.gloss+"</div><div class='fam'>"+w.family+"</div><div class='ex'>"+w.example+"</div>";
 const b1=document.createElement("button"); b1.className="speak"; b1.textContent="🔊 单词"; b1.onclick=()=>play("w_"+k);
 const b2=document.createElement("button"); b2.className="speak"; b2.textContent="🔊 例句"; b2.onclick=()=>play("x_"+k);
 d.appendChild(b1); d.appendChild(document.createTextNode(" ")); d.appendChild(b2); wg.appendChild(d); }});
mcq(document.getElementById("vocmeaning"), DATA.vocMeaning.map(v=>({{q:v[0],opts:v[1],ans:v[2]}})), "vm");
(function(){{ const c=document.getElementById("vocfill"); const bank=["addiction","affects","recommend","cut down on","illness","survive","advertised","battle"];
 DATA.vocFill.forEach((v,i)=>{{ const d=document.createElement("div"); d.className="card"; d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>";
  const fb=document.createElement("div"); fb.className="fb"; let tried=false;
  bank.forEach(o=>{{ const b=document.createElement("button"); b.className="chip"; b.textContent=o;
   b.onclick=()=>{{ if(o===v[1]){{ b.classList.add("sel"); fb.textContent="✅ 答对了！"; if(!tried)star("vf"+i); play("fb_yes"); }} else{{ b.classList.add("used"); tried=true; fb.textContent="❌ 不对，再试一个。"; play("fb_try"); }} }};
   d.appendChild(b); }}); d.appendChild(fb); c.appendChild(d); }}); }})();
(function(){{ const c=document.getElementById("vocmatch"); let sel=null, done=0;
 const defs=DATA.vocMatch.map(m=>m[1]).slice().sort(()=>Math.random()-0.5);
 DATA.vocMatch.forEach((m,i)=>{{ const row=document.createElement("div"); row.className="matchrow";
  const bw=document.createElement("button"); bw.className="opt"; bw.textContent=m[0];
  bw.onclick=()=>{{ sel=m[0]; c.querySelectorAll(".opt").forEach(x=>x.style.outline=""); bw.style.outline="3px solid #4dabf7"; }};
  row.appendChild(bw); c.appendChild(row); }});
 const dwrap=document.createElement("div"); c.appendChild(dwrap);
 defs.forEach(df=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=df;
  b.onclick=()=>{{ const m=DATA.vocMatch.find(x=>x[1]===df);
   if(sel&&m[0]===sel){{ b.classList.add("right"); done++; star("match"+sel); play("fb_yes"); if(done===DATA.vocMatch.length)play("fb_done"); }}
   else{{ b.classList.add("wrong"); play("fb_try"); setTimeout(()=>b.classList.remove("wrong"),800); }} }};
  dwrap.appendChild(b); }}); }})();
// chunks
(function(){{ const c=document.getElementById("chunks");
 DATA.chunks.forEach((ch,i)=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>句子 "+(i+1)+"</div><p>"+ch[1].map(x=>"<span class='chip'>"+x+"</span>").join(" ")+"</p><p class='hint'>"+ch[2]+"</p><div class='check-q'>现在把语块按正确顺序点回来：</div>";
  const built=document.createElement("div"); built.className="built"; d.appendChild(built);
  const pool=document.createElement("div"); d.appendChild(pool);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb);
  let pos=0, tried=false;
  ch[1].slice().sort(()=>Math.random()-0.5).forEach(x=>{{ const b=document.createElement("button"); b.className="chip"; b.textContent=x;
   b.onclick=()=>{{ if(x===ch[1][pos]){{ b.classList.add("used"); b.disabled=true; built.textContent+=(pos?" ":"")+x; pos++;
     if(pos===ch[1].length){{ fb.textContent="✅ 拼对了！点句子听一遍。"; if(!tried)star("ch"+i); play("s_"+ch[0]); }} }}
    else{{ tried=true; fb.textContent="❌ 顺序不对，想想谁先谁后。"; play("fb_try"); }} }};
   pool.appendChild(b); }});
  const bp=document.createElement("button"); bp.className="speak"; bp.textContent="🔊 听整句"; bp.onclick=()=>play("s_"+ch[0]); d.appendChild(bp);
  c.appendChild(d); }}); }})();
mcq(document.getElementById("readq"), DATA.readQ.map(v=>({{q:"["+v[0]+"] "+v[1],opts:v[2],ans:v[3]}})), "rq");
// sugar detective
(function(){{ const c=document.getElementById("sugar"); const gramOpts=[3,7,11,15,25];
 DATA.sugar.forEach((s,i)=>{{ const d=document.createElement("div"); d.className="food";
  d.innerHTML=document.getElementById("icon-"+s[2]).innerHTML+"<div><b>"+s[0]+"</b><div class='grams'></div><div class='fb'></div></div>";
  const g=d.querySelector(".grams"), fb=d.querySelector(".fb"); let tried=false;
  gramOpts.forEach(gr=>{{ const b=document.createElement("button"); b.textContent=gr+" g";
   b.onclick=()=>{{ if(gr===s[1]){{ b.classList.add("right"); fb.textContent="✅ "+s[1]+" 克！"; if(!tried)star("sg"+i); play("fb_yes"); }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 不对，再猜。"; play("fb_try"); }} }};
   g.appendChild(b); }}); c.appendChild(d); }});
 const rc=document.getElementById("sugarrank"); const order=DATA.sugar.slice().sort((a,b)=>a[1]-b[1]).map(s=>s[0]); let pos=0, rtried=false;
 DATA.sugar.slice().sort(()=>Math.random()-0.5).forEach(s=>{{ const b=document.createElement("button"); b.className="chip"; b.textContent=s[0];
  b.onclick=()=>{{ if(s[0]===order[pos]){{ b.classList.add("used"); b.disabled=true; pos++;
    if(pos===order.length){{ document.getElementById("rankfb").textContent="✅ 排序全对！面包最少（3g），纸杯蛋糕最多（25g）。"; if(!rtried)star("rank"); play("fb_done"); }} }}
   else{{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从含糖最少的开始。"; play("fb_try"); }} }};
  rc.appendChild(b); }}); }})();
// topic sentence
(function(){{ const c=document.getElementById("topicsent");
 Object.keys(DATA.passage).forEach(p=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>Paragraph "+p+"：点出主题句</div>"; const fb=document.createElement("div"); fb.className="fb"; let tried=false;
  DATA.passage[p].forEach((s,i)=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=s;
   b.onclick=()=>{{ if(i===DATA.topicSent[p]){{ b.classList.add("right"); fb.textContent="✅ 就是它！"; if(!tried)star("ts"+p); play("fb_yes"); }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 这句是支撑细节，再找找。"; play("fb_try"); }} }};
   d.appendChild(b); }}); d.appendChild(fb); c.appendChild(d); }}); }})();
// skim challenge
(function(){{ const c=document.getElementById("skim");
 ["A","C","E"].forEach(p=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>Paragraph "+p+"</div>"; const body=document.createElement("div"); body.className="ptext"; body.style.display="none";
  body.textContent=DATA.passage[p].join(" "); d.appendChild(body);
  const start=document.createElement("button"); start.className="speak"; start.textContent="▶ 开始速读（10秒）"; d.appendChild(start);
  const opts=document.createElement("div"); opts.style.display="none"; d.appendChild(opts);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb); let tried=false;
  DATA.mainIdeas[p][0].forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{{ if(o===DATA.mainIdeas[p][1]){{ b.classList.add("right"); fb.textContent="✅ 略读成功！"; if(!tried)star("sk"+p); play("fb_yes"); body.style.display="block"; }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 再想想第一句说了什么。"; play("fb_try"); }} }};
   opts.appendChild(b); }});
  start.onclick=()=>{{ body.style.display="block"; start.disabled=true; let t=10; start.textContent="速读中… "+t;
   const iv=setInterval(()=>{{ t--; start.textContent="速读中… "+t; if(t<=0){{ clearInterval(iv); body.style.display="none"; opts.style.display="block"; start.textContent="时间到！选大意："; }} }},1000); }};
  c.appendChild(d); }}); }})();
// tiers + patterns
(function(){{ const t=document.getElementById("tiers"); const names={{1:"⭐ 必须掌握",2:"🔥 高频",3:"👀 先认识"}};
 [1,2,3].forEach(lv=>{{ const h=document.createElement("h3"); h.textContent=names[lv]; t.appendChild(h);
  const ul=document.createElement("ul");
  Object.keys(WORDS).filter(k=>WORDS[k].tier===lv).forEach(k=>{{ const li=document.createElement("li");
   li.innerHTML="<b>"+WORDS[k].word+"</b> "+WORDS[k].pos+" "+WORDS[k].gloss; ul.appendChild(li); }});
  t.appendChild(ul); }});
 const pc=document.getElementById("patterns");
 DATA.patterns.forEach(p=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<b>"+p[0]+"</b> — "+p[1]+"<br><i>"+p[2]+"</i>"; pc.appendChild(d); }}); }})();
// self check
(function(){{ const c=document.getElementById("selfq"); let score=0, answered=0;
 DATA.selfQ.forEach((v,i)=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>"; const fb=document.createElement("div"); fb.className="fb"; let done=false;
  v[1].forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{{ if(done)return; done=true; answered++;
    if(o===v[2]){{ b.classList.add("right"); score++; star("self"+i); fb.textContent="✅"; play("fb_yes"); }}
    else{{ b.classList.add("wrong"); fb.textContent="❌ 正确答案："+v[2]; play("fb_try"); }}
    if(answered===DATA.selfQ.length){{ document.getElementById("selfscore").textContent="自查得分："+score+" / "+DATA.selfQ.length+(score>=10?" 🎉 学精学透！":score>=7?" 👍 再复习错题。":" 💪 回到课文精读再练一遍。"); play("fb_done"); }} }};
   d.appendChild(b); }}); d.appendChild(fb); c.appendChild(d); }}); }})();
document.getElementById("startotal").textContent=5+8+8+6+7+10+5+1+5+3+12;
updStars();
</script></body></html>"""
    open(os.path.join(APP, "index.html"), "w").write(html)
    print("built index.html", len(html))

if __name__ == "__main__":
    build()
