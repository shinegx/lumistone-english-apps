# -*- coding: utf-8 -*-
"""Build REF Unit 9B app index.html from data; verify answers programmatically.
Passage: Reading Explorer Foundations (3rd ed) Unit 9B "The Great Dome of
Florence", Student Book p.124. Transcription checked against dual-verified
fingerprint in tools/source_notes.md (21 sentences)."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit9b")

PASSAGE = {
 "A": [
  "In 1419, a clockmaker named Filippo Brunelleschi started work on a very difficult project.",
  "He was building the dome of Florence's main cathedral, the Basilica di Santa Maria del Fiore.",
  "For 1,500 years, the world's largest dome belonged to the Pantheon in Rome.",
  "Brunelleschi's job was to build one even larger.",
 ],
 "B": [
  "The building of the cathedral began in 1296.",
  "By 1359, much of it was complete, but no one knew how to build its dome.",
  "Many builders could build concrete domes.",
  "However, the dome in Florence needed to be wider than any dome ever built.",
  "A concrete dome would be too heavy and would easily fall.",
  "The cathedral, therefore, remained unfinished for many years.",
 ],
 "C": [
  "Filippo Brunelleschi promised to find a solution.",
  "He said he would build two domes, an inner dome made of stone and an outer one made of light bricks.",
  "He would use lighter materials as he worked upwards.",
  "Strong rings made of stone, wood, and iron would hold everything together.",
 ],
 "D": [
  "Brunelleschi also had to find a way to lift the materials high into the air.",
  "What did he do?",
  "He invented a new machine to do the job.",
 ],
 "E": [
  "Building the dome took 16 years.",
  "Brunelleschi had done something no one else could.",
  "However, he left no pictures of his design.",
  "So\u2014even today\u2014experts don't fully understand how this incredible structure was built.",
 ],
}
FULL = " ".join(s for p in PASSAGE.values() for s in p)
SIDEBAR = "The dome in Florence is second in size only to St. Peter's Basilica in Vatican City."

# key: (word, pos, gloss, family, tier)  tier1 = textbook target words (8)
WORDS = {
 "design": ("design", "n./v.", "设计（图）；设计", "pictures of his design 他的设计图；designer 设计师", 1),
 "incredible": ("incredible", "adj.", "难以置信的；惊人的", "an incredible structure 一座惊人的建筑", 1),
 "invent": ("invent", "v.", "发明", "invent a machine 发明一台机器；invention 发明；inventor 发明家", 1),
 "lift": ("lift", "v.", "举起；吊起", "lift the materials 吊起材料；lift up 举起", 1),
 "light": ("light", "adj.", "轻的（反义词 heavy）", "light bricks 轻砖；lighter 更轻的", 1),
 "remain": ("remain", "v.", "仍然是；保持", "remained unfinished 保持未完工；remain + 形容词", 1),
 "solution": ("solution", "n.", "解决办法", "find a solution 找到办法；solve v. 解决", 1),
 "wide": ("wide", "adj.", "宽的", "wider than… 比……更宽；wide—wider—widest", 1),
 "cathedral": ("cathedral", "n.", "大教堂（通常又大又美）", "Florence's main cathedral 佛罗伦萨的主教堂", 2),
 "concrete": ("concrete", "n.", "混凝土（坚硬，类似石头）", "concrete domes 混凝土圆顶", 2),
 "brick": ("brick", "n.", "砖（小块坚硬的建筑材料）", "light bricks 轻砖；made of bricks 砖砌的", 2),
 "dome": ("dome", "n.", "圆顶", "the world's largest dome 世界上最大的圆顶", 2),
 "complete": ("complete", "adj.", "完成的；完整的", "much of it was complete 它的大部分已完工", 2),
 "inner": ("inner", "adj.", "内部的；内层的", "an inner dome 内层圆顶（反义词 outer）", 2),
 "outer": ("outer", "adj.", "外部的；外层的", "an outer one 外层的那一个", 2),
 "material": ("material", "n.", "材料", "lighter materials 更轻的材料", 2),
 "ring": ("ring", "n.", "圈；环", "strong rings 坚固的圈箍", 2),
 "iron": ("iron", "n.", "铁", "stone, wood, and iron 石头、木头和铁", 2),
 "machine": ("machine", "n.", "机器", "a new machine 一台新机器", 2),
 "expert": ("expert", "n.", "专家", "Experts don't fully understand… 专家们并未完全理解……", 2),
 "structure": ("structure", "n.", "建筑物；结构", "this incredible structure 这座惊人的建筑", 2),
 "heavy": ("heavy", "adj.", "重的", "too heavy 太重了（反义词 light）", 2),
 "project": ("project", "n.", "工程；项目", "a very difficult project 一个非常困难的工程", 2),
 "together": ("together", "adv.", "在一起", "hold everything together 把一切箍在一起", 2),
 "clockmaker": ("clockmaker", "n.", "钟表匠", "a clockmaker named… 一位名叫……的钟表匠", 3),
 "main": ("main", "adj.", "主要的", "main cathedral 主教堂", 3),
 "belong": ("belong", "v.", "属于", "belonged to the Pantheon 属于万神殿", 3),
 "even": ("even", "adv.", "甚至", "even larger 甚至更大；even today 甚至直到今天", 3),
 "builder": ("builder", "n.", "建筑工；建造者", "Many builders 许多建筑工", 3),
 "easily": ("easily", "adv.", "容易地", "would easily fall 会很容易倒塌", 3),
 "unfinished": ("unfinished", "adj.", "未完成的", "remained unfinished 保持未完工状态", 3),
 "upwards": ("upwards", "adv.", "向上", "worked upwards 向上施工", 3),
 "also": ("also", "adv.", "也；还", "also had to… 还不得不……", 3),
 "way": ("way", "n.", "方法；办法", "find a way to… 找到……的办法", 3),
 "fully": ("fully", "adv.", "完全地", "don't fully understand 没有完全理解", 3),
 "job": ("job", "n.", "工作；任务", "Brunelleschi's job 他的任务；do the job 完成这活", 3),
 "picture": ("picture", "n.", "图画；图片", "pictures of his design 他的设计图", 3),
 "difficult": ("difficult", "adj.", "困难的", "a very difficult project 非常困难的工程", 3),
 "stone": ("stone", "n.", "石头", "made of stone 石头砌成的", 3),
 "wood": ("wood", "n.", "木头", "made of wood 木头做的", 3),
 "air": ("air", "n.", "空气；空中", "high into the air 高高地吊到空中", 3),
 "large": ("large", "adj.", "大的", "the largest dome 最大的圆顶；even larger 甚至更大", 3),
 "promise": ("promise", "v.", "许诺；承诺", "promised to find… 许诺找到……；make a promise 许下诺言", 3),
}
SURFACE = {
 "clockmaker": "clockmaker", "difficult": "difficult", "project": "project",
 "dome": "dome", "main": "main", "cathedral": "cathedral",
 "largest": "large", "belonged": "belong", "job": "job", "even": "even",
 "larger": "large", "complete": "complete", "builders": "builder",
 "concrete": "concrete", "domes": "dome", "wider": "wide",
 "heavy": "heavy", "easily": "easily", "therefore": None,
 "remained": "remain", "unfinished": "unfinished", "promised": "promise",
 "solution": "solution", "inner": "inner", "stone": "stone",
 "outer": "outer", "light": "light", "bricks": "brick",
 "lighter": "light", "materials": "material", "upwards": "upwards",
 "strong": None, "rings": "ring", "wood": "wood", "iron": "iron",
 "together": "together", "also": "also", "way": "way", "lift": "lift",
 "air": "air", "invented": "invent", "machine": "machine",
 "pictures": "picture", "design": "design", "experts": "expert",
 "fully": "fully", "incredible": "incredible", "structure": "structure",
}

MAIN_IDEAS = {
 "A": (["A clockmaker took on the job of building a dome even larger than Rome's.", "Florence's cathedral was the largest in the world.", "The Pantheon was built in 1419."], "A clockmaker took on the job of building a dome even larger than Rome's."),
 "B": (["The cathedral waited for years because no one knew how to build its wide dome.", "Builders loved building concrete domes.", "The cathedral was finished in 1359."], "The cathedral waited for years because no one knew how to build its wide dome."),
 "C": (["Brunelleschi's plan was two domes with lighter materials and strong rings.", "Brunelleschi promised to use only concrete.", "Stone is lighter than bricks."], "Brunelleschi's plan was two domes with lighter materials and strong rings."),
 "D": (["He invented a machine to lift materials high into the air.", "He carried the materials up by hand.", "The machine built the dome by itself."], "He invented a machine to lift materials high into the air."),
 "E": (["The dome was built in 16 years, but how he did it is still a mystery.", "Experts found Brunelleschi's pictures.", "The dome took 1,500 years to build."], "The dome was built in 16 years, but how he did it is still a mystery."),
}

# Reading Skill: Understanding Infographics — newly drawn SVG infographics,
# newly written questions (not the book's p.127 items).
WORLD_DOMES = [  # (name, city, year label, year value)
 ("Pantheon", "Rome", "c. 130", 130),
 ("Hagia Sophia", "Istanbul", "537", 537),
 ("Santa Maria del Fiore", "Florence", "1471", 1471),
 ("St. Peter's Basilica", "Vatican City", "1626", 1626),
 ("Taj Mahal", "Agra", "c. 1653", 1653),
 ("Gol Gumbad", "Bijapur", "c. 1656", 1656),
 ("St. Paul's Cathedral", "London", "1710", 1710),
 ("U.S. Capitol", "Washington", "1868", 1868),
]
INFO_Q = [  # (question, options, answer word) — about the two app infographics
 ("Look at the timeline. Which dome was finished in 1471?",
  ["Santa Maria del Fiore", "Hagia Sophia", "Taj Mahal"], "Santa Maria del Fiore"),
 ("How many domes on the timeline were finished before the year 1600?",
  ["Three", "Five", "Eight"], "Three"),
 ("The Taj Mahal on the timeline is in which city?",
  ["Agra", "Rome", "London"], "Agra"),
 ("Look at the dome diagram. What is the inner dome made of?",
  ["Stone", "Light bricks", "Iron"], "Stone"),
 ("In the diagram, what holds everything together?",
  ["Strong rings", "The machine", "The cathedral walls"], "Strong rings"),
]
INFO_CHALLENGE = [  # timed: infographic shown 10s, then answer
 ("Which dome on the timeline is in Washington?",
  ["U.S. Capitol", "Pantheon", "Gol Gumbad"], "U.S. Capitol"),
 ("About how many years after the Pantheon was Florence's dome finished?",
  ["About 1,300 years", "About 130 years", "About 16 years"], "About 1,300 years"),
 ("In the diagram, the outer dome is made of ___.",
  ["light bricks", "stone", "wood"], "light bricks"),
]

VOC_MEANING = [
 ("Filippo Brunelleschi promised to find a ___.", ["solution", "machine", "ring"], "solution", "promised to find a solution"),
 ("The dome needed to be ___ than any dome ever built.", ["wider", "lighter", "heavier"], "wider", "needed to be wider than any dome ever built"),
 ("An outer dome made of ___ bricks.", ["light", "heavy", "inner"], "light", "made of light bricks"),
 ("The cathedral ___ unfinished for many years.", ["remained", "invented", "lifted"], "remained", "remained unfinished for many years"),
 ("He had to find a way to ___ the materials high into the air.", ["lift", "design", "remain"], "lift", "to lift the materials high into the air"),
 ("He ___ a new machine to do the job.", ["invented", "promised", "belonged"], "invented", "He invented a new machine"),
 ("He left no pictures of his ___.", ["design", "solution", "project"], "design", "left no pictures of his design"),
 ("Experts don't fully understand how this ___ structure was built.", ["incredible", "unfinished", "complete"], "incredible", "this incredible structure was built"),
]
VOC_FILL = [
 ("A ___ is a kind of church building, usually quite big and beautiful.", "cathedral"),
 ("Many builders could build ___ domes.", "concrete"),
 ("An inner dome made of stone and an outer one made of light ___.", "bricks"),
 ("Strong ___ made of stone, wood, and iron would hold everything together.", "rings"),
 ("He would use lighter ___ as he worked upwards.", "materials"),
 ("A concrete dome would be too ___ and would easily fall.", "heavy"),
 ("By 1359, much of the cathedral was ___, but it had no dome.", "complete"),
 ("Even today, ___ don't fully understand how it was built.", "experts"),
]
VOC_MATCH = [
 ("solution", "the answer to a problem"),
 ("invent", "to make something for the first time"),
 ("lift", "to move something to a higher place"),
 ("incredible", "very surprising and amazing"),
 ("remain", "to stay in the same state"),
 ("wide", "measuring a lot from side to side"),
]
CHUNKS = [
 ("a3", ["For 1,500 years,", "the world's largest dome", "belonged to the Pantheon in Rome."],
  "For + 时间段 = 长达……；belonged to = 属于。先说时间，再说谁属于谁。"),
 ("b2", ["By 1359,", "much of it was complete,", "but no one knew", "how to build its dome."],
  "By 1359 = 到 1359 年为止；but 表转折；how to build = 如何建造。注意：完工的是教堂大部分，不是圆顶。"),
 ("b4", ["However,", "the dome in Florence needed to be wider", "than any dome ever built."],
  "比较级 + than = 比……更……；wider than any dome ever built = 比以往建过的任何圆顶都宽。读到比较级，先问“和谁比”。"),
 ("b6", ["The cathedral,", "therefore,", "remained unfinished", "for many years."],
  "therefore = 因此，被逗号夹在句中表结果；remain + 形容词 = 保持……状态。前面是原因，后面是结果。"),
 ("c2", ["He said he would build two domes,", "an inner dome made of stone", "and an outer one made of light bricks."],
  "made of + 材料 = 由……制成；one 指代 dome，避免重复。内层石头、外层轻砖，别记反。"),
 ("d1", ["Brunelleschi also had to find a way", "to lift the materials", "high into the air."],
  "had to = 不得不（have to 的过去式），后面跟动词原形；also = 还，说明这是第二个难题。"),
 ("e4", ["So\u2014even today\u2014", "experts don't fully understand", "how this incredible structure was built."],
  "even today = 甚至直到今天；how … was built = 它是怎么建起来的（was built 是被动语态）。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How a clockmaker solved the problem of building a great dome.", "Why Rome built the Pantheon.", "How to make light bricks."],
  "How a clockmaker solved the problem of building a great dome.", None),
 ("DETAIL 细节", "What was Filippo Brunelleschi's job before the dome?",
  ["He was a clockmaker.", "He was a builder of concrete domes.", "He was an expert on the Pantheon."],
  "He was a clockmaker.", "a clockmaker named Filippo Brunelleschi"),
 ("SCANNING 扫描", "When did the building of the cathedral begin?",
  ["In 1296.", "In 1359.", "In 1419."], "In 1296.", "began in 1296"),
 ("SCANNING 扫描", "For how long did the Pantheon have the world's largest dome?",
  ["For 1,500 years.", "For 16 years.", "For 140 years."], "For 1,500 years.", "For 1,500 years"),
 ("DETAIL 细节", "Why couldn't builders use concrete for Florence's dome?",
  ["A concrete dome would be too heavy and would easily fall.", "Concrete had not been invented yet.", "Florence had no concrete."],
  "A concrete dome would be too heavy and would easily fall.", "would be too heavy and would easily fall"),
 ("DETAIL 细节", "What did Brunelleschi use as he worked upwards?",
  ["Lighter materials.", "Heavier materials.", "Only iron rings."], "Lighter materials.", "use lighter materials as he worked upwards"),
 ("DETAIL 细节", "What were the strong rings made of?",
  ["Stone, wood, and iron.", "Light bricks only.", "Concrete and stone."], "Stone, wood, and iron.", "rings made of stone, wood, and iron"),
 ("VOCAB 词义", "In paragraph C, \"light bricks\" means bricks that are ___.",
  ["not heavy", "bright in color", "easy to see"], "not heavy", "made of light bricks"),
 ("REFERENCE 指代", "In paragraph C, \"an outer one\" — \"one\" refers to ___.",
  ["a dome", "a brick", "a ring"], "a dome", "an outer one made of light bricks"),
 ("DETAIL 细节", "Why don't experts fully understand how the dome was built?",
  ["Brunelleschi left no pictures of his design.", "The dome fell down many years ago.", "The machine was too heavy."],
  "Brunelleschi left no pictures of his design.", "left no pictures of his design"),
]
NUMBERS = [  # (label, value, icon id)
 ("Years to build the dome (took ___ years)", 16, "clock"),
 ("Width of Florence's dome (___ meters)", 55, "ruler"),
 ("Height of the cathedral building (___ meters)", 115, "tower"),
 ("Years from cathedral start to dome finished (___ years later)", 140, "calendar"),
 ("Years the Pantheon held the record (___ years)", 1500, "trophy"),
]
SELF_Q = [
 ("Brunelleschi started work on the dome in ___.", ["1419", "1296", "1359"], "1419", "In 1419, a clockmaker"),
 ("The world's largest dome belonged to the ___ in Rome.", ["Pantheon", "cathedral", "Basilica"], "Pantheon", "belonged to the Pantheon in Rome"),
 ("By 1359, much of the cathedral was ___, but it had no dome.", ["complete", "unfinished", "incredible"], "complete", "much of it was complete"),
 ("The dome in Florence needed to be ___ than any dome ever built.", ["wider", "heavier", "lighter"], "wider", "needed to be wider than any dome ever built"),
 ("Brunelleschi promised to find a ___.", ["solution", "machine", "design"], "solution", "promised to find a solution"),
 ("The inner dome was made of ___.", ["stone", "light bricks", "iron"], "stone", "an inner dome made of stone"),
 ("The outer dome was made of ___.", ["light bricks", "stone", "wood"], "light bricks", "an outer one made of light bricks"),
 ("Strong rings would hold everything ___.", ["together", "upwards", "easily"], "together", "hold everything together"),
 ("He invented a machine to ___ the materials.", ["lift", "design", "remain"], "lift", "to lift the materials high into the air"),
 ("Building the dome took ___ years.", ["16", "140", "1,500"], "16", "Building the dome took 16 years"),
 ("He left no pictures of his ___.", ["design", "solution", "project"], "design", "left no pictures of his design"),
 ("Florence's dome is second in size only to ___ Basilica.", ["St. Peter's", "Santa Maria", "Hagia Sophia"], "St. Peter's", None),
]
PATTERNS = [
 ("wider than…", "比……更宽（比较级 + than）", "The dome needed to be wider than any dome ever built."),
 ("too heavy", "太重了（too + 形容词）", "A concrete dome would be too heavy and would easily fall."),
 ("therefore", "因此（结果信号词）", "The cathedral, therefore, remained unfinished for many years."),
 ("promise to do", "许诺做某事", "Filippo Brunelleschi promised to find a solution."),
 ("made of…", "由……制成（说材料）", "An inner dome made of stone and an outer one made of light bricks."),
 ("had to", "不得不（have to 的过去式）", "Brunelleschi also had to find a way to lift the materials."),
 ("even + 比较级", "甚至更……", "Brunelleschi's job was to build one even larger."),
 ("took + 时间", "花了多长时间", "Building the dome took 16 years."),
]

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": []}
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
    for i, (q, opts, ans) in enumerate(INFO_Q): ans_check(opts, ans, f"infoq-{i}")
    for i, (q, opts, ans) in enumerate(INFO_CHALLENGE): ans_check(opts, ans, f"infoch-{i}")
    assert [d[0] for d in WORLD_DOMES if d[3] < 1600] == ["Pantheon", "Hagia Sophia", "Santa Maria del Fiore"]
    assert SIDEBAR.startswith("The dome in Florence is second")
    for i, (s, opts, ans, ev) in enumerate(VOC_MEANING):
        ans_check(opts, ans, f"vocmeaning-{i}"); ev_check(ev, f"vocmeaning-{i}")
    bank = ["cathedral", "concrete", "bricks", "rings", "materials", "heavy", "complete", "experts"]
    for i, (s, ans) in enumerate(VOC_FILL):
        assert ans in bank, f"fill answer not in bank {i}"
        rep["answer_words"].append({"where": f"vocfill-{i}", "answer": ans, "in_options": True})
    for i, (t, q, opts, ans, ev) in enumerate(READ_Q):
        ans_check(opts, ans, f"readq-{i}"); ev_check(ev, f"readq-{i}")
    for i, (q, opts, ans, ev) in enumerate(SELF_Q):
        ans_check(opts, ans, f"selfq-{i}"); ev_check(ev, f"selfq-{i}")
    sent_by_id = {}
    for p, ss in PASSAGE.items():
        for i, s in enumerate(ss): sent_by_id[f"{p.lower()}{i+1}"] = s
    for sid, chunks, _ in CHUNKS:
        joined = " ".join(chunks).replace("\u2014 ", "\u2014").replace(" \u2014", "\u2014")
        assert joined == sent_by_id[sid], f"chunks mismatch {sid}: {joined!r} vs {sent_by_id[sid]!r}"
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    vals = sorted(v for _, v, _ in NUMBERS)
    assert vals == [16, 55, 115, 140, 1500], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        if key: assert key in WORDS, (surf, key)
    # fingerprint check vs source_notes.md (words, first, last)
    FP = {"a1":(14,"In","project"),"a2":(16,"He","Fiore"),"a3":(13,"For","Rome"),"a4":(8,"Brunelleschi's","larger"),
          "b1":(8,"The","1296"),"b2":(16,"By","dome"),"b3":(6,"Many","domes"),"b4":(14,"However","built"),"b5":(11,"A","fall"),"b6":(8,"The","years"),
          "c1":(7,"Filippo","solution"),"c2":(21,"He","bricks"),"c3":(9,"He","upwards"),"c4":(12,"Strong","together"),
          "d1":(15,"Brunelleschi","air"),"d2":(4,"What","do?"),"d3":(9,"He","job"),
          "e1":(6,"Building","years"),"e2":(8,"Brunelleschi","could"),"e3":(8,"However","design"),"e4":(11,"So\u2014even","built")}
    for sid, (n, f, l) in FP.items():
        toks = sent_by_id[sid].split()
        assert len(toks) == n, (sid, len(toks), n)
        assert toks[0].strip(",") == f, (sid, toks[0], f)
        assert toks[-1].strip(".") == l, (sid, toks[-1], l)
    rep["fingerprint"] = "21/21 sentences match source_notes.md fingerprint"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,", len(rep["answer_words"]), "answer words, fingerprint 21/21")
    return rep


ICONS = {
 "clock": '<svg viewBox="0 0 100 100"><circle cx="50" cy="54" r="34" fill="#fff" stroke="#b97d35" stroke-width="5"/><path d="M50 54V36M50 54l13 8" stroke="#333" stroke-width="5" stroke-linecap="round"/><path d="M38 14h24M50 14v8" stroke="#b97d35" stroke-width="5" stroke-linecap="round"/></svg>',
 "ruler": '<svg viewBox="0 0 100 100"><rect x="10" y="38" width="80" height="26" rx="4" fill="#ffd166" stroke="#b97d35" stroke-width="4"/><path d="M24 38v12M38 38v16M52 38v12M66 38v16M80 38v12" stroke="#b97d35" stroke-width="3"/></svg>',
 "tower": '<svg viewBox="0 0 100 100"><path d="M34 88V44l16-26 16 26v44z" fill="#e8b06a" stroke="#b97d35" stroke-width="4"/><path d="M50 18v-8" stroke="#b97d35" stroke-width="4"/><rect x="44" y="52" width="12" height="16" rx="6" fill="#fff" stroke="#b97d35" stroke-width="3"/><path d="M26 88h48" stroke="#b97d35" stroke-width="5" stroke-linecap="round"/></svg>',
 "calendar": '<svg viewBox="0 0 100 100"><rect x="14" y="22" width="72" height="62" rx="8" fill="#fff" stroke="#457b9d" stroke-width="4"/><path d="M14 40h72" stroke="#457b9d" stroke-width="4"/><path d="M30 14v14M70 14v14" stroke="#457b9d" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="56" r="4" fill="#e63946"/><circle cx="50" cy="56" r="4" fill="#457b9d"/><circle cx="68" cy="56" r="4" fill="#457b9d"/><circle cx="32" cy="72" r="4" fill="#457b9d"/><circle cx="50" cy="72" r="4" fill="#457b9d"/></svg>',
 "trophy": '<svg viewBox="0 0 100 100"><path d="M28 16h44v22c0 14-9 24-22 24S28 52 28 38z" fill="#ffd166" stroke="#b97d35" stroke-width="4"/><path d="M28 24H14c0 14 7 22 17 24M72 24h14c0 14-7 22-17 24" fill="none" stroke="#b97d35" stroke-width="4"/><path d="M50 62v12M34 86h32M42 74h16l3 12H39z" fill="#e8b06a" stroke="#b97d35" stroke-width="3"/></svg>',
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
                if re.search(r"\b" + re.escape(w.split()[0]) + r"\w*\b", s, re.I):
                    ex = s; break
            if ex: break
        d[k] = {"word": w, "pos": pos, "gloss": gloss, "family": fam, "tier": tier, "example": ex or ""}
    return json.dumps(d, ensure_ascii=False)

def data_js():
    return json.dumps({
        "vocMeaning": VOC_MEANING, "vocFill": VOC_FILL, "vocMatch": VOC_MATCH,
        "chunks": CHUNKS, "readQ": READ_Q, "numbers": NUMBERS, "selfQ": SELF_Q,
        "patterns": PATTERNS, "infoQ": INFO_Q, "infoChallenge": INFO_CHALLENGE, "worldDomes": WORLD_DOMES,
        "mainIdeas": {k: v for k, v in MAIN_IDEAS.items()},
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fdf6ec;color:#33302b}
header{background:linear-gradient(135deg,#f2c48d,#e8875a);color:#4a2c14;padding:18px 16px 12px;text-align:center}
header h1{margin:0;font-size:24px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #c96f2e;background:#fdf0e2;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#c96f2e;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#c96f2e;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#c96f2e;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#d3f9d8}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px}
.opt{display:block;width:100%;text-align:left;background:#fdf6ec;border:2px solid #e8b06a;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#c96f2e}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.wcard{background:#fff;border:2px solid #f0d3ae;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#c96f2e;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.chip{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}
.chip.used{opacity:.35}.chip.sel{background:#4dabf7;color:#fff}
.built{min-height:44px;background:#fdf6ec;border:2px dashed #e8b06a;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.food{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.food svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#fdf6ec;border:2px solid #e8b06a;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#c96f2e}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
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
<title>Reading Explorer Foundations · Unit 9B — The Great Dome of Florence</title><style>{CSS}</style></head>
<body>
<header style="position:relative"><div style="position:absolute;top:10px;right:12px;text-align:center"><svg width="34" height="28" viewBox="0 0 100 82"><polygon points="28,8 72,8 92,34 50,78 8,34" fill="#ffb703" stroke="#b97d35" stroke-width="4"/><polygon points="28,8 72,8 50,34" fill="#ffe9a8"/><circle cx="40" cy="40" r="4" fill="#333"/><circle cx="60" cy="40" r="4" fill="#333"/><path d="M42 52q8 7 16 0" stroke="#333" stroke-width="4" fill="none" stroke-linecap="round"/></svg><div style="font-size:10px;font-weight:700">小光石</div></div><h1>🏛️ The Great Dome of Florence</h1><p>Reading Explorer Foundations · Unit 9B · Building Beauty</p>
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
<div class="card"><h2>📌 课文边栏</h2><p class="big">The dome in Florence is <b>second in size only to</b> St. Peter's Basilica in Vatican City.</p><p class="hint">second only to… = 仅次于……。佛罗伦萨圆顶的大小，仅次于梵蒂冈的圣彼得大教堂。</p></div>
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
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2><p class="hint">先猜一猜，再点数字。答对后做排序挑战。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：看懂信息图</h2>
<p class="big"><b>Understanding Infographics（理解信息图）</b>：信息图用文字 + 图片一起讲信息——照片、插图、地图、标签、说明、图表都算。看信息图有三步：① 先看标题，它讲什么；② 找标签和颜色线索；③ 只找题目问的那个数字或名字，别逐字读。</p>
<p class="big">例：下面这张时间线，标题是「世界著名圆顶」，横轴是年份。题目问哪一年，就沿着时间线找年份，再看它上面的名字。</p></div>
<div class="card"><h2>信息图 1：世界著名圆顶时间线</h2><div id="timeline"></div></div>
<div class="card"><h2>信息图 2：佛罗伦萨圆顶剖面图</h2><div id="domechart"></div>
<p class="hint">inner dome = 内层圆顶（stone 石头）· outer dome = 外层圆顶（light bricks 轻砖）· rings = 圈箍（stone, wood, iron）· machine = 吊运机器</p></div>
<div class="card"><h2>练习 1：读图回答</h2><div id="infoq"></div></div>
<div class="card"><h2>练习 2：速读挑战</h2><p class="hint">点开始，信息图显示 10 秒，消失后回答问题。</p><div id="infochallenge"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（12 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div></div>
</section>
</main>
{icons_html}
<div id="popup"><button class="x" onclick="document.getElementById('popup').style.display='none'">✕</button><div id="popbody"></div></div>
<footer style="text-align:center;color:#a08b7d;font-size:13px;padding:18px">LumiStone 光石语言学苑 · 语言之中，遇见文化根脉 / Where Language Meets Heritage</footer>
<noscript><p style="padding:16px">课文在「课文精读」页可直接阅读；练习需要开启 JavaScript。</p></noscript>
<script>
const WORDS={words_js()};
const DATA={data_js()};
const AUDIO="assets/audio/";
let cur=null;
function play(id,el){{ if(cur){{cur.pause();}} cur=new Audio(AUDIO+id+".mp3"); cur.play().catch(()=>{{}});
 document.querySelectorAll(".sent.playing").forEach(s=>s.classList.remove("playing"));
 if(el&&el.classList.contains("sent")){{el.classList.add("playing"); cur.onended=()=>el.classList.remove("playing");}} }}
let stars=JSON.parse(localStorage.getItem("ref9b_stars")||"{{}}");
function star(id){{ if(!stars[id]){{stars[id]=1; localStorage.setItem("ref9b_stars",JSON.stringify(stars)); updStars();}} }}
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
const CORE=["design","incredible","invent","lift","light","remain","solution","wide","cathedral","concrete","brick","dome","complete","inner","outer","material","ring","machine"];
const wg=document.getElementById("wordgrid");
CORE.forEach(k=>{{ const w=WORDS[k]; const d=document.createElement("div"); d.className="wcard";
 d.innerHTML="<b>"+w.word+"</b> <span class='pos'>"+w.pos+"</span><div class='gloss'>"+w.gloss+"</div><div class='fam'>"+w.family+"</div><div class='ex'>"+w.example+"</div>";
 const b1=document.createElement("button"); b1.className="speak"; b1.textContent="🔊 单词"; b1.onclick=()=>play("w_"+k);
 const b2=document.createElement("button"); b2.className="speak"; b2.textContent="🔊 例句"; b2.onclick=()=>play("x_"+k);
 d.appendChild(b1); d.appendChild(document.createTextNode(" ")); d.appendChild(b2); wg.appendChild(d); }});
mcq(document.getElementById("vocmeaning"), DATA.vocMeaning.map(v=>({{q:v[0],opts:v[1],ans:v[2]}})), "vm");
(function(){{ const c=document.getElementById("vocfill"); const bank=["cathedral","concrete","bricks","rings","materials","heavy","complete","experts"];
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
// number detective
(function(){{ const c=document.getElementById("numbers"); const opts=[16,55,115,140,1500];
 const fmt=v=>v.toLocaleString("en-US");
 DATA.numbers.forEach((s,i)=>{{ const d=document.createElement("div"); d.className="food";
  d.innerHTML=document.getElementById("icon-"+s[2]).innerHTML+"<div><b>"+s[0]+"</b><div class='grams'></div><div class='fb'></div></div>";
  const g=d.querySelector(".grams"), fb=d.querySelector(".fb"); let tried=false;
  opts.forEach(gr=>{{ const b=document.createElement("button"); b.textContent=fmt(gr);
   b.onclick=()=>{{ if(gr===s[1]){{ b.classList.add("right"); fb.textContent="✅ "+fmt(s[1])+"！"; if(!tried)star("nm"+i); play("fb_yes"); }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 不对，再猜。"; play("fb_try"); }} }};
   g.appendChild(b); }}); c.appendChild(d); }});
 const rc=document.getElementById("numrank"); const order=DATA.numbers.slice().sort((a,b)=>a[1]-b[1]).map(s=>s[0]); let pos=0, rtried=false;
 DATA.numbers.slice().sort(()=>Math.random()-0.5).forEach(s=>{{ const b=document.createElement("button"); b.className="chip"; b.textContent=s[0];
  b.onclick=()=>{{ if(s[0]===order[pos]){{ b.classList.add("used"); b.disabled=true; pos++;
    if(pos===order.length){{ document.getElementById("rankfb").textContent="✅ 排序全对！16 年最短，1,500 年最长。"; if(!rtried)star("rank"); play("fb_done"); }} }}
   else{{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); }} }};
  rc.appendChild(b); }}); }})();
// infographics (skill: Understanding Infographics)
function timelineSVG(){{ const W=680,rowH=44,H=70+8*rowH;
 let s='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%">';
 s+='<text x="340" y="28" text-anchor="middle" font-size="19" font-weight="700">Famous Domes of the World 世界著名圆顶</text>';
 s+='<text x="340" y="52" text-anchor="middle" font-size="13" fill="#666">Finished in… 建成年份（从早到晚）</text>';
 DATA.worldDomes.forEach((d,i)=>{{ const y=70+i*rowH; const bw=36+(d[3]/1900)*205;
  s+='<path d="M40 '+(y+30)+' a17 14 0 0 1 34 0z" fill="#e8875a" stroke="#b97d35" stroke-width="2"/>';
  s+='<text x="86" y="'+(y+16)+'" font-size="15" font-weight="700">'+d[0]+'</text>';
  s+='<text x="86" y="'+(y+34)+'" font-size="12.5" fill="#666">'+d[1]+'</text>';
  s+='<rect x="322" y="'+(y+6)+'" width="'+bw+'" height="20" rx="10" fill="#f2c48d" stroke="#b97d35" stroke-width="1.5"/>';
  s+='<text x="'+(330+bw)+'" y="'+(y+21)+'" font-size="14" font-weight="700" fill="#8a5a2b">'+d[2]+'</text>'; }});
 return s+'</svg>'; }}
function domeSVG(){{ return '<svg viewBox="0 0 680 360" style="width:100%">'
 +'<text x="340" y="26" text-anchor="middle" font-size="19" font-weight="700">Inside the Great Dome 圆顶里面有什么</text>'
 +'<path d="M190 320 L190 250 Q190 110 340 62 Q490 110 490 250 L490 320 Z" fill="#f7d9b0" stroke="#b97d35" stroke-width="3"/>'
 +'<path d="M235 320 L235 258 Q235 150 340 108 Q445 150 445 258 L445 320 Z" fill="#d9d9d9" stroke="#888" stroke-width="3"/>'
 +'<path d="M322 62 L340 34 L358 62 Z" fill="#e8875a" stroke="#b97d35" stroke-width="3"/>'
 +'<rect x="150" y="320" width="380" height="16" fill="#b97d35"/>'
 +'<path d="M205 300 h270M218 252 h244M262 190 h156" stroke="#8a5a2b" stroke-width="7" stroke-linecap="round"/>'
 +'<text x="120" y="150" font-size="15" font-weight="700">outer dome</text><text x="120" y="170" font-size="13" fill="#666">light bricks 轻砖</text>'
 +'<line x1="205" y1="155" x2="240" y2="170" stroke="#999" stroke-width="2"/>'
 +'<text x="462" y="205" font-size="15" font-weight="700">inner dome</text><text x="478" y="225" font-size="13" fill="#666">stone 石头</text>'
 +'<line x1="470" y1="210" x2="440" y2="215" stroke="#999" stroke-width="2"/>'
 +'<text x="462" y="292" font-size="15" font-weight="700">strong rings</text><text x="478" y="312" font-size="13" fill="#666">stone · wood · iron</text>'
 +'<line x1="470" y1="298" x2="448" y2="300" stroke="#999" stroke-width="2"/>'
 +'<path d="M92 320 V180 M92 180 h70 M140 180 v44" stroke="#457b9d" stroke-width="5" fill="none"/>'
 +'<rect x="124" y="224" width="32" height="26" fill="#a8dadc" stroke="#457b9d" stroke-width="3"/>'
 +'<text x="30" y="160" font-size="15" font-weight="700">machine</text><text x="30" y="180" font-size="13" fill="#666">吊运机器</text>'
 +'</svg>'; }}
document.getElementById("timeline").innerHTML=timelineSVG();
document.getElementById("domechart").innerHTML=domeSVG();
mcq(document.getElementById("infoq"), DATA.infoQ.map(v=>({{q:v[0],opts:v[1],ans:v[2]}})), "iq");
// timed infographic challenge
(function(){{ const c=document.getElementById("infochallenge");
 DATA.infoChallenge.forEach((v,i)=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>挑战 "+(i+1)+"</div>"; const body=document.createElement("div"); body.style.display="none";
  body.innerHTML=(i===2?domeSVG():timelineSVG()); d.appendChild(body);
  const start=document.createElement("button"); start.className="speak"; start.textContent="▶ 开始速读（10秒）"; d.appendChild(start);
  const q=document.createElement("div"); q.className="check-q"; q.textContent=v[0]; q.style.display="none"; d.appendChild(q);
  const opts=document.createElement("div"); opts.style.display="none"; d.appendChild(opts);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb); let tried=false;
  v[1].forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{{ if(o===v[2]){{ b.classList.add("right"); fb.textContent="✅ 速读成功！"; if(!tried)star("ic"+i); play("fb_yes"); body.style.display="block"; }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 回想一下：先看标题，再找标签和数字。"; play("fb_try"); }} }};
   opts.appendChild(b); }});
  start.onclick=()=>{{ body.style.display="block"; start.disabled=true; let t=10; start.textContent="速读中… "+t;
   const iv=setInterval(()=>{{ t--; start.textContent="速读中… "+t; if(t<=0){{ clearInterval(iv); body.style.display="none"; q.style.display="block"; opts.style.display="block"; start.textContent="时间到！回答问题："; }} }},1000); }};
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
