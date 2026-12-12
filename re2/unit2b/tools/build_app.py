# -*- coding: utf-8 -*-
"""Build RE2 Unit 2B app index.html from data; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 2B "The 1,000-Year Bird Song",
SB pp.30-31, dual-verified by parent (see tools/source_notes.md).
NOTE: textbook prints "only 2 percent of male sparrows sung a different song"
-- "sung" kept verbatim as printed.
Shuffle: Fisher-Yates at render time for EVERY choice item; answers judged by
option identity/text, never stored position. Stored option order is also varied
(verify() records the stored-position distribution and asserts it is not
"correct = first")."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")

PASSAGE = {
 "A": [
  "Every summer, the calls of thousands of swamp sparrows can be heard across North America's wetlands.",
  "These little brown birds know only a few songs, but they know them very well.",
  "In fact, their musical set list probably hasn't changed much for centuries.",
 ],
 "B": [
  "Like humans, baby swamp sparrows learn to communicate by copying adults.",
  "From a young age, they learn to copy, or mimic, songs sung by their elders.",
  "\"Swamp sparrows very rarely make mistakes when they learn their songs,\" says biologist Robert Lachlan.",
  "In fact, their mimicry is so accurate that the music changes little between generations.",
 ],
 "C": [
  "Just like children, the sparrows don't remember every song they hear, Lachlan says.",
  "\"They don't just learn songs at random; they pick up commoner songs rather than rarer songs.\"",
  "In other words, they learn songs they hear most often.",
  "It's an example of a strategy that scientists call conformist bias.",
  "Until recently, this learning ability was thought to be special only to humans.",
 ],
 "D": [
  "Between 2008 and 2009, Lachlan's research team recorded the calls of 615 male swamp sparrows across the northeastern United States.",
  "The researchers used computer software to break each song into a collection of notes, or syllables.",
  "They then measured the differences between the tunes.",
 ],
 "E": [
  "The research revealed that only 2 percent of male sparrows sung a different song from the standard tune.",
  "The combination of accurate mimicry and conformist bias allows the birds to create traditions that last for centuries.",
  "\"With those two ingredients together, you end up with traditions that are really stable,\" says Lachlan.",
  "\"The song-types that you hear in the marshes of North America today may well have been there 1,000 years ago.\"",
 ],
 "F": [
  "Lachlan's study is among the first to measure the longevity of song traditions within a bird species.",
  "Another aspect scientists are now exploring is the impact of habitat loss on songbirds.",
  "Man-made barriers\u2014such as cities, roads, and plantations\u2014can break up a bird population into a number of isolated groups.",
  "These barriers may prevent cultural interaction between songbird populations, such as the exchange of song types.",
 ],
 "G": [
  "The findings are really exciting, says scientist Andrew Farnsworth.",
  "He hopes that future research will evolve from these studies.",
  "For example, scientists may be able to identify how other animals are able to preserve their cultural traditions.",
  "\"Seeing the potential for it in other organisms is super cool,\" says Farnsworth.",
 ],
}
FULL = " ".join(s for p in PASSAGE.values() for s in p)

FOOTNOTES = [
 ("set list", "the list of songs a musician will play during a performance"),
 ("conformist bias", "the way humans or animals tend to follow common behavior"),
 ("marshes", "wet, muddy areas of land"),
 ("organisms", "animals or plants, especially ones that are very small"),
]
CAPTION = "A swamp sparrow in Delaware, United States, sings its traditional song."

# key: (word, pos, gloss, family, tier)
WORDS = {
 # tier 1: target words (10)
 "humans": ("humans", "n. (plural)", "人类", "human adj. 人类的；like humans 像人类一样", 1),
 "accurate": ("accurate", "adj.", "准确的；精确的", "accurately adv. 准确地；accuracy n. 准确性", 1),
 "standard": ("standard", "adj./n.", "标准的；标准", "the standard tune 标准曲调", 1),
 "combination": ("combination", "n.", "组合；结合", "combine v. 结合；a combination of A and B A与B的结合", 1),
 "create": ("create", "v.", "创造；形成", "create traditions 形成传统；creative adj. 有创造力的", 1),
 "aspect": ("aspect", "n.", "方面", "another aspect 另一个方面", 1),
 "impact": ("impact", "n.", "影响", "the impact of habitat loss 栖息地丧失的影响；have an impact on 对……有影响", 1),
 "cultural": ("cultural", "adj.", "文化的", "culture n. 文化；cultural traditions 文化传统", 1),
 "exchange": ("exchange", "n./v.", "交流；交换", "the exchange of song types 歌型的交流", 1),
 "evolve": ("evolve", "v.", "进化；逐步发展", "evolve from these studies 从这些研究发展而来；evolution n. 进化", 1),
 # tier 2 (10)
 "mimic": ("mimic", "v.", "模仿", "mimicry n. 模仿（行为）；mimic songs 模仿歌声", 2),
 "conformist_bias": ("conformist bias", "n.", "从众偏好（倾向于跟随常见行为）", "课文脚注词：the way humans or animals tend to follow common behavior", 2),
 "tradition": ("tradition", "n.", "传统", "traditional adj. 传统的；song traditions 歌声传统", 2),
 "generation": ("generation", "n.", "一代；世代", "between generations 代与代之间", 2),
 "habitat": ("habitat", "n.", "栖息地", "habitat loss 栖息地丧失", 2),
 "barrier": ("barrier", "n.", "障碍；屏障", "man-made barriers 人为屏障", 2),
 "isolated": ("isolated", "adj.", "孤立的；隔绝的", "isolate v. 使孤立；isolated groups 孤立的群体", 2),
 "preserve": ("preserve", "v.", "保存；保护", "preserve traditions 保存传统", 2),
 "identify": ("identify", "v.", "识别；确定；弄清", "identify how… 弄清……如何……", 2),
 "potential": ("potential", "n.", "潜力；可能性", "seeing the potential 看到（其中的）潜力", 2),
 # tier 3 (30)
 "swamp": ("swamp", "n.", "沼泽", "swamp sparrow 沼泽麻雀", 3),
 "sparrow": ("sparrow", "n.", "麻雀", "swamp sparrows 沼泽麻雀", 3),
 "wetland": ("wetland", "n.", "湿地", "across North America's wetlands 遍布北美湿地", 3),
 "set_list": ("set list", "n.", "演出曲目单", "课文脚注词：the list of songs a musician will play", 3),
 "century": ("century", "n.", "世纪；一百年", "for centuries 几个世纪以来", 3),
 "communicate": ("communicate", "v.", "交流；沟通", "learn to communicate 学会交流", 3),
 "elder": ("elder", "n.", "长辈；年长者", "songs sung by their elders 长辈唱的歌", 3),
 "rarely": ("rarely", "adv.", "很少；难得", "very rarely make mistakes 很少犯错", 3),
 "biologist": ("biologist", "n.", "生物学家", "biology n. 生物学", 3),
 "random": ("random", "adj.", "随机的", "at random 随机地", 3),
 "common": ("common", "adj.", "常见的", "commoner songs 更常见的歌（比较级）", 3),
 "rare": ("rare", "adj.", "罕见的；稀少的", "rarer songs 更罕见的歌（比较级）", 3),
 "strategy": ("strategy", "n.", "策略；方法", "a strategy that scientists call… 科学家称为……的策略", 3),
 "record": ("record", "v.", "录制；记录", "recorded the calls 录下了叫声", 3),
 "software": ("software", "n.", "软件", "computer software 电脑软件", 3),
 "syllable": ("syllable", "n.", "音节", "notes, or syllables 音符，也就是音节", 3),
 "measure": ("measure", "v.", "测量", "measure the differences 测量差异", 3),
 "tune": ("tune", "n.", "曲调", "the standard tune 标准曲调", 3),
 "ingredient": ("ingredient", "n.", "成分；要素", "those two ingredients 那两个要素", 3),
 "stable": ("stable", "adj.", "稳定的", "really stable 非常稳定", 3),
 "marsh": ("marsh", "n.", "沼泽地；湿地", "课文脚注词 marshes：wet, muddy areas of land", 3),
 "longevity": ("longevity", "n.", "长寿；持久性", "the longevity of song traditions 歌声传统的持久性", 3),
 "species": ("species", "n.", "物种", "a bird species 一个鸟类物种", 3),
 "songbird": ("songbird", "n.", "鸣禽；歌鸟", "songbird populations 鸣禽种群", 3),
 "plantation": ("plantation", "n.", "种植园", "cities, roads, and plantations 城市、道路和种植园", 3),
 "population": ("population", "n.", "种群；人口", "a bird population 一个鸟类种群", 3),
 "interaction": ("interaction", "n.", "互动；交流", "cultural interaction 文化交流", 3),
 "finding": ("finding", "n.", "研究发现", "The findings are really exciting. 这些发现非常令人兴奋。", 3),
 "organism": ("organism", "n.", "生物；有机体", "课文脚注词 organisms：animals or plants, especially ones that are very small", 3),
 "mistake": ("mistake", "n.", "错误", "make mistakes 犯错", 3),
}
SURFACE = {  # surface form -> word key
 "swamp": "swamp", "sparrows": "sparrow", "sparrow": "sparrow",
 "wetlands": "wetland", "set": "set_list", "list": "set_list",
 "centuries": "century", "humans": "humans", "communicate": "communicate",
 "mimic": "mimic", "mimicry": "mimic", "elders": "elder",
 "rarely": "rarely", "mistakes": "mistake", "biologist": "biologist",
 "accurate": "accurate", "generations": "generation",
 "random": "random", "commoner": "common", "rarer": "rare",
 "strategy": "strategy", "conformist": "conformist_bias", "bias": "conformist_bias",
 "recorded": "record", "software": "software", "syllables": "syllable",
 "measured": "measure", "measure": "measure", "tunes": "tune", "tune": "tune",
 "standard": "standard", "combination": "combination", "create": "create",
 "traditions": "tradition", "tradition": "tradition",
 "ingredients": "ingredient", "stable": "stable", "marshes": "marsh",
 "longevity": "longevity", "species": "species", "aspect": "aspect",
 "impact": "impact", "habitat": "habitat", "songbirds": "songbird",
 "songbird": "songbird", "barriers": "barrier", "plantations": "plantation",
 "population": "population", "populations": "population",
 "isolated": "isolated", "cultural": "cultural", "interaction": "interaction",
 "exchange": "exchange", "findings": "finding", "evolve": "evolve",
 "identify": "identify", "preserve": "preserve", "potential": "potential",
 "organisms": "organism",
}

CORE = ["humans", "accurate", "standard", "combination", "create", "aspect",
        "impact", "cultural", "exchange", "evolve",
        "mimic", "conformist_bias", "tradition", "generation", "habitat",
        "barrier", "isolated", "preserve", "identify", "potential"]

# new simple example sentences for CORE cards (audio x_* matches display)
EXAMPLES = {
 "humans": "Humans learn language from other people.",
 "accurate": "Her copy of the song is very accurate.",
 "standard": "This is the standard way to do it.",
 "combination": "The combination of practice and patience works well.",
 "create": "Birds create traditions over time.",
 "aspect": "Reading is one aspect of learning English.",
 "impact": "Roads can have an impact on animals.",
 "cultural": "This festival is a cultural tradition.",
 "exchange": "Students exchange ideas in class.",
 "evolve": "Languages evolve over time.",
 "mimic": "Babies mimic the sounds they hear.",
 "conformist_bias": "Conformist bias means copying what most others do.",
 "tradition": "Singing together is a family tradition.",
 "generation": "Each generation learns from the last one.",
 "habitat": "Wetlands are the habitat of swamp sparrows.",
 "barrier": "A road can be a barrier for animals.",
 "isolated": "The small island is isolated from other land.",
 "preserve": "We should preserve old traditions.",
 "identify": "Can you identify this bird by its song?",
 "potential": "Every child has great potential.",
}

MAIN_IDEAS = {  # paragraph -> (options, answer word)  stored order varied on purpose
 "A": (["Swamp sparrows learn a new song every summer.",
        "Swamp sparrows have sung almost the same songs for centuries.",
        "North America's wetlands are home to thousands of bird species."],
       "Swamp sparrows have sung almost the same songs for centuries."),
 "B": (["Baby sparrows learn songs by copying adults very accurately.",
        "Baby sparrows are born knowing every song.",
        "Adult sparrows often make mistakes when they sing."],
       "Baby sparrows learn songs by copying adults very accurately."),
 "C": (["Sparrows remember every song they hear.",
        "Conformist bias is found only in humans.",
        "Sparrows copy common songs more than rare ones \u2014 conformist bias."],
       "Sparrows copy common songs more than rare ones \u2014 conformist bias."),
 "D": (["Researchers taught sparrows new songs with computer software.",
        "Researchers recorded 615 male sparrows and measured differences between their songs.",
        "Researchers recorded sparrows in the western United States."],
       "Researchers recorded 615 male sparrows and measured differences between their songs."),
 "E": (["Most sparrows sing a different song from the standard tune.",
        "The songs in today's marshes are completely new.",
        "Accurate copying plus conformist bias keeps song traditions stable for centuries."],
       "Accurate copying plus conformist bias keeps song traditions stable for centuries."),
 "F": (["Scientists now study how habitat loss may break up songbird populations.",
        "Cities and roads help songbirds exchange song types.",
        "Lachlan's study measured how long sparrows live."],
       "Scientists now study how habitat loss may break up songbird populations."),
 "G": (["Farnsworth thinks the findings are boring.",
        "Other animals may also preserve cultural traditions, and scientists want to find out.",
        "Future research will stop studying animal traditions."],
       "Other animals may also preserve cultural traditions, and scientists want to find out."),
}

# vocab meaning-in-sentence: (sentence with ___, options, answer word, evidence)
VOC_MEANING = [
 ("Their mimicry is so ___ that the music changes little.",
  ["standard", "accurate", "cultural"], "accurate", "their mimicry is so accurate"),
 ("Only 2 percent sung a different song from the ___ tune.",
  ["rare", "common", "standard"], "standard", "different song from the standard tune"),
 ("The ___ of accurate mimicry and conformist bias creates stable traditions.",
  ["combination", "aspect", "exchange"], "combination",
  "The combination of accurate mimicry and conformist bias"),
 ("Barriers can break a population into ___ groups.",
  ["cultural", "isolated", "accurate"], "isolated", "a number of isolated groups"),
 ("Another ___ scientists are exploring is habitat loss.",
  ["barrier", "generation", "aspect"], "aspect", "Another aspect scientists are now exploring"),
 ("Man-made barriers may prevent the ___ of song types.",
  ["impact", "exchange", "habitat"], "exchange", "the exchange of song types"),
 ("Future research will ___ from these studies.",
  ["identify", "evolve", "preserve"], "evolve", "future research will evolve from these studies"),
 ("Seeing the ___ for it in other organisms is super cool.",
  ["tradition", "syllable", "potential"], "potential", "Seeing the potential for it in other organisms"),
]
VOC_BANK = ["mimic", "habitat", "traditions", "generations",
            "barrier", "preserve", "identify", "create"]
VOC_FILL = [  # (sentence, answer word, evidence)
 ("Baby sparrows ___ songs sung by their elders.", "mimic",
  "they learn to copy, or mimic, songs"),
 ("Scientists are exploring the impact of ___ loss on songbirds.", "habitat",
  "the impact of habitat loss on songbirds"),
 ("The birds create ___ that last for centuries.", "traditions",
  "create traditions that last for centuries"),
 ("The music changes little between ___.", "generations",
  "changes little between generations"),
 ("A city or a road can be a ___ between bird groups.", "barrier",
  "Man-made barriers\u2014such as cities, roads"),
 ("Other animals may ___ their cultural traditions.", "preserve",
  "preserve their cultural traditions"),
 ("Scientists may ___ how other animals preserve traditions.", "identify",
  "identify how other animals are able to preserve"),
 ("Accurate mimicry allows the birds to ___ traditions.", "create",
  "allows the birds to create traditions"),
]
VOC_MATCH = [  # (word, definition) newly written definitions
 ("accurate", "correct in every detail; exact"),
 ("combination", "two or more things joined together"),
 ("aspect", "one part or side of something"),
 ("impact", "a strong effect on something"),
 ("exchange", "giving and receiving things between groups"),
 ("evolve", "to develop and change slowly over time"),
]
CHUNKS = [  # (sentence id, chunks, explanation)
 ("a3", ["In fact,", "their musical set list", "probably hasn't changed much", "for centuries."],
  "probably = 很可能；hasn't changed = 现在完成时（一直没有变）；for centuries = 几个世纪以来。set list 是演出曲目单，这里指麻雀的“歌单”。"),
 ("b4", ["In fact,", "their mimicry is so accurate", "that the music changes little", "between generations."],
  "so…that… = 如此……以至于……；changes little = 几乎不变（little 在这里是“很少”）；between generations = 代与代之间。"),
 ("c2", ["\"They don't just learn songs at random;", "they pick up commoner songs", "rather than rarer songs.\""],
  "at random = 随机地；pick up = 学会；rather than = 而不是；commoner / rarer 是 common / rare 的比较级。"),
 ("d2", ["The researchers used computer software", "to break each song", "into a collection of notes,", "or syllables."],
  "to break… 表示目的（为了拆开……）；break…into… = 把……拆成……；这里的 or 是“也就是”的意思。"),
 ("e2", ["The combination of accurate mimicry and conformist bias", "allows the birds",
         "to create traditions", "that last for centuries."],
  "allow sb. to do sth. = 使某人能够做某事；that last for centuries 是定语从句修饰 traditions；last 在这里是动词“持续”。"),
 ("f3", ["Man-made barriers\u2014", "such as cities, roads, and plantations\u2014",
         "can break up a bird population", "into a number of isolated groups."],
  "破折号中间是 such as 举例；break up…into… = 把……分割成……；a number of = 许多。"),
 ("g3", ["For example, scientists may be able to", "identify how other animals",
         "are able to preserve", "their cultural traditions."],
  "be able to = 能够；identify how… = 弄清……如何……，how 引导宾语从句；preserve = 保存、保护。"),
]
READ_Q = [  # (type, question, options, answer word, evidence) newly written
 ("GIST 主旨", "What is the passage mainly about?",
  ["How swamp sparrows keep the same songs for a very long time.",
   "Why wetlands in North America are disappearing.",
   "How to teach birds to sing human songs."],
  "How swamp sparrows keep the same songs for a very long time.",
  "create traditions that last for centuries"),
 ("DETAIL 细节", "Why do the songs change so little between generations?",
  ["Adult sparrows teach each baby one by one.",
   "Young sparrows copy adults very accurately and prefer common songs.",
   "The sparrows cannot hear new songs."],
  "Young sparrows copy adults very accurately and prefer common songs.",
  "their mimicry is so accurate"),
 ("DETAIL 细节", "What do young sparrows do with rare songs?",
  ["They learn rare songs first.",
   "They forget common songs quickly.",
   "They are less likely to learn them than common songs."],
  "They are less likely to learn them than common songs.",
  "they pick up commoner songs rather than rarer songs"),
 ("VOCAB 词义", "In paragraph C, \"at random\" means ___.",
  ["very quickly", "without a pattern or plan", "from their elders"],
  "without a pattern or plan", "learn songs at random"),
 ("REFERENCE 指代", "In paragraph E, \"those two ingredients\" refers to ___.",
  ["cities and roads", "notes and syllables", "accurate mimicry and conformist bias"],
  "accurate mimicry and conformist bias",
  "The combination of accurate mimicry and conformist bias"),
 ("DETAIL 细节", "What did researchers measure after breaking songs into syllables?",
  ["The differences between the tunes.", "The age of each sparrow.", "The size of each wetland."],
  "The differences between the tunes.", "measured the differences between the tunes"),
 ("DETAIL 细节", "What may happen when barriers break up a bird population?",
  ["The birds will sing louder.",
   "Groups may stop exchanging song types.",
   "All groups will learn the same new song."],
  "Groups may stop exchanging song types.", "may prevent cultural interaction"),
 ("INFERENCE 推断", "The writer suggests conformist bias is ___.",
  ["found only in swamp sparrows", "a new computer program", "not special to humans only"],
  "not special to humans only", "was thought to be special only to humans"),
 ("DETAIL 细节", "What does Farnsworth hope future research will do?",
  ["Show how other animals preserve cultural traditions.",
   "Teach sparrows to sing human songs.",
   "Move sparrows to new wetlands."],
  "Show how other animals preserve cultural traditions.",
  "identify how other animals are able to preserve their cultural traditions"),
 ("VOCAB 词义", "In paragraph F, \"isolated\" is closest in meaning to ___.",
  ["very large", "separated from others", "full of songs"],
  "separated from others", "isolated groups"),
]
NUMBERS = [  # (label, value, icon id) -- ranking by numeric value, unambiguous
 ("Male sparrows that sang a different song (only ___ percent)", 2, "note"),
 ("Male swamp sparrows recorded in the study (___ birds)", 615, "sparrow"),
 ("Years ago the same song-types may have been heard (___ years ago)", 1000, "marsh"),
 ("The recording study began in the year ___", 2008, "nest"),
 ("The recording study ended in the year ___", 2009, "barrier"),
]
# Reading Skill: Scanning for Details -- NEW scanning targets (not the textbook's five)
SCAN_Q = [  # (question, options, answer word, evidence)
 ("What percent of male sparrows sang a different song?",
  ["20 percent", "2 percent", "615 percent"], "2 percent",
  "only 2 percent of male sparrows"),
 ("How many years ago may today's song-types have been heard?",
  ["100 years ago", "2,009 years ago", "1,000 years ago"], "1,000 years ago",
  "may well have been there 1,000 years ago"),
 ("Which of these is named as a man-made barrier?",
  ["plantations", "wetlands", "marshes"], "plantations",
  "such as cities, roads, and plantations"),
 ("In which part of the United States were the sparrows recorded?",
  ["the southwestern United States", "the northeastern United States", "Delaware only"],
  "the northeastern United States", "across the northeastern United States"),
]
TIMED_Q = [  # (question, options, answer word, evidence, paragraph shown while scanning)
 ("Who said seeing the potential in other organisms is \"super cool\"?",
  ["Robert Lachlan", "Andrew Farnsworth", "a baby sparrow"], "Andrew Farnsworth",
  "is super cool,\" says Farnsworth", "G"),
 ("What does the software break each song into?",
  ["a set list", "isolated groups", "a collection of notes, or syllables"],
  "a collection of notes, or syllables",
  "break each song into a collection of notes, or syllables", "D"),
]
SELF_Q = [  # (question, options, answer word, evidence)
 ("Every summer, swamp sparrows can be heard across North America's ___.",
  ["cities", "wetlands", "plantations"], "wetlands", "across North America's wetlands"),
 ("Baby sparrows learn to ___ songs sung by their elders.",
  ["forget", "measure", "mimic"], "mimic", "they learn to copy, or mimic, songs"),
 ("Sparrows pick up ___ songs rather than rarer songs.",
  ["commoner", "newer", "louder"], "commoner",
  "they pick up commoner songs rather than rarer songs"),
 ("The strategy of copying common behavior is called ___.",
  ["mimicry", "conformist bias", "longevity"], "conformist bias",
  "scientists call conformist bias"),
 ("Researchers recorded ___ male swamp sparrows.",
  ["1,000", "615", "2"], "615", "calls of 615 male swamp sparrows"),
 ("Only ___ percent of male sparrows sang a different song.",
  ["20", "50", "2"], "2", "only 2 percent"),
 ("Today's song-types may have been heard ___ years ago.",
  ["1,000", "100", "615"], "1,000", "been there 1,000 years ago"),
 ("Accurate mimicry and conformist bias create traditions that are really ___.",
  ["rare", "stable", "isolated"], "stable", "traditions that are really stable"),
 ("Man-made barriers can break a population into ___ groups.",
  ["cultural", "common", "isolated"], "isolated", "isolated groups"),
 ("Habitat ___ is another aspect scientists are exploring.",
  ["loss", "exchange", "bias"], "loss", "the impact of habitat loss"),
 ("Farnsworth hopes research will ___ from these studies.",
  ["disappear", "evolve", "break up"], "evolve", "research will evolve from these studies"),
 ("Other animals may preserve their ___ traditions.",
  ["man-made", "northeastern", "cultural"], "cultural", "preserve their cultural traditions"),
]
PATTERNS = [  # (pattern, gloss, example from text)
 ("learn to do sth. by doing", "通过做……学会做……", "Baby swamp sparrows learn to communicate by copying adults."),
 ("so…that…", "如此……以至于……", "Their mimicry is so accurate that the music changes little."),
 ("rather than", "而不是", "They pick up commoner songs rather than rarer songs."),
 ("allow sb. to do sth.", "使某人能够做某事", "The combination allows the birds to create traditions."),
 ("may well have been", "很可能曾经是", "The song-types may well have been there 1,000 years ago."),
 ("break up…into…", "把……分割成……", "Barriers can break up a bird population into isolated groups."),
 ("be able to do sth.", "能够做某事", "Scientists may be able to identify how other animals preserve traditions."),
 ("such as", "例如", "Man-made barriers\u2014such as cities, roads, and plantations\u2014can break up a population."),
]

STAR_BREAKDOWN = {
 "main_idea_A-G": len(MAIN_IDEAS), "voc_meaning": len(VOC_MEANING),
 "voc_fill": len(VOC_FILL), "voc_match": len(VOC_MATCH),
 "chunks": len(CHUNKS), "read_q": len(READ_Q),
 "numbers": len(NUMBERS), "number_ranking": 1,
 "skill_scan": len(SCAN_Q), "skill_timed_scan": len(TIMED_Q),
 "self_check": len(SELF_Q),
}

# ---------- answer verification ----------
def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_breakdown"]
    stored_pos = []

    def ev_check(ev, where):
        if ev is None:
            return
        ok = ev.lower() in FULL.lower()
        rep["scanning_evidence"].append({"where": where, "evidence": ev, "found": ok})
        assert ok, f"evidence not found: {where} {ev}"

    def ans_check(opts, ans, where):
        ok = ans in opts
        assert len(set(opts)) == len(opts), f"duplicate options: {where}"
        rep["answer_words"].append({"where": where, "answer": ans, "in_options": ok})
        assert ok, f"answer not in options: {where} {ans}"
        stored_pos.append(opts.index(ans))

    for p, (opts, ans) in MAIN_IDEAS.items():
        ans_check(opts, ans, f"mainidea-{p}")
    for i, (s, opts, ans, ev) in enumerate(VOC_MEANING):
        ans_check(opts, ans, f"vocmeaning-{i}"); ev_check(ev, f"vocmeaning-{i}")
    assert len(set(VOC_BANK)) == len(VOC_BANK) == 8
    for i, (s, ans, ev) in enumerate(VOC_FILL):
        assert ans in VOC_BANK, f"fill answer not in bank {i}"
        rep["answer_words"].append({"where": f"vocfill-{i}", "answer": ans, "in_options": True})
        ev_check(ev, f"vocfill-{i}")
    assert len({w for w, _ in VOC_MATCH}) == len(VOC_MATCH)
    assert len({d for _, d in VOC_MATCH}) == len(VOC_MATCH)
    for w, d in VOC_MATCH:
        assert w in WORDS, w
        rep["answer_words"].append({"where": f"vocmatch-{w}", "answer": d, "in_options": True})
    for i, (t, q, opts, ans, ev) in enumerate(READ_Q):
        ans_check(opts, ans, f"readq-{i}"); ev_check(ev, f"readq-{i}")
    for i, (q, opts, ans, ev) in enumerate(SCAN_Q):
        ans_check(opts, ans, f"scanq-{i}"); ev_check(ev, f"scanq-{i}")
    for i, (q, opts, ans, ev, para) in enumerate(TIMED_Q):
        ans_check(opts, ans, f"timedq-{i}"); ev_check(ev, f"timedq-{i}")
        assert para in PASSAGE
    for i, (q, opts, ans, ev) in enumerate(SELF_Q):
        ans_check(opts, ans, f"selfq-{i}"); ev_check(ev, f"selfq-{i}")
    sent_by_id = {}
    for p, ss in PASSAGE.items():
        for i, s in enumerate(ss):
            sent_by_id[f"{p.lower()}{i+1}"] = s
    for sid, chunks, _ in CHUNKS:
        joined = " ".join(chunks).replace("\u2014 ", "\u2014")
        assert joined == sent_by_id[sid], f"chunks mismatch {sid}: {joined!r} vs {sent_by_id[sid]!r}"
        assert len(set(chunks)) == len(chunks), f"duplicate chunk {sid}"
        rep["answer_words"].append({"where": f"chunks-{sid}", "answer": joined[:40], "in_options": True})
    vals = sorted(v for _, v, _ in NUMBERS)
    assert vals == [2, 615, 1000, 2008, 2009], vals
    assert len({lab for lab, _, _ in NUMBERS}) == len(NUMBERS)
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        assert key in WORDS, (surf, key)
    tiers = {t: sum(1 for v in WORDS.values() if v[4] == t) for t in (1, 2, 3)}
    assert tiers == {1: 10, 2: 10, 3: 30}, tiers
    rep["word_tiers"] = tiers
    assert len(CORE) == 20 and all(k in WORDS and k in EXAMPLES for k in CORE)
    for k in CORE:
        stem = WORDS[k][0].split()[0].lower()
        assert stem in EXAMPLES[k].lower(), (k, EXAMPLES[k])
    # stored-order must not encode "correct = first"
    from collections import Counter
    dist = Counter(stored_pos)
    rep["stored_answer_position_distribution"] = {str(k): dist.get(k, 0) for k in range(3)}
    assert dist.get(0, 0) < len(stored_pos) * 0.6, dist
    # sentence fingerprint computed from the dual-verified passage in the brief
    FP = {"a1": (16, "Every", "wetlands"), "a2": (15, "These", "well"),
          "a3": (12, "In", "centuries"), "b1": (11, "Like", "adults"),
          "b2": (15, "From", "elders"), "b3": (15, "Swamp", "Lachlan"),
          "b4": (14, "In", "generations"), "c1": (13, "Just", "says"),
          "c2": (16, "They", "songs"), "c3": (10, "In", "often"),
          "c4": (11, "It's", "bias"), "c5": (13, "Until", "humans"),
          "d1": (20, "Between", "States"), "d2": (16, "The", "syllables"),
          "d3": (8, "They", "tunes"), "e1": (18, "The", "tune"),
          "e2": (18, "The", "centuries"), "e3": (16, "With", "Lachlan"),
          "e4": (20, "The", "ago"), "f1": (17, "Lachlan's", "species"),
          "f2": (14, "Another", "songbirds"), "f3": (18, "Man-made", "groups"),
          "f4": (16, "These", "types"), "g1": (9, "The", "Farnsworth"),
          "g2": (10, "He", "studies"), "g3": (18, "For", "traditions"),
          "g4": (13, "Seeing", "Farnsworth")}
    assert len(FP) == 27 and len(sent_by_id) == 27
    for sid, (n, f, l) in FP.items():
        toks = sent_by_id[sid].split()
        assert len(toks) == n, (sid, len(toks), n)
        assert toks[0].strip(",.\"") == f, (sid, toks[0], f)
        assert toks[-1].strip(",.\"") == l, (sid, toks[-1], l)
    rep["fingerprint"] = "27/27 sentences match brief fingerprint (word count + first/last word)"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"),
              indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence spans,",
          len(rep["answer_words"]), "answer words, fingerprint 27/27, stars",
          rep["star_total"], STAR_BREAKDOWN,
          "stored positions", rep["stored_answer_position_distribution"])
    return rep

ICONS = {
 "sparrow": '<svg viewBox="0 0 100 100" role="img" aria-label="sparrow"><path d="M12 82c22-4 48-6 76-4" stroke="#8a5a2b" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M30 62L12 78l20 2z" fill="#a9743f" stroke="#7a4a1e" stroke-width="3"/><ellipse cx="52" cy="56" rx="26" ry="20" fill="#c68b4e" stroke="#7a4a1e" stroke-width="3"/><ellipse cx="55" cy="62" rx="16" ry="11" fill="#f3e2c7"/><path d="M42 46c10-4 20 0 24 8-8 6-20 4-26-2z" fill="#8a5a2b" stroke="#7a4a1e" stroke-width="2"/><circle cx="72" cy="38" r="14" fill="#d9a05b" stroke="#7a4a1e" stroke-width="3"/><path d="M84 36l12 4-12 5z" fill="#f4a259" stroke="#c96f2e" stroke-width="2"/><circle cx="76" cy="35" r="3" fill="#33302b"/><path d="M60 48c4 3 9 3 12 0" stroke="#7a4a1e" stroke-width="2" fill="none"/><path d="M50 74v8M62 74v8" stroke="#c96f2e" stroke-width="3" stroke-linecap="round"/></svg>',
 "note": '<svg viewBox="0 0 100 100" role="img" aria-label="music note"><path d="M38 78V26l34-8v46" fill="none" stroke="#2a7f62" stroke-width="6" stroke-linejoin="round"/><path d="M38 26l34-8v14l-34 8z" fill="#57a773"/><ellipse cx="30" cy="80" rx="11" ry="8" fill="#ffd166" stroke="#b97d35" stroke-width="3" transform="rotate(-15 30 80)"/><ellipse cx="64" cy="66" rx="11" ry="8" fill="#ffd166" stroke="#b97d35" stroke-width="3" transform="rotate(-15 64 66)"/></svg>',
 "marsh": '<svg viewBox="0 0 100 100" role="img" aria-label="marsh reeds"><path d="M26 88V34M50 88V26M74 88V38" stroke="#35704a" stroke-width="5" stroke-linecap="round"/><ellipse cx="26" cy="26" rx="6" ry="13" fill="#8a5a2b" stroke="#6b4423" stroke-width="2"/><ellipse cx="50" cy="18" rx="6" ry="13" fill="#8a5a2b" stroke="#6b4423" stroke-width="2"/><ellipse cx="74" cy="30" rx="6" ry="13" fill="#8a5a2b" stroke="#6b4423" stroke-width="2"/><path d="M26 62c-10-8-14-18-14-30M74 66c10-8 14-18 14-30" stroke="#57a773" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M6 90c10-6 18 4 28-2s18 4 28-2 18 4 32-2" stroke="#4dabf7" stroke-width="5" fill="none" stroke-linecap="round"/></svg>',
 "nest": '<svg viewBox="0 0 100 100" role="img" aria-label="nest with eggs"><ellipse cx="38" cy="50" rx="11" ry="14" fill="#cfe8ff" stroke="#7fb3d5" stroke-width="3"/><ellipse cx="58" cy="47" rx="11" ry="14" fill="#ffe9a8" stroke="#d9a441" stroke-width="3"/><path d="M14 58c4 20 18 30 36 30s32-10 36-30c-12 6-24 8-36 8s-24-2-36-8z" fill="#b07d4f" stroke="#7a4a1e" stroke-width="3"/><path d="M20 66l14 8M42 72l12-8M64 70l14-6M28 76l16 4" stroke="#7a4a1e" stroke-width="3" stroke-linecap="round"/></svg>',
 "barrier": '<svg viewBox="0 0 100 100" role="img" aria-label="road barrier"><path d="M28 92L44 52h12l16 40z" fill="#9aa5b1" stroke="#5b6670" stroke-width="3"/><path d="M50 88V60" stroke="#fff" stroke-width="5" stroke-dasharray="7 6"/><rect x="12" y="34" width="76" height="13" rx="3" fill="#fff" stroke="#5b6670" stroke-width="3"/><path d="M20 47l10-13h12L32 47zM48 47l10-13h12L60 47zM76 47l8-10v10z" fill="#e63946"/><rect x="18" y="47" width="7" height="26" fill="#5b6670"/><rect x="75" y="47" width="7" height="26" fill="#5b6670"/></svg>',
}

def wrap_sentence(s):
    s = s.replace("\u2014", " \u2014 ")
    out = []
    for tok in re.split(r"(\s+)", s):
        if tok.strip() == "":
            out.append(tok)
            continue
        m = re.match(r"^([^\w]*)([\w'-]+)([^\w]*)$", tok)
        if not m:
            out.append(tok)
            continue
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
        h.append(f'<div class="check" data-para="{p}"><div class="check-q">这一段主要讲什么？（Main idea）</div><div class="opts">')
        for o in opts:
            h.append(f'<button class="opt" data-ans="{1 if o == ans else 0}">{o}</button>')
        h.append('</div><div class="fb"></div></div></div>')
    return "".join(h)

def footnotes_html():
    items = "".join(f"<li><b>{w}</b> — {d}</li>" for w, d in FOOTNOTES)
    return (f'<div class="card"><h2>课文脚注词</h2><ul class="footnotes">{items}</ul>'
            f'<div class="caption">{ICONS["sparrow"]}<p><i>{CAPTION}</i></p></div></div>')

def words_js():
    d = {}
    for k, (w, pos, gloss, fam, tier) in WORDS.items():
        ex = EXAMPLES.get(k)
        if not ex:
            for p, ss in PASSAGE.items():
                for s in ss:
                    if re.search(r"\b" + re.escape(w.split()[0]) + r"\w*\b", s, re.I):
                        ex = s
                        break
                if ex:
                    break
        d[k] = {"word": w, "pos": pos, "gloss": gloss, "family": fam, "tier": tier,
                "example": ex or "", "core": k in CORE}
    return json.dumps(d, ensure_ascii=False)

def data_js():
    return json.dumps({
        "vocMeaning": VOC_MEANING, "vocFill": VOC_FILL, "vocBank": VOC_BANK,
        "vocMatch": VOC_MATCH, "chunks": CHUNKS, "readQ": READ_Q,
        "numbers": NUMBERS, "scanQ": SCAN_Q, "timedQ": TIMED_Q,
        "selfQ": SELF_Q, "patterns": PATTERNS, "passage": PASSAGE, "core": CORE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#f2f8f0;color:#33302b}
header{background:linear-gradient(135deg,#a8dadc,#8fd18f 55%,#ffd166);color:#1f3d2b;padding:16px 16px 12px;text-align:center}
.brand{display:flex;align-items:center;justify-content:center;gap:12px}
.brand img{width:72px;height:72px;border-radius:50%;background:#fff8e6}
.brand .bname{font-size:19px;font-weight:800;text-align:left}
.brand .bsub{font-size:12px;text-align:left;opacity:.85}
header h1{margin:8px 0 0;font-size:24px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #2a7f62;background:#eef7f1;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#2a7f62;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#2a7f62;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#2a7f62;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#d3f9d8}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px}
.opt{display:block;width:100%;text-align:left;background:#f4fbf7;border:2px solid #9fd3b8;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#2a7f62}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.wcard{background:#fff;border:2px solid #bfe3cf;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#2a7f62;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.speak:disabled{opacity:.55}
.chip{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}
span.chip{cursor:default}
.chip.used{opacity:.35}.chip.sel{background:#4dabf7;color:#fff}
.built{min-height:44px;background:#f4fbf7;border:2px dashed #9fd3b8;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.food{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.food svg{width:64px;height:64px;flex:0 0 64px}
.caption{display:flex;gap:12px;align-items:center}.caption svg{width:88px;height:88px;flex:0 0 88px}
.footnotes{font-size:15px;line-height:1.6}
.grams button{background:#f4fbf7;border:2px solid #9fd3b8;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#2a7f62}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#33302b;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
.scanpara{background:#f4fbf7;border:2px dashed #9fd3b8;border-radius:12px;padding:12px;font-size:17px;line-height:1.7;margin:8px 0}
.timer{font-weight:800;color:#c96f2e}
.completion{display:none;text-align:center;padding:18px 12px}
.completion img{width:88px;height:88px;border-radius:50%}
.completion .made{font-size:19px;font-weight:800;margin-top:6px}
.completion .slogan{font-size:14px;color:#555;margin-top:4px}
footer{text-align:center;padding:22px 16px 30px;color:#445}
footer img{width:64px;height:64px;border-radius:50%}
footer .made{font-size:17px;font-weight:800;margin-top:6px}
footer .slogan{font-size:13px;color:#666;margin-top:4px}
"""

HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer 2 · Unit 2B — The 1,000-Year Bird Song</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone 吉祥物">
<div><div class="bname">LumiStone 光石语言学苑</div><div class="bsub">Reading Explorer 2 · Unit 2B</div></div></div>
<h1>🐦 The 1,000-Year Bird Song</h1><p>Animal Behavior · 沼泽麻雀的一千年歌声</p>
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
__FOOTNOTES__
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
<div class="card"><h2>🔢 数字侦探：课文里的数字</h2>
<button class="speak" data-audio="q_num">🔊 What is the number?</button>
<p class="hint">先猜一猜，再点数字。答对后做排序挑战（只看数字本身的大小）。</p><div id="numbers"></div>
<h3>排序挑战：按数字从小到大点</h3><div id="numrank"></div><div class="fb" id="rankfb"></div></div>
</section>
<section class="mode" id="m-skill">
<div class="card"><h2>技能攻略：Scanning for Details（扫描定位细节）</h2>
<button class="speak" data-audio="q_scan">🔊 Scan for the detail!</button>
<p class="big">有些问题不用读懂全文，只要<b>快速扫描定位</b>一个细节：人名、日期、地点、数字或原因。步骤是：</p>
<p class="big">1️⃣ 先看问题，圈出关键词（问的是数字？人名？地点？）<br>
2️⃣ 眼睛快速扫课文，只找关键词的“形状”——大写字母、数字、引号<br>
3️⃣ 找到后，只读那一句确认答案<br>
4️⃣ 不要逐字读全文，扫描就是快！</p>
<p class="big">例：问题问图片说明里的地名，就扫大写字母开头的词，在课文最后的图片说明里找到 <b>Delaware</b>。</p></div>
<div class="card"><h2>练习 1：扫描定位</h2><p class="hint">先回「课文精读」扫一遍找线索，再回来选。</p><div id="scanq"></div></div>
<div class="card"><h2>练习 2：限时扫描挑战</h2><p class="hint">先读问题，点开始后段落只显示 8 秒：快速扫描找答案，找到就点「我找到了！」。</p><div id="timedscan"></div></div>
</section>
<section class="mode" id="m-self">
<div class="card tier"><h2>知识点分层</h2><div id="tiers"></div></div>
<div class="card"><h2>句型宝库</h2><div id="patterns"></div></div>
<div class="card"><h2>终极自查（12 题）</h2><div id="selfq"></div><div class="scorebox" id="selfscore"></div>
<div class="completion" id="completion"><img src="assets/mascot.png" alt="LumiStone 吉祥物">
<div class="made">LumiStone语言学苑出品</div>
<div class="slogan">语言之中，遇见文化根脉 / Where Language Meets Heritage</div></div></div>
</section>
</main>
<footer><img src="assets/mascot.png" alt="LumiStone 吉祥物">
<div class="made">LumiStone语言学苑出品</div>
<div class="slogan">语言之中，遇见文化根脉 / Where Language Meets Heritage</div></footer>
__ICONS__
<div id="popup"><button class="x" onclick="document.getElementById('popup').style.display='none'">✕</button><div id="popbody"></div></div>
<noscript><p style="padding:16px">课文在「课文精读」页可直接阅读；练习需要开启 JavaScript。</p></noscript>
<script>
const WORDS=__WORDS__;
const DATA=__DATA__;
const AUDIO="assets/audio/";
let cur=null;
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t;}return a;}
function play(id,el){if(cur){cur.pause();}cur=new Audio(AUDIO+id+".mp3");cur.play().catch(()=>{});
 document.querySelectorAll(".sent.playing").forEach(s=>s.classList.remove("playing"));
 if(el&&el.classList.contains("sent")){el.classList.add("playing");cur.onended=()=>el.classList.remove("playing");}}
let stars=JSON.parse(localStorage.getItem("re2u2b_stars")||"{}");
function star(id){if(!stars[id]){stars[id]=1;localStorage.setItem("re2u2b_stars",JSON.stringify(stars));updStars();}}
function updStars(){document.getElementById("starnum").textContent=Object.keys(stars).length;}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{
 document.querySelectorAll("nav button").forEach(x=>x.classList.remove("on"));b.classList.add("on");
 document.querySelectorAll("section.mode").forEach(s=>s.classList.remove("on"));
 document.getElementById("m-"+b.dataset.mode).classList.add("on");window.scrollTo(0,0);});
document.querySelectorAll("[data-audio]").forEach(el=>el.addEventListener("click",e=>{if(e.target.classList.contains("w"))return;play(el.dataset.audio,el);}));
document.querySelectorAll("button.w").forEach(b=>b.onclick=e=>{e.stopPropagation();showWord(b.dataset.w);});
function showWord(k){const w=WORDS[k];if(!w)return;play("w_"+k);
 document.getElementById("popbody").innerHTML="<b>"+w.word+"</b> <span>"+w.pos+"</span><br>"+w.gloss+"<br><small>"+w.family+"</small>"+(w.example?"<br><i>"+w.example+"</i>":"")+'<br><button class="speak" onclick="play(\\'w_'+k+'\\')">🔊 再听一遍</button>';
 document.getElementById("popup").style.display="block";}
function mcq(container,items,prefix){items.forEach((it,i)=>{const d=document.createElement("div");d.className="card";
 d.innerHTML="<div class='check-q'>"+(i+1)+". "+it.q+"</div>";const fb=document.createElement("div");fb.className="fb";let tried=false;
 shuffle(it.opts).forEach(o=>{const b=document.createElement("button");b.className="opt";b.textContent=o;
  b.onclick=()=>{if(o===it.ans){b.classList.add("right");fb.textContent="✅ 答对了！";if(!tried)star(prefix+i);play("fb_yes");}
   else{b.classList.add("wrong");tried=true;fb.textContent="❌ 再想想，回课文找找线索。";play("fb_try");}};
  d.appendChild(b);});d.appendChild(fb);container.appendChild(d);});}
// paragraph main idea checks: shuffle the static option buttons at render time
document.querySelectorAll(".check").forEach(c=>{let tried=false;const fb=c.querySelector(".fb");
 const box=c.querySelector(".opts");
 shuffle(Array.from(box.querySelectorAll(".opt"))).forEach(b=>box.appendChild(b));
 box.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{if(b.dataset.ans==="1"){b.classList.add("right");fb.textContent="✅ 对！这就是本段大意。";if(!tried)star("mi-"+c.dataset.para);play("fb_yes");}
  else{b.classList.add("wrong");tried=true;fb.textContent="❌ 再读读第一句和最后一句。";play("fb_try");}});});
// vocab cards (20 core words)
const wg=document.getElementById("wordgrid");
DATA.core.forEach(k=>{const w=WORDS[k];const d=document.createElement("div");d.className="wcard";
 d.innerHTML="<b>"+w.word+"</b> <span class='pos'>"+w.pos+"</span><div class='gloss'>"+w.gloss+"</div><div class='fam'>"+w.family+"</div><div class='ex'>"+w.example+"</div>";
 const b1=document.createElement("button");b1.className="speak";b1.textContent="🔊 单词";b1.onclick=()=>play("w_"+k);
 const b2=document.createElement("button");b2.className="speak";b2.textContent="🔊 例句";b2.onclick=()=>play("x_"+k);
 d.appendChild(b1);d.appendChild(document.createTextNode(" "));d.appendChild(b2);wg.appendChild(d);});
mcq(document.getElementById("vocmeaning"),DATA.vocMeaning.map(v=>({q:v[0],opts:v[1],ans:v[2]})),"vm");
(function(){const c=document.getElementById("vocfill");
 DATA.vocFill.forEach((v,i)=>{const d=document.createElement("div");d.className="card";d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>";
  const fb=document.createElement("div");fb.className="fb";let tried=false;
  shuffle(DATA.vocBank).forEach(o=>{const b=document.createElement("button");b.className="chip";b.textContent=o;
   b.onclick=()=>{if(o===v[1]){b.classList.add("sel");fb.textContent="✅ 答对了！";if(!tried)star("vf"+i);play("fb_yes");}else{b.classList.add("used");tried=true;fb.textContent="❌ 不对，再试一个。";play("fb_try");}};
   d.appendChild(b);});d.appendChild(fb);c.appendChild(d);});})();
(function(){const c=document.getElementById("vocmatch");let sel=null,done=0;
 shuffle(DATA.vocMatch).forEach(m=>{const row=document.createElement("div");row.className="matchrow";
  const bw=document.createElement("button");bw.className="opt match-word";bw.textContent=m[0];
  bw.onclick=()=>{sel=m[0];c.querySelectorAll(".match-word").forEach(x=>x.style.outline="");bw.style.outline="3px solid #4dabf7";};
  row.appendChild(bw);c.appendChild(row);});
 const dwrap=document.createElement("div");dwrap.id="matchdefs";c.appendChild(dwrap);
 shuffle(DATA.vocMatch.map(m=>m[1])).forEach(df=>{const b=document.createElement("button");b.className="opt match-def";b.textContent=df;
  b.onclick=()=>{const m=DATA.vocMatch.find(x=>x[1]===df);
   if(sel&&m[0]===sel){b.classList.add("right");done++;star("match-"+sel);play("fb_yes");if(done===DATA.vocMatch.length)play("fb_done");}
   else{b.classList.add("wrong");play("fb_try");setTimeout(()=>b.classList.remove("wrong"),800);}};
  dwrap.appendChild(b);});})();
// chunks: pool chips shuffled at render time
(function(){const c=document.getElementById("chunks");
 DATA.chunks.forEach((ch,i)=>{const d=document.createElement("div");d.className="card";
  d.innerHTML="<div class='check-q'>句子 "+(i+1)+"</div><p>"+ch[1].map(x=>"<span class='chip'>"+x+"</span>").join(" ")+"</p><p class='hint'>"+ch[2]+"</p><div class='check-q'>现在把语块按正确顺序点回来：</div>";
  const built=document.createElement("div");built.className="built";d.appendChild(built);
  const pool=document.createElement("div");pool.className="pool";d.appendChild(pool);
  const fb=document.createElement("div");fb.className="fb";d.appendChild(fb);
  let pos=0,tried=false;
  shuffle(ch[1]).forEach(x=>{const b=document.createElement("button");b.className="chip";b.textContent=x;
   b.onclick=()=>{if(x===ch[1][pos]){b.classList.add("used");b.disabled=true;built.textContent+=(pos?" ":"")+x;pos++;
     if(pos===ch[1].length){fb.textContent="✅ 拼对了！点句子听一遍。";if(!tried)star("ch"+i);play("s_"+ch[0]);}}
    else{tried=true;fb.textContent="❌ 顺序不对，想想谁先谁后。";play("fb_try");}};
   pool.appendChild(b);});
  const bp=document.createElement("button");bp.className="speak";bp.textContent="🔊 听整句";bp.onclick=()=>play("s_"+ch[0]);d.appendChild(bp);
  c.appendChild(d);});})();
mcq(document.getElementById("readq"),DATA.readQ.map(v=>({q:"["+v[0]+"] "+v[1],opts:v[2],ans:v[3]})),"rq");
// number detective: option order shuffled per item, ranking chips shuffled
(function(){const c=document.getElementById("numbers");const opts=[2,615,1000,2008,2009];
 const fmt=v=>(v>=2000&&v<=2099)?String(v):v.toLocaleString("en-US");
 DATA.numbers.forEach((s,i)=>{const d=document.createElement("div");d.className="food";
  d.innerHTML=document.getElementById("icon-"+s[2]).innerHTML+"<div><b>"+s[0]+"</b><div class='grams'></div><div class='fb'></div></div>";
  const g=d.querySelector(".grams"),fb=d.querySelector(".fb");let tried=false;
  shuffle(opts).forEach(gr=>{const b=document.createElement("button");b.textContent=fmt(gr);
   b.onclick=()=>{if(gr===s[1]){b.classList.add("right");fb.textContent="✅ "+fmt(s[1])+"！";if(!tried)star("nm"+i);play("fb_yes");}
    else{b.classList.add("wrong");tried=true;fb.textContent="❌ 不对，再猜。";play("fb_try");}};
   g.appendChild(b);});c.appendChild(d);});
 const rc=document.getElementById("numrank");const order=DATA.numbers.slice().sort((a,b)=>a[1]-b[1]).map(s=>s[0]);let pos=0,rtried=false;
 shuffle(DATA.numbers).forEach(s=>{const b=document.createElement("button");b.className="chip";b.textContent=s[0];
  b.onclick=()=>{if(s[0]===order[pos]){b.classList.add("used");b.disabled=true;pos++;
    if(pos===order.length){document.getElementById("rankfb").textContent="✅ 排序全对！2 最小，2009 最大。";if(!rtried)star("rank");play("fb_done");}}
   else{rtried=true;document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。";play("fb_try");}};
  rc.appendChild(b);});})();
// skill: scanning practice + timed scanning challenge
mcq(document.getElementById("scanq"),DATA.scanQ.map(v=>({q:v[0],opts:v[1],ans:v[2]})),"sc");
(function(){const c=document.getElementById("timedscan");
 DATA.timedQ.forEach((v,i)=>{const d=document.createElement("div");d.className="card";
  d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>";
  const body=document.createElement("div");body.className="scanpara";body.style.display="none";
  body.textContent="Paragraph "+v[4]+": "+DATA.passage[v[4]].join(" ");d.appendChild(body);
  const start=document.createElement("button");start.className="speak";start.textContent="▶ 开始扫描（8秒）";d.appendChild(start);
  const found=document.createElement("button");found.className="speak";found.textContent="🙋 我找到了！";found.style.display="none";d.appendChild(found);
  const opts=document.createElement("div");opts.className="timedopts";opts.style.display="none";d.appendChild(opts);
  const fb=document.createElement("div");fb.className="fb";d.appendChild(fb);let tried=false,iv=null;
  shuffle(v[1]).forEach(o=>{const b=document.createElement("button");b.className="opt";b.textContent=o;
   b.onclick=()=>{if(o===v[2]){b.classList.add("right");fb.textContent="✅ 扫描成功！";if(!tried)star("ts"+i);play("fb_yes");body.style.display="block";}
    else{b.classList.add("wrong");tried=true;fb.textContent="❌ 再想想：关键词的“形状”是什么？大写字母还是数字？";play("fb_try");}};
   opts.appendChild(b);});
  function finish(){if(iv)clearInterval(iv);body.style.display="none";found.style.display="none";opts.style.display="block";start.textContent="时间到！选答案：";}
  start.onclick=()=>{body.style.display="block";found.style.display="inline-block";start.disabled=true;let t=8;start.innerHTML="扫描中… <span class='timer'>"+t+"</span>";
   iv=setInterval(()=>{t--;start.innerHTML="扫描中… <span class='timer'>"+t+"</span>";if(t<=0)finish();},1000);};
  found.onclick=finish;
  c.appendChild(d);});})();
// tiers + patterns
(function(){const t=document.getElementById("tiers");const names={1:"⭐ 必须掌握",2:"🔥 高频",3:"👀 先认识"};
 [1,2,3].forEach(lv=>{const h=document.createElement("h3");h.textContent=names[lv];t.appendChild(h);
  const ul=document.createElement("ul");
  Object.keys(WORDS).filter(k=>WORDS[k].tier===lv).forEach(k=>{const li=document.createElement("li");
   li.innerHTML="<b>"+WORDS[k].word+"</b> "+WORDS[k].pos+" "+WORDS[k].gloss;ul.appendChild(li);});
  t.appendChild(ul);});
 const pc=document.getElementById("patterns");
 DATA.patterns.forEach(p=>{const d=document.createElement("div");d.className="card";
  d.innerHTML="<b>"+p[0]+"</b> — "+p[1]+"<br><i>"+p[2]+"</i>";pc.appendChild(d);});})();
// self check: options shuffled; completion element revealed at the end
(function(){const c=document.getElementById("selfq");let score=0,answered=0;
 DATA.selfQ.forEach((v,i)=>{const d=document.createElement("div");d.className="card";
  d.innerHTML="<div class='check-q'>"+(i+1)+". "+v[0]+"</div>";const fb=document.createElement("div");fb.className="fb";let done=false;
  shuffle(v[1]).forEach(o=>{const b=document.createElement("button");b.className="opt";b.textContent=o;
   b.onclick=()=>{if(done)return;done=true;answered++;
    if(o===v[2]){b.classList.add("right");score++;star("self"+i);fb.textContent="✅";play("fb_yes");}
    else{b.classList.add("wrong");fb.textContent="❌ 正确答案："+v[2];play("fb_try");}
    if(answered===DATA.selfQ.length){document.getElementById("selfscore").textContent="自查得分："+score+" / "+DATA.selfQ.length+(score>=10?" 🎉 学精学透！":score>=7?" 👍 再复习错题。":" 💪 回到课文精读再练一遍。");
     document.getElementById("completion").style.display="block";play("fb_done");}};
   d.appendChild(b);});d.appendChild(fb);c.appendChild(d);});})();
// stars: main idea 7 + voc meaning 8 + voc fill 8 + match 6 + chunks 7 + readQ 10
//        + numbers 5 + ranking 1 + skill scan 4 + timed scan 2 + self check 12 = 70
document.getElementById("startotal").textContent=7+8+8+6+7+10+5+1+4+2+12;
updStars();
</script></body></html>
"""

def build():
    verify()
    icons_html = "".join(f'<span style="display:none" id="icon-{k}">{v}</span>'
                         for k, v in ICONS.items())
    html = (HTML.replace("__CSS__", CSS)
                .replace("__PASSAGE__", passage_html())
                .replace("__FOOTNOTES__", footnotes_html())
                .replace("__ICONS__", icons_html)
                .replace("__WORDS__", words_js())
                .replace("__DATA__", data_js()))
    open(os.path.join(APP, "index.html"), "w").write(html)
    print("built index.html", len(html))

if __name__ == "__main__":
    build()
