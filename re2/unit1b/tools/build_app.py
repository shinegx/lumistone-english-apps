# -*- coding: utf-8 -*-
"""Build RE2 Unit 1B app index.html from data; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 1B "Food for the Future", pp.14-15.
Transcription checked against dual-verified fingerprint in tools/source_notes.md
(27 sentences; word counts + first/last words all match)."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1b")

PASSAGE = {
 "A": [
  "In 1845, a deadly disease struck the farms of Ireland, killing all the Lumper potato plants.",
  "The death of a single crop species might not seem so important.",
  "But in Ireland, in 1845, people depended almost solely on the potato for food.",
  "The death of one species caused a terrible famine.",
  "Now, some scientists are worried that such a famine could happen again\u2014but on a much wider scale.",
 ],
 "B": [
  "Over the centuries, farmers have discovered thousands of different species of food crops.",
  "Each species has special qualities.",
  "Some can be grown in very hot or cold climates.",
  "Others are not affected by certain diseases.",
  "However, you won't find many of these species in your local supermarket.",
  "To feed the seven billion people on Earth, most farmers today are growing only species of plants that are easy to produce in large numbers.",
  "Meanwhile, thousands of other species are becoming extinct.",
 ],
 "C": [
  "For example, in the Philippines, there were once thousands of varieties of rice; now fewer than 100 are grown there.",
  "In China, 90 percent of the wheat varieties grown just a century ago have disappeared.",
  "Experts believe that over the past century, we have allowed more than half of the world's food varieties to disappear.",
 ],
 "D": [
  "One solution to this problem is to collect and preserve the seeds of as many different plant varieties as we can before they disappear.",
  "This idea was first suggested by Russian scientist Nikolay Vavilov.",
  "In the 1920s and 1930s, he collected around 400,000 seeds from five continents.",
  "More recently, others have continued the work he began.",
  "There are now around 1,700 seed banks in countries around the world.",
  "The Svalbard Global Seed Vault\u2014which preserves almost one million seed samples\u2014has one of the largest collections.",
 ],
 "E": [
  "In the U.S. state of Iowa, Diane Ott Whealy and her husband founded Heritage Farm\u2014a place where people can store and trade seeds.",
  "Initially, Ott Whealy wanted to preserve historic plant varieties, like the seeds her great-grandfather brought to the United States more than 100 years ago from Germany.",
  "But the people at Heritage Farm don't just store the seeds; they plant them.",
  "By doing this, they are reintroducing foods into the marketplace that haven't been grown for years.",
  "These food species are not just special in terms of appearance or flavor.",
  "They also offer farmers food solutions for the future, from the past.",
 ],
}
FULL = " ".join(s for p in PASSAGE.values() for s in p)

# key: (word, pos, gloss, family, tier)
WORDS = {
 "continent": ("continent", "n.", "大陆；洲", "five continents 五大洲", 1),
 "crop": ("crop", "n.", "农作物；庄稼", "food crops 食用作物", 1),
 "flavor": ("flavor", "n.", "味道；风味", "a strong flavor 浓郁的味道", 1),
 "historic": ("historic", "adj.", "有历史意义的；历史悠久的", "historic varieties 历史品种", 1),
 "produce": ("produce", "v.", "生产；出产", "produce in large numbers 大量生产", 1),
 "quality": ("quality", "n.", "特性；品质", "special qualities 特殊的特性；high-quality 高品质的", 1),
 "scale": ("scale", "n.", "规模；程度", "on a wider scale 以更大的规模", 1),
 "seed": ("seed", "n.", "种子", "seed banks 种子银行", 1),
 "suggest": ("suggest", "v.", "提出；建议", "suggest an idea 提出一个想法", 1),
 "variety": ("variety", "n.", "品种；多样性", "a wide variety of… 各种各样的……", 1),
 "species": ("species", "n.", "物种", "crop species 作物物种", 2),
 "famine": ("famine", "n.", "饥荒", "a terrible famine 可怕的饥荒", 2),
 "extinct": ("extinct", "adj.", "灭绝的", "become extinct 灭绝", 2),
 "preserve": ("preserve", "v.", "保存；保护", "preserve seeds 保存种子", 2),
 "disappear": ("disappear", "v.", "消失", "have disappeared 已经消失了", 2),
 "disease": ("disease", "n.", "疾病", "a deadly disease 致命的疾病", 2),
 "depend": ("depend", "v.", "依靠；依赖", "depend on 依靠", 2),
 "century": ("century", "n.", "世纪；一百年", "over the centuries 几个世纪以来", 2),
 "collect": ("collect", "v.", "收集", "collect seeds 收集种子", 2),
 "solution": ("solution", "n.", "解决办法", "one solution 一个解决办法；solve v. 解决", 2),
 "discover": ("discover", "v.", "发现", "discover species 发现物种", 2),
 "grow": ("grow", "v.", "种植；生长", "be grown 被种植；grow crops 种庄稼", 2),
 "local": ("local", "adj.", "当地的", "your local supermarket 你当地的超市", 2),
 "expert": ("expert", "n.", "专家", "Experts believe… 专家认为……", 2),
 "offer": ("offer", "v.", "提供", "offer solutions 提供解决办法", 2),
 "special": ("special", "adj.", "特殊的", "special qualities 特殊的特性", 2),
 "trade": ("trade", "v.", "交换；交易", "store and trade seeds 保存和交换种子", 2),
 "store": ("store", "v.", "保存；储存", "store seeds 保存种子", 2),
 "recently": ("recently", "adv.", "最近；近来", "more recently 近些年来", 2),
 "continue": ("continue", "v.", "继续", "continue the work 继续这项工作", 2),
 "deadly": ("deadly", "adj.", "致命的", "a deadly disease 致命的疾病", 3),
 "strike": ("strike", "v.", "袭击；打击（struck）", "struck the farms 袭击了农场", 3),
 "kill": ("kill", "v.", "杀死；使枯死", "killing all the plants 使所有植株枯死", 3),
 "potato": ("potato", "n.", "土豆；马铃薯", "potato plants 土豆植株", 3),
 "plant": ("plant", "n./v.", "植物；种植", "plant varieties 植物品种；plant them 把它们种下", 3),
 "death": ("death", "n.", "死亡", "the death of one species 一个物种的消亡", 3),
 "single": ("single", "adj.", "单一的；单个的", "a single crop species 单一作物物种", 3),
 "solely": ("solely", "adv.", "仅仅；只", "almost solely on… 几乎只靠……", 3),
 "scientist": ("scientist", "n.", "科学家", "science n. 科学", 3),
 "worry": ("worry", "v.", "担心", "be worried that… 担心……", 3),
 "climate": ("climate", "n.", "气候", "hot or cold climates 炎热或寒冷的气候", 3),
 "affect": ("affect", "v.", "影响", "be affected by… 受……影响", 3),
 "supermarket": ("supermarket", "n.", "超市", "in your local supermarket 在你当地的超市里", 3),
 "feed": ("feed", "v.", "喂养；供养", "feed seven billion people 供养七十亿人", 3),
 "billion": ("billion", "num.", "十亿", "seven billion 七十亿", 3),
 "meanwhile": ("meanwhile", "adv.", "与此同时", "Meanwhile, … 与此同时，……", 3),
 "rice": ("rice", "n.", "稻米；水稻", "varieties of rice 水稻品种", 3),
 "wheat": ("wheat", "n.", "小麦", "wheat varieties 小麦品种", 3),
 "allow": ("allow", "v.", "允许；容许", "have allowed…to disappear 容许……消失", 3),
 "bank": ("bank", "n.", "银行；库", "seed banks 种子银行（种子库）", 3),
 "country": ("country", "n.", "国家", "in countries around the world 在世界各国", 3),
 "sample": ("sample", "n.", "样本", "seed samples 种子样本", 3),
 "collection": ("collection", "n.", "收藏；收集品", "the largest collections 最大的收藏之一", 3),
 "found": ("found", "v.", "创办；建立", "founded Heritage Farm 创办了传承农场", 3),
 "initially": ("initially", "adv.", "最初；起初", "Initially, … 最初，……", 3),
 "bring": ("bring", "v.", "带来（brought）", "brought seeds 带来了种子", 3),
 "reintroduce": ("reintroduce", "v.", "重新引入", "reintroduce foods 重新把食物带回市场", 3),
 "marketplace": ("marketplace", "n.", "市场", "into the marketplace 进入市场", 3),
 "appearance": ("appearance", "n.", "外观；外表", "in terms of appearance 就外观而言", 3),
 "term": ("term", "n.", "方面（in terms of）", "in terms of… 就……而言", 3),
 "future": ("future", "n.", "未来", "for the future 为了未来", 3),
 "past": ("past", "n.", "过去", "from the past 来自过去", 3),
 "begin": ("begin", "v.", "开始（began）", "the work he began 他开始的工作", 3),
}
SURFACE = {  # surface form -> word key
 "deadly": "deadly", "disease": "disease", "struck": "strike",
 "killing": "kill", "potato": "potato", "plants": "plant",
 "death": "death", "single": "single", "crop": "crop",
 "species": "species", "depended": "depend", "solely": "solely",
 "famine": "famine", "scientists": "scientist", "worried": "worry",
 "scale": "scale", "centuries": "century", "discovered": "discover",
 "qualities": "quality", "grown": "grow", "climates": "climate",
 "affected": "affect", "diseases": "disease", "local": "local",
 "supermarket": "supermarket", "feed": "feed", "billion": "billion",
 "growing": "grow", "produce": "produce", "meanwhile": "meanwhile",
 "extinct": "extinct", "varieties": "variety", "rice": "rice",
 "wheat": "wheat", "disappeared": "disappear", "experts": "expert",
 "allowed": "allow", "disappear": "disappear", "solution": "solution",
 "collect": "collect", "preserve": "preserve", "seeds": "seed",
 "suggested": "suggest", "scientist": "scientist",
 "collected": "collect", "continents": "continent",
 "recently": "recently", "continued": "continue", "began": "begin",
 "banks": "bank", "countries": "country", "preserves": "preserve",
 "samples": "sample", "collections": "collection",
 "founded": "found", "store": "store", "trade": "trade",
 "initially": "initially", "historic": "historic", "plant": "plant",
 "brought": "bring", "plant": "plant", "reintroducing": "reintroduce",
 "marketplace": "marketplace", "special": "special", "terms": "term",
 "appearance": "appearance", "flavor": "flavor", "offer": "offer",
 "solutions": "solution", "future": "future", "past": "past",
 "crops": "crop",
}

MAIN_IDEAS = {  # paragraph -> (options, answer word)
 "A": (["A potato disease caused a famine in Ireland, and scientists fear a bigger one.", "Irish farmers grew many kinds of potatoes.", "Scientists study potatoes in Ireland today."], "A potato disease caused a famine in Ireland, and scientists fear a bigger one."),
 "B": (["Farmers grow only a few crop species, while many others are dying out.", "Supermarkets sell thousands of species.", "All species grow well in every climate."], "Farmers grow only a few crop species, while many others are dying out."),
 "C": (["Many food varieties have already disappeared.", "China grows more wheat than before.", "Rice is grown only in the Philippines."], "Many food varieties have already disappeared."),
 "D": (["Seed banks collect and preserve seeds to save varieties.", "Vavilov worked in the Svalbard vault.", "Seed banks are too expensive."], "Seed banks collect and preserve seeds to save varieties."),
 "E": (["Heritage Farm stores seeds and plants them to bring old foods back.", "Heritage Farm sells potatoes from Ireland.", "Old foods taste bad."], "Heritage Farm stores seeds and plants them to bring old foods back."),
}

# Reading Skill: Identifying the Purpose of Paragraphs (newly written options)
PURPOSES = {  # paragraph -> (options, answer word)
 "A": (["to give historical background", "to present a conclusion", "to report statistics"], "to give historical background"),
 "B": (["to describe a problem", "to offer a solution", "to give an example"], "to describe a problem"),
 "C": (["to report data as evidence", "to introduce a new topic", "to argue the other side"], "to report data as evidence"),
 "D": (["to describe a solution", "to summarize the passage", "to describe a problem"], "to describe a solution"),
 "E": (["to give an additional example", "to report data", "to present an argument"], "to give an additional example"),
}

# vocab meaning-in-sentence: (sentence with ___, options, answer word, evidence in passage or None)
VOC_MEANING = [
 ("The death of one species caused a terrible ___.", ["famine", "quality", "scale"], "famine", "caused a terrible famine"),
 ("A famine could happen again, but on a much wider ___.", ["scale", "flavor", "crop"], "scale", "on a much wider scale"),
 ("Each species has special ___.", ["qualities", "seeds", "continents"], "qualities", "Each species has special qualities"),
 ("Farmers grow species that are easy to ___ in large numbers.", ["produce", "preserve", "suggest"], "produce", "easy to produce in large numbers"),
 ("This idea was first ___ by Nikolay Vavilov.", ["suggested", "collected", "founded"], "suggested", "was first suggested by Russian scientist Nikolay Vavilov"),
 ("He collected seeds from five ___.", ["continents", "supermarkets", "climates"], "continents", "from five continents"),
 ("She wanted to preserve ___ plant varieties.", ["historic", "local", "extinct"], "historic", "preserve historic plant varieties"),
 ("These species are special in terms of appearance or ___.", ["flavor", "seed", "scale"], "flavor", "in terms of appearance or flavor"),
]
VOC_FILL = [  # (sentence, answer word) word bank below
 ("The death of a single ___ species might not seem important.", "crop"),
 ("People ___ almost solely on the potato for food.", "depended"),
 ("Thousands of other species are becoming ___.", "extinct"),
 ("There were once thousands of ___ of rice.", "varieties"),
 ("One solution is to collect and ___ the seeds.", "preserve"),
 ("Collect the seeds before they ___.", "disappear"),
 ("One ___ to this problem is to collect seeds.", "solution"),
 ("A ___ is the part of a plant from which a new plant grows.", "seed"),
]
VOC_MATCH = [  # (word, definition)
 ("continent", "a large land mass made up of countries"),
 ("seed", "the part of a plant from which a new plant grows"),
 ("flavor", "how something tastes"),
 ("historic", "important to the past"),
 ("variety", "a range of different types"),
 ("scale", "the size or extent of something"),
]
CHUNKS = [  # (sentence id, chunks, explanation)
 ("a1", ["In 1845,", "a deadly disease struck the farms of Ireland,", "killing all the Lumper potato plants."],
  "killing… 是现在分词短语，表示结果（导致……全部枯死）；struck 是 strike 的过去式（袭击）。"),
 ("a5", ["Now, some scientists are worried", "that such a famine could happen again\u2014", "but on a much wider scale."],
  "be worried that… = 担心……；such a famine = 这样的饥荒；on a wider scale = 以更大的规模。"),
 ("b6", ["To feed the seven billion people on Earth,", "most farmers today are growing only species of plants", "that are easy to produce in large numbers."],
  "To feed… 是不定式表目的（为了供养……）；that are easy… 是定语从句修饰 species；be easy to do = 容易做。"),
 ("c1", ["For example, in the Philippines,", "there were once thousands of varieties of rice;", "now fewer than 100 are grown there."],
  "分号连接两个对比的句子：过去有几千种，现在不到 100 种；are grown 是被动语态（被种植）。"),
 ("d1", ["One solution to this problem is", "to collect and preserve the seeds", "of as many different plant varieties as we can", "before they disappear."],
  "as many…as we can = 尽可能多的……；before they disappear = 在它们消失之前（before 引导时间状语从句）。"),
 ("d6", ["The Svalbard Global Seed Vault\u2014", "which preserves almost one million seed samples\u2014", "has one of the largest collections."],
  "破折号中间是非限制性定语从句，补充说明这个保险库保存了近一百万份种子样本；one of the largest = 最大的……之一。"),
 ("e4", ["By doing this,", "they are reintroducing foods into the marketplace", "that haven't been grown for years."],
  "By doing this = 通过这样做；that haven't been grown for years 是定语从句修饰 foods（多年未被种植的食物），是现在完成时的被动语态。"),
]
READ_Q = [  # (type, question, options, answer word, evidence)
 ("GIST 主旨", "What is the passage mainly about?",
  ["People are working to save food varieties before they disappear.", "How to grow potatoes in Ireland.", "The best foods to sell in supermarkets."],
  "People are working to save food varieties before they disappear.", None),
 ("DETAIL 细节", "Why did the potato disease cause a famine in Ireland?",
  ["People depended almost solely on the potato for food.", "The disease killed all the farmers.", "Ireland had no supermarkets."],
  "People depended almost solely on the potato for food.", "people depended almost solely on the potato for food"),
 ("DETAIL 细节", "Why do most farmers grow only some species?",
  ["They are easy to produce in large numbers.", "They taste better than other species.", "Seed banks ask them to."],
  "They are easy to produce in large numbers.", "easy to produce in large numbers"),
 ("SCANNING 扫描", "How many rice varieties are grown in the Philippines now?",
  ["Fewer than 100.", "Thousands.", "Around 1,700."],
  "Fewer than 100.", "fewer than 100 are grown there"),
 ("SCANNING 扫描", "How many seeds did Vavilov collect?",
  ["Around 400,000.", "Almost one million.", "Around 1,700."],
  "Around 400,000.", "collected around 400,000 seeds"),
 ("SCANNING 扫描", "How many seed banks are there around the world now?",
  ["Around 1,700.", "Fewer than 100.", "Around 400,000."],
  "Around 1,700.", "around 1,700 seed banks"),
 ("DETAIL 细节", "What does Heritage Farm do with seeds?",
  ["It stores them and plants them.", "It only stores them.", "It sells them to supermarkets."],
  "It stores them and plants them.", "don't just store the seeds; they plant them"),
 ("VOCAB 词义", "In paragraph B, \"extinct\" is closest in meaning to ___.",
  ["no longer existing", "very common", "growing fast"], "no longer existing", "are becoming extinct"),
 ("REFERENCE 指代", "In paragraph E, \"By doing this\" — \"this\" refers to ___.",
  ["planting the seeds", "storing the seeds", "trading the seeds"],
  "planting the seeds", "they plant them"),
 ("DETAIL 细节", "Why are historic food species special?",
  ["They may offer food solutions for the future.", "They are easy to produce in large numbers.", "They grow in every climate."],
  "They may offer food solutions for the future.", "offer farmers food solutions for the future"),
]
NUMBERS = [  # (label, value, icon id)
 ("Rice varieties grown in the Philippines today (fewer than ___)", 100, "rice"),
 ("Seed banks around the world today (around ___)", 1700, "bank"),
 ("Seeds Vavilov collected (around ___)", 400000, "seedbag"),
 ("Seed samples in the Svalbard vault (almost ___)", 1000000, "vault"),
 ("People on Earth to feed (___ billion)", 7000000000, "people"),
]
SELF_Q = [  # (question, options, answer word, evidence)
 ("In 1845, a disease killed all the ___ potato plants in Ireland.", ["Lumper", "rice", "wheat"], "Lumper", "killing all the Lumper potato plants"),
 ("People in Ireland depended almost solely on ___ for food.", ["the potato", "rice", "seeds"], "the potato", "depended almost solely on the potato for food"),
 ("Most farmers grow species that are easy to ___.", ["produce in large numbers", "preserve", "trade"], "produce in large numbers", "easy to produce in large numbers"),
 ("Thousands of other species are becoming ___.", ["extinct", "historic", "local"], "extinct", "are becoming extinct"),
 ("In China, ___ of wheat varieties have disappeared.", ["90 percent", "fewer than 100", "half"], "90 percent", "90 percent of the wheat varieties"),
 ("Experts believe more than ___ of the world's food varieties have disappeared.", ["half", "90 percent", "100"], "half", "more than half of the world's food varieties"),
 ("Vavilov collected seeds from ___ continents.", ["five", "seven", "two"], "five", "from five continents"),
 ("The Svalbard vault preserves almost ___ seed samples.", ["one million", "1,700", "400,000"], "one million", "almost one million seed samples"),
 ("Heritage Farm is in the U.S. state of ___.", ["Iowa", "Germany", "Norway"], "Iowa", "In the U.S. state of Iowa"),
 ("Heritage Farm does not just store seeds; it also ___ them.", ["plants", "sells", "eats"], "plants", "they plant them"),
 ("How many seed banks are there around the world?", ["Around 1,700.", "Around 100.", "Around 400,000."], "Around 1,700.", "around 1,700 seed banks"),
 ("Which number is the largest?", ["7 billion people", "400,000 seeds", "1,700 seed banks"], "7 billion people", "seven billion people"),
]
PATTERNS = [  # (pattern, gloss, example from text)
 ("depend on", "依靠；依赖", "People depended almost solely on the potato for food."),
 ("be worried that…", "担心……", "Scientists are worried that such a famine could happen again."),
 ("on a wider scale", "以更大的规模", "It could happen again, but on a much wider scale."),
 ("as many…as we can", "尽可能多的……", "Collect the seeds of as many varieties as we can."),
 ("be easy to do", "容易做……", "Species that are easy to produce in large numbers."),
 ("in terms of", "就……而言", "Special in terms of appearance or flavor."),
 ("not just…; also…", "不只是……；还……", "They don't just store the seeds; they plant them."),
 ("one of the largest", "最大的……之一", "It has one of the largest collections."),
]

# ---------- answer verification ----------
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
    for p, (opts, ans) in PURPOSES.items(): ans_check(opts, ans, f"purpose-{p}")
    for i, (s, opts, ans, ev) in enumerate(VOC_MEANING):
        ans_check(opts, ans, f"vocmeaning-{i}"); ev_check(ev, f"vocmeaning-{i}")
    bank = ["crop", "depended", "extinct", "varieties", "preserve", "disappear", "solution", "seed"]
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
        joined = " ".join(chunks).replace("\u2014 ", "\u2014")
        assert joined == sent_by_id[sid], f"chunks mismatch {sid}: {joined!r} vs {sent_by_id[sid]!r}"
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    vals = sorted(v for _, v, _ in NUMBERS)
    assert vals == [100, 1700, 400000, 1000000, 7000000000], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        if key: assert key in WORDS, (surf, key)
    # fingerprint check vs source_notes.md (words, first, last)
    FP = {"a1":(16,"In","plants"),"a2":(12,"The","important"),"a3":(14,"But","food"),"a4":(9,"The","famine"),"a5":(17,"Now","scale"),
          "b1":(13,"Over","crops"),"b2":(5,"Each","qualities"),"b3":(10,"Some","climates"),"b4":(7,"Others","diseases"),"b5":(12,"However","supermarket"),"b6":(25,"To","numbers"),"b7":(8,"Meanwhile","extinct"),
          "c1":(20,"For","there"),"c2":(15,"In","disappeared"),"c3":(20,"Experts","disappear"),
          "d1":(24,"One","disappear"),"d2":(10,"This","Vavilov"),"d3":(13,"In","continents"),"d4":(9,"More","began"),"d5":(12,"There","world"),"d6":(16,"The","collections"),
          "e1":(23,"In","seeds"),"e2":(26,"Initially","Germany"),"e3":(14,"But","them"),"e4":(16,"By","years"),"e5":(13,"These","flavor"),"e6":(12,"They","past")}
    for sid, (n, f, l) in FP.items():
        toks = sent_by_id[sid].split()
        assert len(toks) == n, (sid, len(toks), n)
        assert toks[0].strip(",") == f, (sid, toks[0], f)
        assert toks[-1].strip(".") == l, (sid, toks[-1], l)
    rep["fingerprint"] = "27/27 sentences match source_notes.md fingerprint"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,", len(rep["answer_words"]), "answer words, fingerprint 27/27")
    return rep

ICONS = {
 "rice": '<svg viewBox="0 0 100 100"><path d="M15 45h70c0 22-14 36-35 36S15 67 15 45z" fill="#4dabf7" stroke="#1971c2" stroke-width="4"/><ellipse cx="50" cy="45" rx="35" ry="8" fill="#fff" stroke="#1971c2" stroke-width="3"/><path d="M30 42c6-8 14-10 20-6M48 40c6-8 14-10 20-6" stroke="#ffd166" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "bank": '<svg viewBox="0 0 100 100"><path d="M50 12L12 34h76z" fill="#ffd166" stroke="#b97d35" stroke-width="4"/><rect x="20" y="42" width="8" height="30" fill="#ffe9a8" stroke="#b97d35" stroke-width="3"/><rect x="46" y="42" width="8" height="30" fill="#ffe9a8" stroke="#b97d35" stroke-width="3"/><rect x="72" y="42" width="8" height="30" fill="#ffe9a8" stroke="#b97d35" stroke-width="3"/><rect x="14" y="74" width="72" height="8" fill="#ffd166" stroke="#b97d35" stroke-width="3"/><path d="M50 24c3 4 3 7 0 10-3-3-3-6 0-10z" fill="#57a773"/></svg>',
 "seedbag": '<svg viewBox="0 0 100 100"><path d="M35 22h30l4 10c8 6 12 16 12 28 0 18-13 28-31 28S19 78 19 60c0-12 4-22 12-28z" fill="#e8b06a" stroke="#b97d35" stroke-width="4"/><rect x="33" y="14" width="34" height="10" rx="3" fill="#c96f2e"/><path d="M50 44c4 6 4 11 0 16-4-5-4-10 0-16z" fill="#57a773"/><path d="M50 60v12" stroke="#35704a" stroke-width="3"/></svg>',
 "vault": '<svg viewBox="0 0 100 100"><path d="M10 88L38 30l14 20 10-12 28 50z" fill="#a8dadc" stroke="#457b9d" stroke-width="4"/><rect x="42" y="58" width="20" height="30" rx="3" fill="#457b9d" stroke="#1d3557" stroke-width="3"/><circle cx="52" cy="72" r="4" fill="#ffd166"/><path d="M38 30l6 8-6 4-6-4z" fill="#fff"/></svg>',
 "people": '<svg viewBox="0 0 100 100"><circle cx="30" cy="34" r="10" fill="#ff8fab" stroke="#d65d82" stroke-width="3"/><circle cx="52" cy="28" r="12" fill="#ffd166" stroke="#b97d35" stroke-width="3"/><circle cx="74" cy="34" r="10" fill="#4dabf7" stroke="#1971c2" stroke-width="3"/><path d="M14 78c0-12 7-18 16-18s16 6 16 18M34 82c0-14 8-22 18-22s18 8 18 22M58 78c0-12 7-18 16-18s16 6 16 18" fill="none" stroke="#666" stroke-width="4" stroke-linecap="round"/></svg>',
 "potato": '<svg viewBox="0 0 100 100"><ellipse cx="50" cy="56" rx="30" ry="24" fill="#d9a05b" stroke="#a66a2e" stroke-width="4"/><circle cx="40" cy="48" r="3" fill="#a66a2e"/><circle cx="58" cy="60" r="3" fill="#a66a2e"/><circle cx="52" cy="44" r="2.5" fill="#a66a2e"/><path d="M50 32c0-8 4-14 12-16-1 8-5 13-12 16z" fill="#57a773" stroke="#35704a" stroke-width="3"/></svg>',
 "wheat": '<svg viewBox="0 0 100 100"><path d="M50 88V40" stroke="#b97d35" stroke-width="4"/><path d="M50 44c-10 0-16-7-16-16 10 0 16 7 16 16zM50 44c10 0 16-7 16-16-10 0-16 7-16 16zM50 60c-10 0-16-7-16-16 10 0 16 7 16 16zM50 60c10 0 16-7 16-16-10 0-16 7-16 16zM50 34c0-10 3-16 8-20 3 8 0 16-8 20z" fill="#ffd166" stroke="#b97d35" stroke-width="3"/></svg>',
 "seed": '<svg viewBox="0 0 100 100"><path d="M50 86c-14-8-20-24-14-40 4-12 16-20 30-22-1 16-6 28-16 34" fill="#8fd18f" stroke="#35704a" stroke-width="4"/><path d="M50 86c2-16 8-30 16-38" stroke="#35704a" stroke-width="3" fill="none"/><path d="M30 88h40" stroke="#b97d35" stroke-width="4" stroke-linecap="round"/></svg>',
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
        "patterns": PATTERNS, "purposes": PURPOSES,
        "mainIdeas": {k: v for k, v in MAIN_IDEAS.items()},
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fff7ed;color:#33302b}
header{background:linear-gradient(135deg,#8fd18f,#ffd166);color:#274029;padding:18px 16px 12px;text-align:center}
header h1{margin:0;font-size:24px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #57a773;background:#eef7ee;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#57a773;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#57a773;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#57a773;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#d3f9d8}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px}
.opt{display:block;width:100%;text-align:left;background:#f4fbf4;border:2px solid #a9d8a9;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#57a773}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.wcard{background:#fff;border:2px solid #cdeac0;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#57a773;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.chip{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}
.chip.used{opacity:.35}.chip.sel{background:#4dabf7;color:#fff}
.built{min-height:44px;background:#f4fbf4;border:2px dashed #a9d8a9;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.food{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.food svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#f4fbf4;border:2px solid #a9d8a9;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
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
<title>Reading Explorer 2 · Unit 1B — Food for the Future</title><style>{CSS}</style></head>
<body>
<header><h1>🌱 Food for the Future</h1><p>Reading Explorer 2 · Unit 1B · Food and Health</p>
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
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2><p class="hint">先猜一猜，再点数字。答对后做排序挑战。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：判断段落的作用</h2>
<p class="big"><b>Identifying the Purpose of Paragraphs（判断段落作用）</b>：每段都有自己的"工作"。常见的段落作用有：提供背景、描述问题、报告数据作证据、提出解决办法、举例说明、得出结论。读的时候问自己：这一段在整篇文章里干什么？</p>
<p class="big">例：Paragraph C 全是数字（100、90 percent、more than half），它的作用就是<b>报告数据</b>，用证据证明问题严重。</p></div>
<div class="card"><h2>练习 1：每段的作用是什么？</h2><div id="purposes"></div></div>
<div class="card"><h2>练习 2：速判挑战</h2><p class="hint">点开始，段落显示 10 秒，消失后选它的作用。</p><div id="skim"></div></div>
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
let stars=JSON.parse(localStorage.getItem("re2u1b_stars")||"{{}}");
function star(id){{ if(!stars[id]){{stars[id]=1; localStorage.setItem("re2u1b_stars",JSON.stringify(stars)); updStars();}} }}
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
const CORE=["continent","crop","flavor","historic","produce","quality","scale","seed","suggest","variety","species","famine","extinct","preserve","disappear","disease","depend","century","collect","solution"];
const wg=document.getElementById("wordgrid");
CORE.forEach(k=>{{ const w=WORDS[k]; const d=document.createElement("div"); d.className="wcard";
 d.innerHTML="<b>"+w.word+"</b> <span class='pos'>"+w.pos+"</span><div class='gloss'>"+w.gloss+"</div><div class='fam'>"+w.family+"</div><div class='ex'>"+w.example+"</div>";
 const b1=document.createElement("button"); b1.className="speak"; b1.textContent="🔊 单词"; b1.onclick=()=>play("w_"+k);
 const b2=document.createElement("button"); b2.className="speak"; b2.textContent="🔊 例句"; b2.onclick=()=>play("x_"+k);
 d.appendChild(b1); d.appendChild(document.createTextNode(" ")); d.appendChild(b2); wg.appendChild(d); }});
mcq(document.getElementById("vocmeaning"), DATA.vocMeaning.map(v=>({{q:v[0],opts:v[1],ans:v[2]}})), "vm");
(function(){{ const c=document.getElementById("vocfill"); const bank=["crop","depended","extinct","varieties","preserve","disappear","solution","seed"];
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
(function(){{ const c=document.getElementById("numbers"); const opts=[100,1700,400000,1000000,7000000000];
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
    if(pos===order.length){{ document.getElementById("rankfb").textContent="✅ 排序全对！100 最小，七十亿人最大。"; if(!rtried)star("rank"); play("fb_done"); }} }}
   else{{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); }} }};
  rc.appendChild(b); }}); }})();
// paragraph purposes
(function(){{ const c=document.getElementById("purposes");
 Object.keys(DATA.purposes).forEach(p=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>Paragraph "+p+"：这一段的作用是？</div>"; const fb=document.createElement("div"); fb.className="fb"; let tried=false;
  DATA.purposes[p][0].forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{{ if(o===DATA.purposes[p][1]){{ b.classList.add("right"); fb.textContent="✅ 判断正确！"; if(!tried)star("pp"+p); play("fb_yes"); }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 想想这一段在整篇文章里干什么。"; play("fb_try"); }} }};
   d.appendChild(b); }}); d.appendChild(fb); c.appendChild(d); }}); }})();
// timed purpose challenge
(function(){{ const c=document.getElementById("skim");
 ["B","D","E"].forEach(p=>{{ const d=document.createElement("div"); d.className="card";
  d.innerHTML="<div class='check-q'>Paragraph "+p+"</div>"; const body=document.createElement("div"); body.className="ptext"; body.style.display="none";
  body.textContent=DATA.passage[p].join(" "); d.appendChild(body);
  const start=document.createElement("button"); start.className="speak"; start.textContent="▶ 开始速判（10秒）"; d.appendChild(start);
  const opts=document.createElement("div"); opts.style.display="none"; d.appendChild(opts);
  const fb=document.createElement("div"); fb.className="fb"; d.appendChild(fb); let tried=false;
  DATA.purposes[p][0].forEach(o=>{{ const b=document.createElement("button"); b.className="opt"; b.textContent=o;
   b.onclick=()=>{{ if(o===DATA.purposes[p][1]){{ b.classList.add("right"); fb.textContent="✅ 速判成功！"; if(!tried)star("sk"+p); play("fb_yes"); body.style.display="block"; }}
    else{{ b.classList.add("wrong"); tried=true; fb.textContent="❌ 想想这一段在干什么：讲背景、摆问题、给数据、给办法，还是举例子？"; play("fb_try"); }} }};
   opts.appendChild(b); }});
  start.onclick=()=>{{ body.style.display="block"; start.disabled=true; let t=10; start.textContent="速判中… "+t;
   const iv=setInterval(()=>{{ t--; start.textContent="速判中… "+t; if(t<=0){{ clearInterval(iv); body.style.display="none"; opts.style.display="block"; start.textContent="时间到！选作用："; }} }},1000); }};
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
