# -*- coding: utf-8 -*-
"""Build RE2 Unit 3B app index.html; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 3B "Who Killed the Iceman?" (SB pp.46-48).
Sources and uncertainties: see source_notes.md.
Shuffle: Fisher-Yates at render time for EVERY choice item; answer judged by
option identity/text, never stored position. Stored order also varied."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3b")

PASSAGE = {
 "A": [
  "In 1991, high in the mountains of Europe, hikers made a shocking discovery: a dead man partly frozen in the ice.",
  "The police investigation soon became a scientific one.",
  "Carbon dating indicated that the man died over 5,300 years ago.",
  "Today, he is known as the Iceman and nicknamed \u201c\u00d6tzi\u201d for the \u00d6tztal Alps where he was found.",
  "Kept in perfect condition by the ice, he is the oldest complete human body found on Earth.",
 ],
 "B": [
  "Scientists believe \u00d6tzi was an important person in his village.",
  "Examinations of his teeth and skull tell us he was in his mid-forties when he died.",
  "The things he carried also tell us about who he was.",
  "His knife was made of stone, but he carried a copper ax.",
  "This was a valuable tool in \u00d6tzi's time and suggests that he may have been a local leader.",
  "A fire-starting kit was discovered with him, so we know he could make fire.",
  "And the food he ate and carried enabled scientists to know exactly where in Italy he lived\u2014a village down in the valley.",
 ],
 "C": [
  "But why did \u00d6tzi die in such a high and icy place?",
  "There have been many theories.",
  "Some said he was a lost shepherd.",
  "Others thought he was killed in a religious ceremony.",
  "But these ideas were highly debatable.",
 ],
 "D": [
  "Over the years, tiny scientific discoveries have led to great changes in our understanding of \u00d6tzi's story.",
  "\u201c[Once], the story was that he fled up there and walked around in the snow and probably died of exposure,\u201d said scientist Klaus Oeggl.",
  "\u201cNow it's all changed. . . . It's more like a . . . crime scene.\u201d",
 ],
 "E": [
  "In fact, the newest scientific information indicates \u00d6tzi was cruelly murdered.",
  "In June 2001, an X-ray of the body showed a small dark shape beneath \u00d6tzi's left shoulder.",
  "It was the stone head of an arrow that had hit him from behind.",
  "CT scans showed that this caused an injury that killed him very quickly.",
 ],
 "F": [
  "Then, in 2003, an Australian scientist discovered the blood of four other people on \u00d6tzi's clothes.",
  "Was \u00d6tzi killed in a bloody fight?",
  "It isn't likely, as \u00d6tzi's other injuries, on his hand and head, had already started to close.",
  "This may mean there had been a fight, but it happened much earlier.",
 ],
 "G": [
  "Perhaps \u00d6tzi was being chased when he died?",
  "In 2010, scientists took the mummy out of the cold and examined him again.",
  "They discovered that just before his death, he had a big meal of bread and goat meat.",
  "Would someone being chased stop to eat a large meal?",
  "The scientists don't think so.",
  "More likely, he was attacked while resting.",
  "He may have thought he had escaped and was safe.",
  "Today, the research continues, proving some theories false while opening the door to others.",
  "\u00d6tzi, it seems, has more to tell us about his life and the time in which he lived.",
 ],
}
HEADINGS = {"A": "A Body in the Mountains", "B": "Who Was the Iceman?",
            "C": "Clues to an Ancient Murder", "E": "A Bloody Discovery"}
CAPTIONS = []

WORDS = {
 "frozen": ("frozen", "adj.", "冻住的；冰冻的", "partly frozen in the ice 部分冻在冰里；freeze v. 结冰", 1),
 "indicated": ("indicated", "v.", "表明；显示", "Carbon dating indicated that… 碳定年表明……；indicate v. 表明", 1),
 "enabled": ("enabled", "v.", "使能够；使成为可能", "enabled scientists to know 使科学家能够知道；enable sb. to do sth.", 1),
 "fled": ("fled", "v.", "逃跑了（flee 的过去式）", "he fled up there 他逃到了上面；flee v. 逃跑", 1),
 "cruelly": ("cruelly", "adv.", "残忍地", "was cruelly murdered 被残忍地谋杀；cruel adj. 残忍的", 1),
 "beneath": ("beneath", "prep.", "在……下面", "beneath \u00d6tzi's left shoulder 在奥茨左肩下面", 1),
 "likely": ("likely", "adj./adv.", "可能的；很可能", "It isn't likely. 这不太可能。More likely, … 更可能的是……", 1),
 "chased": ("chased", "v.", "被追赶", "was being chased 正被人追赶；chase v. 追赶", 1),
 "attacked": ("attacked", "v.", "被攻击", "he was attacked while resting 他在休息时遭到攻击；attack v. 攻击", 1),
 "leader": ("leader", "n.", "首领；领导者", "a local leader 当地首领；lead v. 领导", 1),
 "shocking": ("shocking", "adj.", "令人震惊的", "a shocking discovery 一个令人震惊的发现；shock n./v. 震惊", 2),
 "investigation": ("investigation", "n.", "调查", "The police investigation 警方的调查；investigate v. 调查", 2),
 "condition": ("condition", "n.", "状况；状态", "in perfect condition 保存完好", 2),
 "complete": ("complete", "adj.", "完整的", "the oldest complete human body 最古老的完整人体", 2),
 "suggests": ("suggests", "v.", "暗示；表明", "suggests that he may have been a local leader 表明他可能曾是当地首领；suggest v. 暗示", 2),
 "valuable": ("valuable", "adj.", "贵重的；有价值的", "a valuable tool 一件贵重的工具；value n. 价值", 2),
 "important": ("important", "adj.", "重要的", "an important person in his village 他村子里的重要人物", 2),
 "theory": ("theory", "n.", "理论；说法", "many theories 许多说法；theories 复数", 2),
 "shepherd": ("shepherd", "n.", "牧羊人（课文小注：照看羊群的人）", "a lost shepherd 一个迷路的牧羊人", 2),
 "ceremony": ("ceremony", "n.", "仪式", "a religious ceremony 宗教仪式", 2),
 "hiker": ("hiker", "n.", "徒步旅行者", "hikers made a shocking discovery 徒步者有了惊人发现", 3),
 "discovery": ("discovery", "n.", "发现", "a shocking discovery 惊人的发现；discover v. 发现", 3),
 "scientific": ("scientific", "adj.", "科学的", "a scientific one 一次科学调查；science n. 科学", 3),
 "nicknamed": ("nicknamed", "v.", "被昵称为", "nicknamed \u201c\u00d6tzi\u201d 被昵称为“奥茨”", 3),
 "perfect": ("perfect", "adj.", "完美的；完好的", "in perfect condition 保存完好", 3),
 "forties": ("forties", "n.", "四十多岁", "in his mid-forties 四十多岁；mid-forties 四十五岁左右", 3),
 "examination": ("examination", "n.", "检查；检验", "Examinations of his teeth and skull 对他牙齿和头骨的检查", 3),
 "skull": ("skull", "n.", "头骨", "his teeth and skull 他的牙齿和头骨", 3),
 "knife": ("knife", "n.", "刀", "His knife was made of stone. 他的刀是石头做的。", 3),
 "copper": ("copper", "n.", "铜（课文小注：一种柔软的红棕色金属）", "a copper ax 一把铜斧", 3),
 "ax": ("ax", "n.", "斧头", "he carried a copper ax 他带着一把铜斧", 3),
 "exactly": ("exactly", "adv.", "确切地；正好", "know exactly where in Italy he lived 确切知道他住在意大利哪里", 3),
 "village": ("village", "n.", "村庄", "a village down in the valley 山谷里的一个村庄", 3),
 "valley": ("valley", "n.", "山谷", "down in the valley 在下面的山谷里", 3),
 "religious": ("religious", "adj.", "宗教的", "a religious ceremony 宗教仪式；religion n. 宗教", 3),
 "debatable": ("debatable", "adj.", "有争议的", "highly debatable 很有争议；debate v./n. 辩论", 3),
 "tiny": ("tiny", "adj.", "微小的", "tiny scientific discoveries 微小的科学发现", 3),
 "understanding": ("understanding", "n.", "理解；认识", "our understanding of \u00d6tzi's story 我们对奥茨故事的认识", 3),
 "exposure": ("exposure", "n.", "暴露于严寒（课文小注：严寒天气对身体的伤害）", "died of exposure 死于严寒暴露", 3),
 "scientist": ("scientist", "n.", "科学家", "said scientist Klaus Oeggl 科学家克劳斯·厄格尔说", 3),
 "crime": ("crime", "n.", "犯罪；罪案", "a crime scene 犯罪现场", 3),
 "murder": ("murder", "n./v.", "谋杀", "was cruelly murdered 被残忍谋杀", 3),
 "arrow": ("arrow", "n.", "箭", "the stone head of an arrow 石箭头", 3),
 "injury": ("injury", "n.", "伤；伤害", "caused an injury 造成了伤害；injuries 复数", 3),
 "blood": ("blood", "n.", "血", "the blood of four other people 另外四个人的血", 3),
 "clothes": ("clothes", "n.", "衣服", "on \u00d6tzi's clothes 在奥茨的衣服上", 3),
 "meal": ("meal", "n.", "一餐；饭", "a big meal of bread and goat meat 一顿面包加山羊肉的大餐", 3),
 "goat": ("goat", "n.", "山羊", "goat meat 山羊肉", 3),
 "escaped": ("escaped", "v.", "逃脱了", "he had escaped 他已经逃脱了；escape v. 逃脱", 3),
 "research": ("research", "n.", "研究", "the research continues 研究还在继续", 3),
}
SURFACE = {
 "hikers": "hiker", "shocking": "shocking", "discovery": "discovery",
 "frozen": "frozen", "investigation": "investigation", "scientific": "scientific",
 "indicated": "indicated", "nicknamed": "nicknamed", "perfect": "perfect",
 "condition": "condition", "complete": "complete", "important": "important", "village": "village",
 "examinations": "examination", "skull": "skull", "forties": "forties",
 "knife": "knife", "copper": "copper", "ax": "ax", "valuable": "valuable",
 "suggests": "suggests", "leader": "leader", "exactly": "exactly",
 "enabled": "enabled", "village": "village", "valley": "valley",
 "theories": "theory", "shepherd": "shepherd", "religious": "religious",
 "ceremony": "ceremony", "debatable": "debatable", "tiny": "tiny",
 "discoveries": "discovery", "understanding": "understanding", "fled": "fled",
 "exposure": "exposure", "scientist": "scientist", "crime": "crime",
 "indicates": "indicated", "cruelly": "cruelly", "murdered": "murder",
 "beneath": "beneath", "arrow": "arrow", "injury": "injury",
 "blood": "blood", "clothes": "clothes", "likely": "likely",
 "injuries": "injury", "chased": "chased", "meal": "meal", "goat": "goat",
 "attacked": "attacked", "escaped": "escaped", "research": "research",
}
CORE = ["frozen", "indicated", "enabled", "fled", "cruelly", "beneath",
        "likely", "chased", "attacked", "leader",
        "shocking", "investigation", "condition", "complete", "suggests",
        "valuable", "important", "theory", "shepherd", "ceremony"]
EXAMPLES = {
 "frozen": "The lake is frozen in winter.",
 "indicated": "The sign indicated the way to the village.",
 "enabled": "The map enabled us to find the mountain path.",
 "fled": "The cat fled when it saw the dog.",
 "cruelly": "Do not treat animals cruelly.",
 "beneath": "The cat is sleeping beneath the table.",
 "likely": "It is likely to rain this afternoon.",
 "chased": "The dog chased the ball across the field.",
 "attacked": "The wolf attacked the sheep at night.",
 "leader": "She is the leader of our team.",
 "shocking": "The news was shocking to everyone.",
 "investigation": "The police investigation took two months.",
 "condition": "The old house is still in good condition.",
 "complete": "Please write your complete name here.",
 "suggests": "The dark clouds suggest that rain is coming.",
 "valuable": "This old coin is very valuable.",
 "important": "He is an important person in his village.",
 "theory": "There are many theories about the mystery.",
 "shepherd": "The shepherd looks after sheep in the mountains.",
 "ceremony": "We watched a wedding ceremony in the village.",
}

MAIN_IDEAS = {
 "A": (["Hikers found a frozen man who had died over 5,300 years ago.", "Police quickly solved the case in 1991.", "\u00d6tzi was a young hiker who died in the ice."], "Hikers found a frozen man who had died over 5,300 years ago."),
 "B": (["\u00d6tzi was an ordinary man with no tools.", "Clues from his body and things suggest \u00d6tzi was an important man, maybe a local leader.", "Scientists know nothing about who \u00d6tzi was."], "Clues from his body and things suggest \u00d6tzi was an important man, maybe a local leader."),
 "C": (["People had different theories about why \u00d6tzi died in the icy mountains.", "Everyone agreed \u00d6tzi was a lost shepherd.", "\u00d6tzi died during a religious ceremony."], "People had different theories about why \u00d6tzi died in the icy mountains."),
 "D": (["Small scientific discoveries changed how we understand \u00d6tzi's story.", "Scientists stopped studying \u00d6tzi.", "Klaus Oeggl found \u00d6tzi in the snow."], "Small scientific discoveries changed how we understand \u00d6tzi's story."),
 "E": (["An X-ray in 2001 showed \u00d6tzi was murdered with an arrow from behind.", "\u00d6tzi died of exposure in the snow.", "The arrow was made of copper."], "An X-ray in 2001 showed \u00d6tzi was murdered with an arrow from behind."),
 "F": (["Blood on his clothes proves he died in a fight that day.", "Four people's blood was on his clothes, but a fight at his death isn't likely.", "An Australian scientist killed \u00d6tzi."], "Four people's blood was on his clothes, but a fight at his death isn't likely."),
 "G": (["\u00d6tzi was probably attacked while resting after a big meal, and research continues.", "\u00d6tzi stopped to eat because he was being chased.", "Scientists have answered every question about \u00d6tzi."], "\u00d6tzi was probably attacked while resting after a big meal, and research continues."),
}

VOC_MEANING = [
 ("The dead man was partly ___ in the ice.", ["frozen", "melted", "hidden"], "frozen", "a dead man partly frozen in the ice"),
 ("Carbon dating ___ that the man died over 5,300 years ago.", ["asked", "indicated", "forgot"], "indicated", "Carbon dating indicated that the man died over 5,300 years ago"),
 ("The food he ate ___ scientists to know where he lived.", ["stopped", "forced", "enabled"], "enabled", "enabled scientists to know exactly where in Italy he lived"),
 ("The old story was that he ___ up the mountain and died of exposure.", ["fled", "slept", "worked"], "fled", "he fled up there and walked around in the snow"),
 ("The newest information indicates \u00d6tzi was ___ murdered.", ["kindly", "cruelly", "quietly"], "cruelly", "\u00d6tzi was cruelly murdered"),
 ("The dark shape was ___ \u00d6tzi's left shoulder.", ["above", "beneath", "beside"], "beneath", "a small dark shape beneath \u00d6tzi's left shoulder"),
 ("Was he killed in a bloody fight? It isn't ___.", ["likely", "possible to know", "true"], "likely", "It isn't likely"),
 ("More ___, he was attacked while resting.", ["quickly", "likely", "suddenly"], "likely", "More likely, he was attacked while resting"),
]
VOC_BANK = ["chased", "attacked", "leader", "shocking", "valuable", "suggests", "theory", "shepherd"]
VOC_FILL = [
 ("Perhaps \u00d6tzi was being ___ when he died?", "chased"),
 ("More likely, he was ___ while resting.", "attacked"),
 ("This suggests that he may have been a local ___.", "leader"),
 ("Hikers made a ___ discovery in the mountains.", "shocking"),
 ("His copper ax was a ___ tool in his time.", "valuable"),
 ("The valuable ax ___ that he may have been a local leader.", "suggests"),
 ("One ___ was that he was killed in a ceremony.", "theory"),
 ("Some said he was a lost ___.", "shepherd"),
]
VOC_MATCH = [
 ("frozen", "made very hard and solid because of the cold"),
 ("beneath", "under something"),
 ("leader", "a person who guides or controls a group"),
 ("investigation", "a careful search to find out the truth"),
 ("suggests", "shows that something is probably true"),
 ("ceremony", "a formal event with special actions"),
]
CHUNKS = [
 ("a5", ["Kept in perfect condition by the ice,", "he is the oldest complete human body", "found on Earth."],
  "Kept in perfect condition by the ice = 被冰保存完好（分词短语作状语）；found on Earth 修饰 body = 在地球上发现的。"),
 ("b7", ["And the food he ate and carried", "enabled scientists to know exactly", "where in Italy he lived\u2014a village down in the valley."],
  "the food (that) he ate and carried = 他吃过和带着的食物；enable sb. to do sth. = 使某人能够做某事；where… 是宾语从句。"),
 ("b5", ["This was a valuable tool in \u00d6tzi's time", "and suggests that he may have been a local leader."],
  "in \u00d6tzi's time = 在奥茨的时代；suggest that… = 表明……；may have been = 可能曾是。"),
 ("d2", ["\u201c[Once], the story was that he fled up there", "and walked around in the snow", "and probably died of exposure,\u201d", "said scientist Klaus Oeggl."],
  "the story was that… = 原来的说法是……；flee up there = 逃到上面去；die of exposure = 死于严寒暴露。"),
 ("e3", ["It was the stone head of an arrow", "that had hit him from behind."],
  "the stone head of an arrow = 石箭头；that had hit him from behind 修饰 arrow，had hit 表示在那之前已经击中。"),
 ("f3", ["It isn't likely,", "as \u00d6tzi's other injuries, on his hand and head,", "had already started to close."],
  "It isn't likely = 这不太可能；as = 因为；had already started to close = 已经开始愈合（过去完成时）。"),
 ("g8", ["Today, the research continues,", "proving some theories false", "while opening the door to others."],
  "proving some theories false = 证明一些说法是错的；opening the door to others = 同时为其他说法打开大门（带来新的可能）。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How to hike safely in the Alps.", "Who \u00d6tzi was and how scientists learned he was murdered.", "How copper axes were made."],
  "Who \u00d6tzi was and how scientists learned he was murdered.", None),
 ("DETAIL 细节", "How old was \u00d6tzi when he died?",
  ["In his mid-forties.", "In his twenties.", "Over sixty years old."],
  "In his mid-forties.", "he was in his mid-forties when he died"),
 ("SCANNING 扫描", "Where did \u00d6tzi live?",
  ["In a village down in the valley in Italy.", "High in the icy mountains.", "In Austria."],
  "In a village down in the valley in Italy.", "where in Italy he lived\u2014a village down in the valley"),
 ("DETAIL 细节", "What did the 2001 X-ray show?",
  ["A copper ax beneath his shoulder.", "A small dark shape beneath his left shoulder.", "Blood on his clothes."],
  "A small dark shape beneath his left shoulder.", "a small dark shape beneath \u00d6tzi's left shoulder"),
 ("DETAIL 细节", "Whose blood was found on \u00d6tzi's clothes in 2003?",
  ["Only \u00d6tzi's blood.", "The blood of four other people.", "An Australian scientist's blood."],
  "The blood of four other people.", "discovered the blood of four other people on \u00d6tzi's clothes"),
 ("VOCAB 词义", 'In paragraph C, "highly debatable" is closest in meaning to ___.',
  ["completely proven", "open to disagreement", "very interesting"], "open to disagreement", "these ideas were highly debatable"),
 ("INFERENCE 推理", "Why do scientists think \u00d6tzi was not being chased when he died?",
  ["He had just eaten a big meal.", "He was a local leader.", "His injuries had started to close."],
  "He had just eaten a big meal.", "he had a big meal of bread and goat meat"),
 ("DETAIL 细节", "What was \u00d6tzi's big meal made of?",
  ["Bread and goat meat.", "Fish and rice.", "Cheese and apples."],
  "Bread and goat meat.", "a big meal of bread and goat meat"),
]
NUMBERS = [
 ("Other people's blood found on \u00d6tzi's clothes", 4, "people"),
 ("Year hikers found \u00d6tzi in the ice", 1991, "found"),
 ("Year an X-ray showed the arrow head", 2001, "xray"),
 ("Year scientists examined his last meal again", 2010, "meal"),
 ("Years ago \u00d6tzi died (over ___)", 5300, "years"),
]
# Fact vs speculation: newly written items (not textbook skill list).
SKILL_FACT = [
 ("\u201cCarbon dating indicated that the man died over 5,300 years ago.\u201d Fact or speculation?",
  ["Fact \u4e8b\u5b9e", "Speculation \u63a8\u6d5c"], "Fact \u4e8b\u5b9e", "Carbon dating indicated that the man died over 5,300 years ago"),
 ("\u201cHe may have been a local leader.\u201d Fact or speculation?",
  ["Speculation \u63a8\u6d5c", "Fact \u4e8b\u5b9e"], "Speculation \u63a8\u6d5c", "suggests that he may have been a local leader"),
 ("\u201cIn June 2001, an X-ray showed a small dark shape beneath his left shoulder.\u201d Fact or speculation?",
  ["Fact \u4e8b\u5b9e", "Speculation \u63a8\u6d5c"], "Fact \u4e8b\u5b9e", "an X-ray of the body showed a small dark shape beneath \u00d6tzi's left shoulder"),
 ("\u201cPerhaps \u00d6tzi was being chased when he died.\u201d Fact or speculation?",
  ["Fact \u4e8b\u5b9e", "Speculation \u63a8\u6d5c"], "Speculation \u63a8\u6d5c", "Perhaps \u00d6tzi was being chased when he died"),
 ("\u201cMore likely, he was attacked while resting.\u201d Fact or speculation?",
  ["Speculation \u63a8\u6d5c", "Fact \u4e8b\u5b9e"], "Speculation \u63a8\u6d5c", "More likely, he was attacked while resting"),
]
SKILL_SIGNAL = [
 ("Which word signals speculation (not a proven fact)?",
  ["indicated", "perhaps", "showed"], "perhaps", "Perhaps \u00d6tzi was being chased"),
 ("Which phrase signals speculation?",
  ["may have been", "was discovered", "tell us"], "may have been", "suggests that he may have been a local leader"),
 ("Which sentence is a fact that can be proven?",
  ["He may have thought he had escaped.", "The blood of four other people was on his clothes.", "More likely, he was attacked while resting."],
  "The blood of four other people was on his clothes.", "discovered the blood of four other people on \u00d6tzi's clothes"),
 ("Which word signals speculation in \u201cprobably died of exposure\u201d?",
  ["probably", "died", "exposure"], "probably", "probably died of exposure"),
]
SELF_Q = [
 ("Hikers found \u00d6tzi in ___.", ["2001", "1991", "2010"], "1991", "In 1991, high in the mountains of Europe"),
 ("He died over ___ years ago.", ["530", "5,300", "53,000"], "5,300", "died over 5,300 years ago"),
 ("He is nicknamed \u00d6tzi for the ___ Alps.", ["\u00d6tztal", "Italian", "European"], "\u00d6tztal", "for the \u00d6tztal Alps where he was found"),
 ("His knife was made of ___.", ["copper", "stone", "wood"], "stone", "His knife was made of stone"),
 ("He carried a copper ___.", ["knife", "arrow", "ax"], "ax", "he carried a copper ax"),
 ("He may have been a local ___.", ["shepherd", "leader", "scientist"], "leader", "suggests that he may have been a local leader"),
 ("Some said he was a lost ___.", ["leader", "hiker", "shepherd"], "shepherd", "Some said he was a lost shepherd"),
 ("The arrow head was beneath his left ___.", ["shoulder", "hand", "head"], "shoulder", "beneath \u00d6tzi's left shoulder"),
 ("Blood of ___ other people was on his clothes.", ["four", "two", "ten"], "four", "the blood of four other people"),
 ("Just before his death, he had a big ___ of bread and goat meat.", ["meal", "fire", "fight"], "meal", "a big meal of bread and goat meat"),
 ("More likely, he was attacked while ___.", ["running", "resting", "eating"], "resting", "he was attacked while resting"),
]
PATTERNS = [
 ("be known as", "被称为", "He is known as the Iceman."),
 ("be made of", "由……制成", "His knife was made of stone."),
 ("enable sb. to do sth.", "使某人能够做某事", "The food enabled scientists to know where he lived."),
 ("die of", "死于（疾病/严寒等）", "He probably died of exposure."),
 ("in fact", "事实上", "In fact, the newest information indicates he was murdered."),
 ("be attacked while doing", "在做某事时遭到攻击", "He was attacked while resting."),
 ("may have done", "可能已经做了（推测）", "He may have been a local leader. (suggests that he may have been…)"),
 ("open the door to", "为……打开大门；带来新的可能", "The research is opening the door to other theories."),
]
STAR_BREAKDOWN = {"main_idea": 7, "voc_meaning": 8, "voc_fill": 8, "voc_match": 6,
                  "chunks": 7, "read_q": 8, "numbers": 5, "number_rank": 1,
                  "skill_fact": 5, "skill_signal": 4, "self_q": 11}

FULL = " ".join(s for p in PASSAGE.values() for s in p)

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_total"]
    assert len(MAIN_IDEAS) == 7 and len(VOC_MEANING) == 8 and len(VOC_FILL) == 8
    assert len(VOC_MATCH) == 6 and len(CHUNKS) == 7 and len(READ_Q) == 8
    assert len(NUMBERS) == 5 and len(SKILL_FACT) == 5 and len(SKILL_SIGNAL) == 4 and len(SELF_Q) == 11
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
    assert vals == [4, 1991, 2001, 2010, 5300], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        assert key in WORDS, (surf, key)
    FP = {'a1': (21, 'In', 'ice'), 'a2': (8, 'The', 'one'), 'a3': (11, 'Carbon', 'ago'), 'a4': (18, 'Today', 'found'), 'a5': (17, 'Kept', 'Earth'), 'b1': (10, 'Scientists', 'village'), 'b2': (16, 'Examinations', 'died'), 'b3': (11, 'The', 'was'), 'b4': (12, 'His', 'ax'), 'b5': (18, 'This', 'leader'), 'b6': (14, 'A', 'fire'), 'b7': (23, 'And', 'valley'), 'c1': (12, 'But', 'place?'), 'c2': (5, 'There', 'theories'), 'c3': (7, 'Some', 'shepherd'), 'c4': (9, 'Others', 'ceremony'), 'c5': (6, 'But', 'debatable'), 'd1': (17, 'Over', 'story'), 'd2': (24, '[Once]', 'Oeggl'), 'd3': (10, 'Now', 'scene'), 'e1': (11, 'In', 'murdered'), 'e2': (17, 'In', 'shoulder'), 'e3': (14, 'It', 'behind'), 'e4': (13, 'CT', 'quickly'), 'f1': (16, 'Then', 'clothes'), 'f2': (7, 'Was', 'fight?'), 'f3': (17, 'It', 'close'), 'f4': (13, 'This', 'earlier'), 'g1': (8, 'Perhaps', 'died?'), 'g2': (14, 'In', 'again'), 'g3': (17, 'They', 'meat'), 'g4': (10, 'Would', 'meal?'), 'g5': (5, 'The', 'so'), 'g6': (7, 'More', 'resting'), 'g7': (10, 'He', 'safe'), 'g8': (14, 'Today', 'others'), 'g9': (18, 'Ötzi', 'lived')}
    assert len(FP) == 37
    for sid,(wc,first,last) in FP.items():
        sent=sent_by_id[sid]; toks=[t for t in sent.replace("\u2014"," ").split() if any(c.isalnum() for c in t)]
        assert len(toks)==wc and toks[0].strip('\"\u201c,')==first.strip(',') and toks[-1].strip('.,\"\u201d')==last.strip('.,'), (sid,sent,wc,first,last)
    rep["fingerprint"] = "37/37 sentences match fingerprint (word count + first/last word); B段为2026-12-14 Lucian纸质书照片第3版逐字原文"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,",
          len(rep["answer_words"]), "answer words, fingerprint 37/37, stars", rep["star_total"],
          "stored-pos", rep["stored_answer_position_counts_mod3"])
    return rep

ICONS = {
 "mountain": '<svg viewBox="0 0 100 100"><path d="M6 86 L38 26 L54 52 L66 34 L94 86 Z" fill="#bfe3f2" stroke="#2e6f8e" stroke-width="4"/><path d="M38 26 L46 40 L38 46 L30 40 Z" fill="#ffffff"/><path d="M66 34 L72 44 L66 48 L60 44 Z" fill="#ffffff"/><circle cx="82" cy="18" r="9" fill="#ffd166" stroke="#e08a00" stroke-width="3"/></svg>',
 "ice": '<svg viewBox="0 0 100 100"><path d="M50 6v88M14 28l72 44M86 28L14 72" stroke="#7fc4e0" stroke-width="6" stroke-linecap="round"/><path d="M50 6l-9 12M50 6l9 12M50 94l-9-12M50 94l9-12" stroke="#2e6f8e" stroke-width="5" fill="none" stroke-linecap="round"/></svg>',
 "axe": '<svg viewBox="0 0 100 100"><path d="M34 92 L62 20" stroke="#8a5a2b" stroke-width="8" stroke-linecap="round"/><path d="M58 8c16 2 26 12 28 26-12 8-26 8-36 0 0-10 3-19 8-26z" fill="#c97b4a" stroke="#8a4a1f" stroke-width="4"/></svg>',
 "arrow": '<svg viewBox="0 0 100 100"><path d="M12 88 L76 24" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><path d="M76 10l14 4-4 14-12-6z" fill="#9aa5ad" stroke="#5a666e" stroke-width="3"/><path d="M12 88l4-16 10 10zM12 88l16-4-10-10z" fill="#e63946"/></svg>',
 "people": '<svg viewBox="0 0 100 100"><circle cx="30" cy="30" r="12" fill="#7fc4e0" stroke="#2e6f8e" stroke-width="3"/><circle cx="70" cy="30" r="12" fill="#ffd166" stroke="#2e6f8e" stroke-width="3"/><path d="M12 84c2-16 10-24 18-24s16 8 18 24z" fill="#2e6f8e"/><path d="M52 84c2-16 10-24 18-24s16 8 18 24z" fill="#2e8fb8"/></svg>',
 "found": '<svg viewBox="0 0 100 100"><path d="M6 86 L38 26 L54 52 L66 34 L94 86 Z" fill="#dff2fa" stroke="#2e6f8e" stroke-width="4"/><circle cx="70" cy="66" r="13" fill="none" stroke="#c0392b" stroke-width="5"/><path d="M80 76 L92 90" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/></svg>',
 "xray": '<svg viewBox="0 0 100 100"><rect x="14" y="10" width="72" height="80" rx="8" fill="#22303c"/><path d="M30 30c14-8 26-8 40 0M28 46c16-8 28-8 44 0M30 62c14-8 26-8 40 0" stroke="#e8f0f2" stroke-width="5" fill="none"/><circle cx="64" cy="38" r="6" fill="#ffd166"/></svg>',
 "meal": '<svg viewBox="0 0 100 100"><ellipse cx="50" cy="66" rx="38" ry="14" fill="#fff" stroke="#2e6f8e" stroke-width="4"/><path d="M24 62c4-16 14-24 26-24s22 8 26 24z" fill="#f2c14e" stroke="#2e6f8e" stroke-width="3"/><path d="M38 28c0-6 6-6 6-12M56 28c0-6 6-6 6-12" stroke="#999" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "years": '<svg viewBox="0 0 100 100"><circle cx="50" cy="52" r="38" fill="#dff2fa" stroke="#2e6f8e" stroke-width="5"/><path d="M50 52V30M50 52l16 10" stroke="#2e6f8e" stroke-width="6" stroke-linecap="round"/><path d="M38 8h24" stroke="#2e6f8e" stroke-width="6" stroke-linecap="round"/></svg>',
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
             '<li><b>carbon dating</b> = a scientific method of finding out exactly how old an object is</li>'
             '<li><b>copper</b> = a soft, reddish-brown metal</li>'
             '<li><b>shepherd</b> = a person, usually a man, whose job is to take care of sheep</li>'
             '<li><b>flee</b> = to escape</li>'
             '<li><b>exposure</b> = the harmful effect on your body from very cold weather</li></ul></div>')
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
        "skillFact": SKILL_FACT, "skillSignal": SKILL_SIGNAL, "core": CORE,
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#eef7fb;color:#33302a}
header{background:linear-gradient(135deg,#a8d8ee,#5aa7c7 55%,#dff2fa);color:#173f52;padding:16px 16px 12px;text-align:center}
.brand{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:17px}
.brand img{width:72px;height:72px;object-fit:contain}
header h1{margin:4px 0 0;font-size:25px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #2e6f8e;background:#eef7fb;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#2e6f8e;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.subhead{color:#1b4f72;margin:20px 4px 4px;font-size:20px}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#1b4f72;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#2e6f8e;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#dff2fa}.sent.playing{background:#cdeaf6}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px;font-size:16px;line-height:1.6}
.opt{display:block;width:100%;text-align:left;background:#f4fbfe;border:2px solid #a8d8ee;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#2b8a3e}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.wordgrid{grid-template-columns:1fr}}
.wcard{background:#fff;border:2px solid #a8d8ee;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#2e6f8e;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.speak:disabled{opacity:.5}
.chip{display:inline-block;background:#eef7fb;border:2px solid #2e8fb8;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer;text-align:left}
.chip.used{opacity:.35}.chip.sel{background:#2e8fb8;color:#fff}
.built{min-height:44px;background:#f4fbfe;border:2px dashed #a8d8ee;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.tl-item{padding:6px 0;border-bottom:1px dashed #eee;font-size:16px}
.tl-year{display:inline-block;background:#1b4f72;color:#fff;border-radius:8px;padding:2px 9px;font-weight:700;margin-right:8px;font-size:14px}
.numrow{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.numrow svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#f4fbfe;border:2px solid #a8d8ee;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#2b8a3e}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#33302a;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
.finish{text-align:center}.finish img{width:80px;height:80px;object-fit:contain}
footer{text-align:center;padding:22px 16px 30px;color:#173f52}
footer img{width:72px;height:72px;object-fit:contain}
.hero-scene{max-width:420px;margin:10px auto 2px}.hero-scene svg{width:100%;height:auto;display:block;border-radius:18px;box-shadow:0 6px 18px rgba(23,63,82,.18)}
.modecards{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}
.modecard{background:#fff;border:2px solid #a8d8ee;border-radius:16px;padding:16px 12px;text-align:left;cursor:pointer;font-size:16px}
.modecard b{display:block;font-size:18px;margin-bottom:4px}.modecard span{color:#5a7a8a;font-size:13px;line-height:1.5}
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
let stars=JSON.parse(localStorage.getItem("re2u3b_stars")||"{}");
function star(id){ if(!stars[id]){stars[id]=1; localStorage.setItem("re2u3b_stars",JSON.stringify(stars)); updStars();} }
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
  bw.onclick=()=>{ sel=wd; wwrap.querySelectorAll(".opt").forEach(x=>x.style.outline=""); bw.style.outline="3px solid #2e8fb8"; };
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
    if(pos===order.length){ document.getElementById("rankfb").textContent="✅ 排序全对！4 最小，5,300 最大。"; if(!rtried)star("rank"); play("fb_done"); } }
   else{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); } };
  rc.appendChild(b); }); })();
// fact vs speculation skill (options shuffled; judged by text)
mcq(document.getElementById("skillfact"), DATA.skillFact.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "sf");
mcq(document.getElementById("skillsignal"), DATA.skillSignal.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "ss");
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
    if(answered===DATA.selfQ.length){ document.getElementById("selfscore").textContent="自查得分："+score+" / "+DATA.selfQ.length+(score>=9?" 🎉 学精学透！":score>=6?" 👍 再复习错题。":" 💪 回到课文精读再练一遍。"); play("fb_done"); } };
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
<title>Reading Explorer 2 · Unit 3B — Who Killed the Iceman?</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
<h1>🧊 Who Killed the Iceman?</h1><p>Reading Explorer 2 · Unit 3B · History Detectives</p>
<div class="hero-scene"><svg viewBox="0 0 360 170" role="img" aria-label="Alpine glacier scene with Ötzi copper axe"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dff2fa"/><stop offset="1" stop-color="#a8d8ee"/></linearGradient><linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bfe3f2"/></linearGradient><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd166" stop-opacity=".55"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient></defs><rect width="360" height="170" rx="18" fill="url(#sky)"/><circle cx="306" cy="34" r="17" fill="#ffd166"/><circle cx="306" cy="34" r="26" fill="none" stroke="#ffd166" stroke-opacity=".45" stroke-width="5"/><path d="M0 118 L58 52 L96 92 L138 38 L188 96 L226 58 L282 112 L360 70 L360 170 L0 170Z" fill="#7fb8d4"/><path d="M138 38 L158 62 L146 70 L136 60 L124 68Z" fill="#fff"/><path d="M58 52 L72 68 L62 74 L52 66 L44 72Z" fill="#fff"/><path d="M226 58 L238 72 L229 77 L220 70Z" fill="#fff"/><path d="M0 132 Q90 112 180 128 T360 124 L360 170 L0 170Z" fill="url(#ice)"/><path d="M18 148 Q70 138 118 146 M210 152 Q268 142 330 150" stroke="#8fc9e4" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="252" cy="128" rx="52" ry="34" fill="url(#glow)"/><g transform="rotate(18 252 118)"><rect x="247" y="66" width="10" height="78" rx="5" fill="#8a5a2b"/><path d="M246 62 L286 52 C298 66 300 84 292 100 L248 92 C242 82 242 71 246 62Z" fill="#c97b4a" stroke="#8a4a1f" stroke-width="3"/><path d="M288 60 C294 70 295 84 290 96" stroke="#f2c49b" stroke-width="4" fill="none" stroke-linecap="round"/></g><path d="M226 146 l10-6 8 7 12-4" stroke="#5aa7c7" stroke-width="3" fill="none" stroke-linecap="round"/><g fill="#fff"><circle cx="42" cy="30" r="3"/><circle cx="96" cy="20" r="2.5"/><circle cx="176" cy="28" r="3"/><circle cx="214" cy="16" r="2.5"/><circle cx="330" cy="86" r="2.5"/><circle cx="24" cy="76" r="2.5"/></g><g stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path d="M112 44v16M104 52h16M106 46l12 12M118 46l-12 12"/></g></svg></div>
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
<button class="modecard" onclick="showMode('comp',this)"><b>🔍 阅读理解</b><span>理解题 + 数字侦探</span></button>
<button class="modecard" onclick="showMode('skill',this)"><b>⚖️ 技能攻略</b><span>区分事实与推测</span></button>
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
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2><p class="hint">先猜一猜，再点数字。答对后做排序挑战。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：区分事实与推测（Distinguishing Facts from Speculation）</h2>
<p class="big">科学和历史类文章常常把<b>事实</b>和<b>推测</b>混在一起读。事实是<b>已知为真、可以证明</b>的想法；推测是<b>还没有被证明真假</b>的想法。</p>
<p class="big">例：<b>Ötzi died over 5,300 years ago</b> 是事实——碳定年（carbon dating）可以证明。而 <b>He may have been a local leader</b> 是推测——没有证据能证明。</p>
<p class="big">推测的信号词：<b>think, believe, may, might, could, possibly, probably, perhaps, (un)likely</b>。读到这些词，就要提醒自己：这只是猜测，还不是事实！</p></div>
<div class="card"><h2>练习 1：事实还是推测？</h2><p class="hint">读每句话，判断它是 Fact（事实）还是 Speculation（推测）。</p><div id="skillfact"></div></div>
<div class="card"><h2>练习 2：找推测信号词</h2><p class="hint">哪个词或句子在告诉你「这只是推测」？</p><div id="skillsignal"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（11 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div>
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
                .replace("__MOUNTAIN__", ICONS["mountain"]).replace("__ICE__", ICONS["ice"])
                .replace("__AXE__", ICONS["axe"])
                .replace("__ICONS__", icons_html).replace("__JS__", js))
    open(os.path.join(APP, "index.html"), "w").write(html)
    print("built index.html", len(html))

if __name__ == "__main__":
    build()
