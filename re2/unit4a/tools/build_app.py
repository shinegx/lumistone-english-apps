# -*- coding: utf-8 -*-
"""Build RE2 Unit 4A app index.html; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 4 Traditions and Rituals,
Reading A "Living Treasures". Sources/uncertainties: see source_notes.md.
Shuffle: Fisher-Yates at render time for EVERY choice item; answer judged by
option identity/text, never stored position. Stored order also varied."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4a")

PASSAGE = {
 "A": [
  "The Tower of Pisa. Machu Picchu. The Taj Mahal.",
  "You probably know them as famous UNESCO World Heritage sites\u2014structures and monuments of great cultural value.",
  "But what about the Mediterranean diet? The Beijing opera? Or the art of pizza-making in Naples?",
  "What do these have in common?",
 ],
 "B": [
  "Traditions like these are known as \u201cintangible cultural heritage.\u201d",
  "In contrast to UNESCO World Heritage sites, intangible heritage does not include buildings like palaces and temples.",
  "Instead, it includes traditional art forms, such as music, dance, and craft-making\u2014living traditions that are an important part of a place's culture.",
 ],
 "C": [
  "UNESCO began to identify cultural traditions in 2008.",
  "Among the first on their list were the Puppet Theater of Sicily and Mexico's Day of the Dead festival.",
  "By 2017, UNESCO had approved more than 300 diverse practices.",
  "These include cultural events like the Chinese Dragon Boat Festival; performing arts including Spanish flamenco; martial arts such as Brazilian capoeira and Korean Taekkyeon; and handicrafts like Japanese washi paper-making.",
 ],
 "D": [
  "In 2010, UNESCO also began to include important regional cuisines, starting with French and Mexican food.",
  "Several other types of food and drink have since been added, such as Korean kimchi and Croatian gingerbread.",
  "Arabic coffee was included in 2015.",
  "The sharing of coffee has been an important aspect of Arab hospitality for centuries, according to UNESCO, and is \u201ca symbol of generosity.\u201d",
 ],
 "E": [
  "Cultural rituals are an important part of the UNESCO list.",
  "An example is the Tlemcen wedding ritual in Algeria.",
  "The ritual begins in the bride's parents' home, where friends and female relatives help the bride prepare for the ceremony.",
  "The bride is first dressed in a golden silk dress.",
  "Symbolic henna designs are applied to her hands.",
  "Before leaving the house for the ceremony, her face is wrapped in a golden silk veil.",
  "Later, during the wedding feast, the bride removes her veil, ready to be married.",
  "The tradition has passed from one generation to the next, and marks the community's cultural identity.",
 ],
 "F": [
  "Some of the cultural items on the list are dying out and in need of protection.",
  "An example is Al Sadu\u2014traditional weaving in the United Arab Emirates.",
  "The tradition was once widely practiced by communities of desert Bedouin women.",
  "However, many Bedouin have now moved to cities, and so the practice has begun to disappear.",
  "Today, Al Sadu is mostly practiced by older women whose numbers are declining.",
 ],
 "G": [
  "The main goal of UNESCO is to promote peace through respect for the world's varied cultures and common humanity.",
  "It hopes that by bringing attention to cultural traditions such as Al Sadu, they will be more likely to survive.",
  "Cultural traditions are important to fight for, says C\u00e9cile Duvelle of UNESCO.",
  "\u201cThe more globalized the world becomes,\u201d she says, \u201cthe more important it is not to lose these traditional roots.\u201d",
 ],
}
HEADINGS = {"E": "Protecting Cultural Roots"}
CAPTIONS = []

WORDS = {
 "ceremony": ("ceremony", "n.", "仪式；典礼", "prepare for the ceremony 为仪式做准备", 1),
 "wrap": ("wrap", "v.", "包裹；包住", "her face is wrapped in a golden silk veil 她的脸裹在金色丝面纱里；wrapped 过去分词", 1),
 "symbol": ("symbol", "n.", "象征；符号", "a symbol of generosity 慷慨的象征", 1),
 "approve": ("approve", "v.", "批准；认可", "UNESCO had approved more than 300 diverse practices 已批准 300 多种习俗", 1),
 "wedding": ("wedding", "n.", "婚礼", "the Tlemcen wedding ritual 特莱姆森婚礼仪式", 1),
 "site": ("site", "n.", "地点；遗址", "World Heritage sites 世界遗产地；sites 复数", 1),
 "diverse": ("diverse", "adj.", "多样的；各种各样的", "more than 300 diverse practices 300 多种多样的习俗", 1),
 "craft": ("craft", "n.", "手工艺；工艺", "craft-making 手工艺制作；handicrafts 手工艺品", 1),
 "identity": ("identity", "n.", "身份；认同", "the community's cultural identity 社区的文化认同", 1),
 "promote": ("promote", "v.", "促进；推广", "to promote peace 促进和平", 1),
 "intangible": ("intangible", "adj.", "非物质的；无形的", "intangible cultural heritage 非物质文化遗产", 2),
 "heritage": ("heritage", "n.", "遗产；传统", "World Heritage sites 世界遗产地", 2),
 "tradition": ("tradition", "n.", "传统", "living traditions 活的传统；traditional adj. 传统的", 2),
 "ritual": ("ritual", "n.", "仪式；礼仪", "Cultural rituals 文化仪式", 2),
 "bride": ("bride", "n.", "新娘", "the bride's parents' home 新娘父母的家", 2),
 "veil": ("veil", "n.", "面纱", "a golden silk veil 金色丝面纱", 2),
 "cuisine": ("cuisine", "n.", "菜肴；烹饪", "important regional cuisines 重要的地方菜系", 2),
 "hospitality": ("hospitality", "n.", "好客；款待", "Arab hospitality 阿拉伯人的好客", 2),
 "generosity": ("generosity", "n.", "慷慨", "a symbol of generosity 慷慨的象征；generous adj. 慷慨的", 2),
 "generation": ("generation", "n.", "一代人", "from one generation to the next 代代相传", 2),
 "structure": ("structure", "n.", "建筑；结构", "structures and monuments 建筑和纪念碑", 3),
 "monument": ("monument", "n.", "纪念碑；古迹", "structures and monuments 建筑和纪念碑", 3),
 "cultural": ("cultural", "adj.", "文化的", "great cultural value 巨大的文化价值；culture n. 文化", 3),
 "value": ("value", "n.", "价值", "of great cultural value 具有巨大文化价值", 3),
 "palace": ("palace", "n.", "宫殿", "buildings like palaces and temples 宫殿和寺庙等建筑", 3),
 "temple": ("temple", "n.", "寺庙；庙宇", "palaces and temples 宫殿和寺庙", 3),
 "identify": ("identify", "v.", "识别；认定", "began to identify cultural traditions 开始认定文化传统", 3),
 "practice": ("practice", "n.", "习俗；做法", "300 diverse practices 300 种习俗；practiced v. 实行", 3),
 "festival": ("festival", "n.", "节日；庆典", "the Chinese Dragon Boat Festival 中国端午节", 3),
 "performing": ("performing", "adj.", "表演的", "performing arts 表演艺术", 3),
 "martial": ("martial", "adj.", "武术的；军事的", "martial arts 武术", 3),
 "handicraft": ("handicraft", "n.", "手工艺品", "handicrafts like Japanese washi paper-making 如日本和纸制作的手工艺", 3),
 "regional": ("regional", "adj.", "地方的；区域的", "important regional cuisines 重要的地方菜系", 3),
 "kimchi": ("kimchi", "n.", "泡菜（韩国）", "Korean kimchi 韩国泡菜", 3),
 "gingerbread": ("gingerbread", "n.", "姜饼", "Croatian gingerbread 克罗地亚姜饼", 3),
 "coffee": ("coffee", "n.", "咖啡", "Arabic coffee was included in 2015. 阿拉伯咖啡 2015 年入选。", 3),
 "sharing": ("sharing", "n.", "分享", "The sharing of coffee 分享咖啡", 3),
 "aspect": ("aspect", "n.", "方面", "an important aspect of Arab hospitality 阿拉伯好客文化的重要方面", 3),
 "century": ("century", "n.", "世纪", "for centuries 几个世纪以来；centuries 复数", 3),
 "relative": ("relative", "n.", "亲戚", "female relatives 女性亲戚", 3),
 "dress": ("dress", "n.", "连衣裙；礼服", "a golden silk dress 金色丝质礼服；dressed 穿着", 3),
 "symbolic": ("symbolic", "adj.", "象征性的", "Symbolic henna designs 象征性的指甲花图案", 3),
 "henna": ("henna", "n.", "指甲花（染料）", "Symbolic henna designs are applied to her hands. 她手上画了象征性指甲花图案。", 3),
 "feast": ("feast", "n.", "盛宴；宴席", "during the wedding feast 在婚宴期间", 3),
 "community": ("community", "n.", "社区；群体", "the community's cultural identity 社区的文化认同", 3),
 "item": ("item", "n.", "项目；条目", "Some of the cultural items 一些文化项目", 3),
 "protection": ("protection", "n.", "保护", "in need of protection 需要保护；protect v. 保护", 3),
 "weaving": ("weaving", "n.", "编织", "traditional weaving 传统编织；weave v. 编织", 3),
 "desert": ("desert", "n.", "沙漠", "desert Bedouin women 沙漠贝都因妇女", 3),
 "disappear": ("disappear", "v.", "消失", "has begun to disappear 已经开始消失", 3),
 "decline": ("decline", "v.", "减少；衰落", "whose numbers are declining 其人数正在减少", 3),
 "survive": ("survive", "v.", "存活；延续", "more likely to survive 更有可能延续下去", 3),
 "globalized": ("globalized", "adj.", "全球化的", "The more globalized the world becomes 世界越全球化", 3),
 "root": ("root", "n.", "根；根源", "these traditional roots 这些传统根源；roots 复数", 3),
}
SURFACE = {
 "structures": "structure", "monuments": "monument", "cultural": "cultural",
 "value": "value", "traditions": "tradition", "intangible": "intangible",
 "heritage": "heritage", "sites": "site", "palaces": "palace", "temples": "temple",
 "craft-making": "craft", "identify": "identify", "festival": "festival",
 "approved": "approve", "diverse": "diverse", "practices": "practice",
 "performing": "performing", "martial": "martial", "handicrafts": "handicraft",
 "regional": "regional", "cuisines": "cuisine", "kimchi": "kimchi",
 "gingerbread": "gingerbread", "coffee": "coffee", "sharing": "sharing",
 "aspect": "aspect", "hospitality": "hospitality", "centuries": "century",
 "symbol": "symbol", "generosity": "generosity", "rituals": "ritual",
 "wedding": "wedding", "ritual": "ritual", "bride": "bride",
 "relatives": "relative", "ceremony": "ceremony", "dressed": "dress",
 "dress": "dress", "symbolic": "symbolic", "henna": "henna",
 "wrapped": "wrap", "veil": "veil", "feast": "feast",
 "generation": "generation", "community": "community", "identity": "identity",
 "items": "item", "protection": "protection", "weaving": "weaving",
 "practiced": "practice", "desert": "desert", "disappear": "disappear",
 "declining": "decline", "promote": "promote", "survive": "survive",
 "globalized": "globalized", "roots": "root",
}
CORE = ["ceremony", "wrap", "symbol", "approve", "wedding", "site", "diverse",
        "craft", "identity", "promote", "intangible", "heritage", "tradition",
        "ritual", "bride", "veil", "cuisine", "hospitality", "generosity", "generation"]
EXAMPLES = {
 "ceremony": "The wedding ceremony starts at ten o'clock.",
 "wrap": "Please wrap the gift in red paper.",
 "symbol": "The dove is a symbol of peace.",
 "approve": "The teacher approved our plan for the festival.",
 "wedding": "We went to a wedding last Sunday.",
 "site": "The Great Wall is a famous World Heritage site.",
 "diverse": "Our class has students from diverse cultures.",
 "craft": "She learned the craft of paper-making from her grandmother.",
 "identity": "Language is an important part of cultural identity.",
 "promote": "Music can promote peace between countries.",
 "intangible": "Dance is an example of intangible cultural heritage.",
 "heritage": "We should protect our cultural heritage.",
 "tradition": "Eating dumplings is a family tradition.",
 "ritual": "Drinking tea together is a daily ritual in their home.",
 "bride": "The bride wore a red dress at the ceremony.",
 "veil": "The bride removed her veil during the feast.",
 "cuisine": "French cuisine is famous around the world.",
 "hospitality": "Thank you for your warm hospitality.",
 "generosity": "His generosity helped many poor students.",
 "generation": "This skill has passed from one generation to the next.",
}

MAIN_IDEAS = {
 "A": (["Famous buildings are the only treasures in the world.", "Besides famous sites, traditions like opera and pizza-making may also be treasures.", "The Tower of Pisa is in Naples."], "Besides famous sites, traditions like opera and pizza-making may also be treasures."),
 "B": (["Palaces and temples are intangible heritage.", "Music and dance are not part of culture.", "Intangible heritage means living traditions, not buildings."], "Intangible heritage means living traditions, not buildings."),
 "C": (["The Dragon Boat Festival was the first item on the list.", "UNESCO approved only three practices by 2017.", "Since 2008, UNESCO has listed hundreds of diverse cultural practices."], "Since 2008, UNESCO has listed hundreds of diverse cultural practices."),
 "D": (["Food and drink traditions, like kimchi and Arabic coffee, also joined the list.", "French food was included in 2015.", "Coffee is not part of Arab culture."], "Food and drink traditions, like kimchi and Arabic coffee, also joined the list."),
 "E": (["The bride prepares for the ceremony alone.", "The bride removes her veil before leaving home.", "The Tlemcen wedding ritual shows how a tradition marks cultural identity."], "The Tlemcen wedding ritual shows how a tradition marks cultural identity."),
 "F": (["Bedouin women have stopped moving to cities.", "Al Sadu weaving is growing quickly in cities.", "Some traditions like Al Sadu are dying out and need protection."], "Some traditions like Al Sadu are dying out and need protection."),
 "G": (["UNESCO wants to protect traditions to promote peace and respect.", "Globalization makes traditions unimportant.", "Al Sadu will certainly disappear next year."], "UNESCO wants to protect traditions to promote peace and respect."),
}

VOC_MEANING = [
 ("Friends and relatives help the bride prepare for the ___.", ["festival", "feast", "ceremony"], "ceremony", "help the bride prepare for the ceremony"),
 ("Her face is ___ in a golden silk veil.", ["applied", "dressed", "wrapped"], "wrapped", "her face is wrapped in a golden silk veil"),
 ("Sharing coffee is a ___ of generosity.", ["root", "symbol", "practice"], "symbol", "a symbol of generosity"),
 ("By 2017, UNESCO had ___ more than 300 diverse practices.", ["approved", "promoted", "identified"], "approved", "UNESCO had approved more than 300 diverse practices"),
 ("An example is the Tlemcen ___ ritual in Algeria.", ["weaving", "wedding", "coffee"], "wedding", "the Tlemcen wedding ritual in Algeria"),
 ("You probably know them as famous UNESCO World Heritage ___.", ["items", "sites", "roots"], "sites", "famous UNESCO World Heritage sites"),
 ("UNESCO had approved more than 300 ___ practices.", ["regional", "symbolic", "diverse"], "diverse", "more than 300 diverse practices"),
 ("It includes music, dance, and ___-making.", ["coffee", "paper", "craft"], "craft", "music, dance, and craft-making"),
]
VOC_BANK = ["identity", "promote", "intangible", "heritage", "tradition", "ritual", "bride", "veil"]
VOC_FILL = [
 ("The tradition marks the community's cultural ___.", "identity"),
 ("The main goal of UNESCO is to ___ peace.", "promote"),
 ("Traditions like these are known as ___ cultural heritage.", "intangible"),
 ("They are famous UNESCO World ___.", "heritage"),
 ("The ___ has passed from one generation to the next.", "tradition"),
 ("An example is the Tlemcen wedding ___ in Algeria.", "ritual"),
 ("The ___ is first dressed in a golden silk dress.", "bride"),
 ("Later, the bride removes her ___.", "veil"),
]
VOC_MATCH = [
 ("ceremony", "a formal event with special actions"),
 ("diverse", "very different from each other"),
 ("identity", "who a person or group is"),
 ("promote", "to help something grow or succeed"),
 ("intangible", "not a physical thing you can touch"),
 ("generation", "all the people born at about the same time"),
]
CHUNKS = [
 ("a2", ["You probably know them as famous UNESCO World Heritage sites\u2014", "structures and monuments", "of great cultural value."],
  "know them as… = 把它们看作……；破折号后补充说明 sites 是什么；of great cultural value = 具有巨大文化价值。"),
 ("b3", ["Instead, it includes traditional art forms,", "such as music, dance, and craft-making\u2014", "living traditions that are an important part of a place's culture."],
  "instead = 相反；such as = 例如；that are… 修饰 traditions = 构成一个地方文化重要部分的活传统。"),
 ("c4", ["These include cultural events like the Chinese Dragon Boat Festival;", "performing arts including Spanish flamenco;", "martial arts such as Brazilian capoeira and Korean Taekkyeon;", "and handicrafts like Japanese washi paper-making."],
  "include…like / including / such as 都是举例；分号把四类例子分开：文化活动、表演艺术、武术、手工艺。"),
 ("d4", ["The sharing of coffee", "has been an important aspect of Arab hospitality for centuries,", "according to UNESCO,", "and is \u201ca symbol of generosity.\u201d"],
  "The sharing of coffee = 分享咖啡这件事（动名词作主语）；has been…for centuries = 几个世纪以来一直是；according to = 据……所说。"),
 ("e3", ["The ritual begins in the bride's parents' home,", "where friends and female relatives", "help the bride prepare for the ceremony."],
  "where 引导定语从句 = 在那里；help sb. prepare for… = 帮助某人准备……。"),
 ("e8", ["The tradition has passed", "from one generation to the next,", "and marks the community's cultural identity."],
  "pass from one generation to the next = 代代相传；mark = 标志着、体现。"),
 ("g1", ["The main goal of UNESCO", "is to promote peace", "through respect for the world's varied cultures and common humanity."],
  "goal is to do… = 目标是做……；promote peace through respect = 通过尊重来促进和平。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How to build famous monuments.", "UNESCO's list of living cultural traditions and why they matter.", "Wedding dresses in Algeria."],
  "UNESCO's list of living cultural traditions and why they matter.", None),
 ("DETAIL 细节", "Which of these is intangible cultural heritage?",
  ["The Beijing opera.", "A palace.", "The Taj Mahal."],
  "The Beijing opera.", "The Beijing opera? Or the art of pizza-making in Naples?"),
 ("SCANNING 扫描", "When did UNESCO begin to identify cultural traditions?",
  ["In 2017.", "In 2008.", "In 2010."],
  "In 2008.", "UNESCO began to identify cultural traditions in 2008"),
 ("DETAIL 细节", "By 2017, how many practices had UNESCO approved?",
  ["More than 30.", "Exactly 300.", "More than 300."],
  "More than 300.", "UNESCO had approved more than 300 diverse practices"),
 ("DETAIL 细节", "When was Arabic coffee included?",
  ["In 2015.", "In 2017.", "In 2010."],
  "In 2015.", "Arabic coffee was included in 2015"),
 ("VOCAB 词义", 'In paragraph F, "dying out" is closest in meaning to ___.',
  ["moving to cities", "disappearing", "growing fast"], "disappearing", "are dying out and in need of protection"),
 ("INFERENCE 推理", "Why is Al Sadu in danger?",
  ["Older women no longer know how to weave.", "Many Bedouin moved to cities and fewer women practice it.", "UNESCO removed it from the list."],
  "Many Bedouin moved to cities and fewer women practice it.", "many Bedouin have now moved to cities"),
 ("DETAIL 细节", "What is UNESCO's main goal?",
  ["To build more World Heritage sites.", "To stop globalization.", "To promote peace through respect for cultures."],
  "To promote peace through respect for cultures.", "The main goal of UNESCO is to promote peace through respect"),
]
NUMBERS = [
 ("Year UNESCO began to identify cultural traditions", 2008, "calendar"),
 ("Year regional cuisines began to be included", 2010, "cuisine"),
 ("Year Arabic coffee was included", 2015, "coffee"),
 ("Year by which over 300 practices were approved", 2017, "list"),
 ("Diverse practices approved by 2017 (more than ___)", 300, "people"),
]
# Using context for unfamiliar vocabulary: newly written items.
SKILL_FACT = [
 ("You read: \u201cintangible heritage does not include buildings like palaces and temples.\u201d From context, intangible means ___.",
  ["made of silk", "not a building you can touch", "very old and famous"], "not a building you can touch", "intangible heritage does not include buildings like palaces and temples"),
 ("You read: \u201cThe sharing of coffee has been an important aspect of Arab hospitality.\u201d Hospitality probably means ___.",
  ["being welcoming to guests", "making coffee quickly", "selling drinks"], "being welcoming to guests", "an important aspect of Arab hospitality"),
 ("You read: \u201cSome cultural items are dying out and in need of protection.\u201d Dying out means ___.",
  ["disappearing", "moving abroad", "becoming more popular"], "disappearing", "are dying out and in need of protection"),
 ("You read: \u201cmarks the community's cultural identity.\u201d Identity here means ___.",
  ["a golden veil", "a wedding dress", "who the community is"], "who the community is", "marks the community's cultural identity"),
 ("You read: \u201cnot to lose these traditional roots.\u201d Roots here means ___.",
  ["parts of a tree", "the origins of a culture", "old buildings"], "the origins of a culture", "not to lose these traditional roots"),
]
SKILL_SIGNAL = [
 ("Which words in the passage help you guess \u201ccuisines\u201d?",
  ["palaces and temples", "golden silk veil", "French and Mexican food"], "French and Mexican food", "starting with French and Mexican food"),
 ("Which words help you guess \u201cveil\u201d?",
  ["promote peace", "her face is wrapped in it", "more than 300 practices"], "her face is wrapped in it", "her face is wrapped in a golden silk veil"),
 ("Which phrase is a context clue for \u201cdiverse\u201d?",
  ["many different kinds of practices", "in the bride's parents' home", "ready to be married"], "many different kinds of practices", "more than 300 diverse practices"),
 ("To guess an unfamiliar word, first you should ___.",
  ["look at the words around it", "translate every word", "stop reading"], "look at the words around it", "In contrast to UNESCO World Heritage sites"),
]
LISTEN_Q = [
 ("b1", "What are traditions like these known as?",
  ["Regional cuisines.", "Intangible cultural heritage.", "World Heritage sites."], "Intangible cultural heritage."),
 ("c3", "How many diverse practices had UNESCO approved by 2017?",
  ["More than 300.", "Exactly 30.", "Fewer than 100."], "More than 300."),
 ("d3", "What was included in 2015?",
  ["Arabic coffee.", "French food.", "Korean kimchi."], "Arabic coffee."),
 ("e6", "What is the bride's face wrapped in before leaving the house?",
  ["Henna designs.", "A golden silk veil.", "A golden silk dress."], "A golden silk veil."),
 ("f5", "Who mostly practices Al Sadu today?",
  ["Young women in cities.", "Older women.", "Desert visitors."], "Older women."),
]
SELF_Q = [
 ("UNESCO began to identify cultural traditions in ___.", ["2010", "2015", "2008"], "2008", "UNESCO began to identify cultural traditions in 2008"),
 ("Arabic coffee was included in ___.", ["2017", "2008", "2015"], "2015", "Arabic coffee was included in 2015"),
 ("The Tlemcen wedding ritual is in ___.", ["Algeria", "Mexico", "Japan"], "Algeria", "the Tlemcen wedding ritual in Algeria"),
 ("The bride is first dressed in a golden ___ dress.", ["paper", "wool", "silk"], "silk", "dressed in a golden silk dress"),
 ("Al Sadu is traditional ___ in the United Arab Emirates.", ["cooking", "dance", "weaving"], "weaving", "Al Sadu\u2014traditional weaving in the United Arab Emirates"),
 ("UNESCO's main goal is to promote ___.", ["peace", "tourism", "globalization"], "peace", "to promote peace through respect"),
]
PATTERNS = [
 ("be known as", "被称为", "Traditions like these are known as intangible cultural heritage."),
 ("in contrast to", "与……形成对比", "In contrast to World Heritage sites, intangible heritage does not include buildings."),
 ("such as / including", "例如；包括", "performing arts including Spanish flamenco"),
 ("have in common", "有共同之处", "What do these have in common?"),
 ("pass from one generation to the next", "代代相传", "The tradition has passed from one generation to the next."),
 ("die out", "逐渐消失；消亡", "Some cultural items are dying out."),
 ("in need of", "需要", "They are in need of protection."),
 ("bring attention to", "让人们关注", "By bringing attention to cultural traditions, they will be more likely to survive."),
]
STAR_BREAKDOWN = {"main_idea": 7, "voc_meaning": 8, "voc_fill": 8, "voc_match": 6,
                  "chunks": 7, "read_q": 8, "numbers": 5, "number_rank": 1,
                  "skill_fact": 5, "skill_signal": 4, "listen_q": 5, "self_q": 6}

FULL = " ".join(s for p in PASSAGE.values() for s in p)

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_total"]
    assert len(MAIN_IDEAS) == 7 and len(VOC_MEANING) == 8 and len(VOC_FILL) == 8
    assert len(VOC_MATCH) == 6 and len(CHUNKS) == 7 and len(READ_Q) == 8
    assert len(NUMBERS) == 5 and len(SKILL_FACT) == 5 and len(SKILL_SIGNAL) == 4
    assert len(LISTEN_Q) == 5 and len(SELF_Q) == 6
    assert sum(1 for v in WORDS.values() if v[4] == 1) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 2) == 10
    assert sum(1 for v in WORDS.values() if v[4] == 3) == 34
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
    assert vals == [300, 2008, 2010, 2015, 2017], vals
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
 "cuisine": '<svg viewBox="0 0 100 100"><ellipse cx="50" cy="68" rx="38" ry="13" fill="#fff" stroke="#b3541e" stroke-width="4"/><path d="M24 64c4-17 14-26 26-26s22 9 26 26z" fill="#f2c14e" stroke="#b3541e" stroke-width="3"/><path d="M38 28c0-6 6-6 6-12M56 28c0-6 6-6 6-12" stroke="#999" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "coffee": '<svg viewBox="0 0 100 100"><path d="M22 38h48l-6 44H28z" fill="#fff" stroke="#6f4e37" stroke-width="4"/><path d="M70 46c12-2 16 6 12 14-3 7-10 9-16 7" fill="none" stroke="#6f4e37" stroke-width="4"/><ellipse cx="46" cy="38" rx="24" ry="5" fill="#6f4e37"/><path d="M38 26c0-6 6-6 6-12M54 26c0-6 6-6 6-12" stroke="#999" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "list": '<svg viewBox="0 0 100 100"><rect x="24" y="10" width="52" height="80" rx="6" fill="#fff" stroke="#b3541e" stroke-width="4"/><path d="M36 32h28M36 48h28M36 64h18" stroke="#e08a00" stroke-width="5" stroke-linecap="round"/><circle cx="30" cy="32" r="3" fill="#c0392b"/><circle cx="30" cy="48" r="3" fill="#c0392b"/><circle cx="30" cy="64" r="3" fill="#c0392b"/></svg>',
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
             '<li><b>UNESCO</b> = United Nations Educational, Scientific and Cultural Organization 联合国教科文组织</li>'
             '<li><b>henna</b> = a reddish-brown dye used for designs on the hands 指甲花染料</li>'
             '<li><b>veil</b> = a piece of thin cloth worn over the face 面纱</li></ul></div>')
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
let stars=JSON.parse(localStorage.getItem("re2u4a_stars")||"{}");
function star(id){ if(!stars[id]){stars[id]=1; localStorage.setItem("re2u4a_stars",JSON.stringify(stars)); updStars();} }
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
    if(pos===order.length){ document.getElementById("rankfb").textContent="✅ 排序全对！300 最小，2017 最大。"; if(!rtried)star("rank"); play("fb_done"); } }
   else{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); } };
  rc.appendChild(b); }); })();
// fact vs speculation skill (options shuffled; judged by text)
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
<title>Reading Explorer 2 · Unit 4A — Living Treasures</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
<h1>🏮 Living Treasures</h1><p>Reading Explorer 2 · Unit 4A · Traditions and Rituals</p>
<div class="hero-scene"><svg viewBox="0 0 360 170" role="img" aria-label="Dragon boat festival and wedding veil scene"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3d6"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient><linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fc4e0"/><stop offset="1" stop-color="#2e8fb8"/></linearGradient></defs><rect width="360" height="170" rx="18" fill="url(#sky)"/><circle cx="316" cy="32" r="17" fill="#ffb703"/><circle cx="316" cy="32" r="26" fill="none" stroke="#ffb703" stroke-opacity=".45" stroke-width="5"/><path d="M0 96 L52 58 L92 88 L140 44 L196 92 L244 60 L360 96 L360 170 L0 170Z" fill="#d98e4a" opacity=".55"/><path d="M0 122 Q60 110 120 120 T240 120 T360 118 L360 170 L0 170Z" fill="url(#water)"/><path d="M16 142 Q52 134 88 141 M150 150 Q196 142 242 149 M282 140 Q318 133 348 139" stroke="#dff2fa" stroke-width="3" fill="none" stroke-linecap="round"/><g><path d="M86 118 L250 118 L232 140 L108 140Z" fill="#c0392b"/><path d="M86 118 L64 100 L78 96 L96 112Z" fill="#e63946"/><circle cx="72" cy="98" r="7" fill="#ffd166"/><path d="M250 118 L274 102 L282 112 L262 124Z" fill="#e63946"/><rect x="140" y="96" width="52" height="22" rx="5" fill="#ffd166" stroke="#b3541e" stroke-width="3"/><circle cx="154" cy="107" r="7" fill="#fff" stroke="#b3541e" stroke-width="2"/><circle cx="178" cy="107" r="7" fill="#fff" stroke="#b3541e" stroke-width="2"/><g stroke="#8a5a2b" stroke-width="4" stroke-linecap="round"><path d="M116 112 L102 132M136 112 L124 134M206 112 L218 134M226 112 L240 130"/></g><g fill="#2e6f8e"><circle cx="116" cy="102" r="7"/><circle cx="136" cy="102" r="7"/><circle cx="206" cy="102" r="7"/><circle cx="226" cy="102" r="7"/></g></g><g><circle cx="52" cy="42" r="13" fill="#e63946"/><path d="M52 55v14M42 68h20" stroke="#b3541e" stroke-width="3" stroke-linecap="round"/><circle cx="292" cy="66" r="11" fill="#f2a65a"/><path d="M292 77v12M284 88h16" stroke="#b3541e" stroke-width="3" stroke-linecap="round"/></g></svg></div>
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
<button class="modecard" onclick="showMode('skill',this)"><b>🧭 技能攻略</b><span>用上下文猜生词</span></button>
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
<div class="card"><h2>技能攻略：用上下文猜生词（Using Context for Unfamiliar Vocabulary）</h2>
<p class="big">读到不认识的词，不要马上停下来查字典。先看它<b>周围的词</b>，上下文常常已经把意思告诉你了。</p>
<p class="big">例：<b>intangible heritage does not include buildings like palaces and temples</b>。既然它不包括宫殿、寺庙这些看得见的建筑，<b>intangible</b> 就应该是「非物质的、无形的」。</p>
<p class="big">找线索的方法：看<b>对比</b>（in contrast to）、看<b>例子</b>（such as / like 后面的词）、看<b>同类词</b>。猜完再读一遍整句，检查意思通不通。</p></div>
<div class="card"><h2>练习 1：读上下文，猜词义</h2><div id="skillfact"></div></div>
<div class="card"><h2>练习 2：找上下文线索</h2><div id="skillsignal"></div></div>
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
