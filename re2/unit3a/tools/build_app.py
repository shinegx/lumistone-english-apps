# -*- coding: utf-8 -*-
"""Build RE2 Unit 3A app index.html; verify answers programmatically.
Passage: Reading Explorer 2 (3rd ed) Unit 3A "Was King Tut Murdered?".
Text dual-verified by parent (Scribd SB pp.39-41 + handout v3); see source_notes.md.
Shuffle: Fisher-Yates at render time for EVERY choice item; answer judged by
option identity/text, never stored position. Stored order also varied."""
import json, os, re

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3a")

PASSAGE = {
 "A": [
  "King Tutankhamen was still a teenager when he died around 1322 b.c.",
  "He ruled Egypt for ten years, the last king of a powerful family that had ruled the country for centuries.",
  "After his death, the body of King Tut (as Tutankhamen is usually known today) was placed in a gold-filled tomb.",
  "There, he lay forgotten until the tomb's discovery in 1922.",
  "Although we know a lot about his life, the reason for King Tut's death at such a young age has remained a mystery, with murder the most extreme possibility.",
  "Now, improved X-ray technology and DNA testing are offering new clues into the life and death of the boy-king.",
 ],
 "B": [
  "When British archeologist Howard Carter opened King Tut's tomb, it was full of gold and other amazing items.",
  "Carter spent months carefully recording the treasures.",
  "When he and his team attempted to remove King Tut's mummy, they found that it had become attached to its solid gold coffin.",
  "Unfortunately, they caused a great deal of damage to the mummy while removing it.",
 ],
 "C": [
  "In 1968, archeologists conducted an examination of King Tut's mummy using simple X-ray technology.",
  "Three important discoveries led to various theories about his death.",
  "The X-rays showed that bones in Tut's chest were missing.",
  "Some guessed the damage was caused by a war injury or an accident.",
  "There was a small hole in the back of the skull, and pieces of bone inside it, causing many to believe that Tut was killed by a blow to the back of the head.",
  "Was he murdered by people wanting to take control of Egypt?",
  "A serious fracture was discovered on Tut's left leg.",
  "Tut had been hurt a few hours before his death.",
  "Could an infection from the injury have killed Tut?",
 ],
 "D": [
  "In 2005, scientists under the direction of Egyptian archeologist Zahi Hawass used new and more effective X-ray technology to study the mummy.",
  "They discovered that the damage to Tut's chest was caused by Howard Carter, and the hole in Tut's skull was made when embalmers were preparing the body for burial.",
  "While this ruled out one theory\u2014that of murder\u2014it still doesn't tell us exactly how he died.",
 ],
 "E": [
  "Then, in 2008, Hawass and his team analyzed Tut's DNA.",
  "They found that he suffered from flat feet as well as a bone disease.",
  "This would have made it difficult for him to walk.",
  "When they analyzed the DNA of the mummies in other tombs nearby, they made some shocking discoveries.",
  "They found Tut's father and mother, who had similar DNA, were actually brother and sister.",
  "The DNA they passed on to Tut may have left him highly vulnerable to disease, such as malaria.",
  "Did an infection that started in his fractured leg\u2014added to the bone disease\u2014cause his death?",
  "No one knows for sure.",
  "But Hawass and his team hope they will someday have an answer to this age-old mystery.",
 ],
 "F": [
  "The tomb of Tutankhamen was found hidden in the Valley of the Kings.",
  "Although some of its outer rooms were robbed in ancient times, the tomb itself was not opened.",
  "Inside were walls decorated with colorful paintings and nine layers of wood, stone, and gold, protecting the body of the king.",
  "To reach King Tut's mummy, Carter and his team had to remove four huge boxes, or shrines.",
  "Each shrine was made from heavy wood and covered with golden pictures of Egyptian gods.",
  "Carter's team discovered a beautifully painted box called a sarcophagus, carved from a single piece of stone.",
  "Inside it were three mummy-shaped coffins, one inside the other.",
  "In the last coffin, made of solid gold, lay the body of the boy-king, his head and shoulders covered in a stunning gold mask.",
 ],
}
HEADINGS = {"B": "Discovered and Damaged", "C": "Theories about Tut's Death",
            "D": "A Closer Look", "F": "Inside King Tut's Tomb"}
CAPTIONS = [
 "Tutankhamen's tomb was decorated with colorful paintings of gods and goddesses.",
 "Through CT scans of King Tut's mummy, scientists are learning more and more about how the boy-king lived, and how he might have died.",
 "More than 130 canes and walking sticks were found inside King Tut's tomb. Many showed signs of use. This suggests that Tut was unable to walk properly.",
 "The golden mask of Tutankhamen",
]
FULL = " ".join(s for p in PASSAGE.values() for s in p) + " " + " ".join(CAPTIONS)

# key: (word, pos, gloss, family, tier)  tier1=target 10, tier2=10, tier3=30
WORDS = {
 "murder": ("murder", "n./v.", "谋杀（案）", "with murder the most extreme possibility 谋杀是最极端的可能；murdered 被谋杀", 1),
 "offering": ("offering", "v.", "提供；给出", "are offering new clues 正在提供新线索；offer v. 提供", 1),
 "attached": ("attached", "adj.", "附着的；粘连的", "become attached to its coffin 与棺材粘连在一起", 1),
 "caused": ("caused", "v.", "造成；引起", "caused a great deal of damage 造成了很大的损坏；cause v. 造成", 1),
 "conducted": ("conducted", "v.", "进行；实施", "conducted an examination 进行了一次检查；conduct v. 进行", 1),
 "injury": ("injury", "n.", "伤；伤害", "a war injury 战伤；an infection from the injury 伤口引起的感染", 1),
 "take_control": ("take control of", "phr.", "控制；掌管", "wanting to take control of Egypt 想控制埃及", 1),
 "infection": ("infection", "n.", "感染", "Could an infection have killed Tut? 感染会不会害死了图坦卡蒙？", 1),
 "effective": ("effective", "adj.", "有效的", "more effective X-ray technology 更有效的X光技术", 1),
 "analyzed": ("analyzed", "v.", "分析了", "analyzed Tut's DNA 分析了图坦卡蒙的DNA；analyze v. 分析", 1),
 "tomb": ("tomb", "n.", "坟墓；墓穴", "a gold-filled tomb 装满黄金的墓穴", 2),
 "archeologist": ("archeologist", "n.", "考古学家", "British archeologist Howard Carter 英国考古学家霍华德·卡特", 2),
 "coffin": ("coffin", "n.", "棺材", "its solid gold coffin 它的纯金棺材", 2),
 "mummy": ("mummy", "n.", "木乃伊", "remove King Tut's mummy 移出图坦卡蒙的木乃伊", 2),
 "theory": ("theory", "n.", "理论；说法", "theories about his death 关于他死因的各种说法", 2),
 "fracture": ("fracture", "n.", "骨折；裂缝", "a serious fracture on his left leg 左腿严重骨折；fractured adj. 骨折的", 2),
 "skull": ("skull", "n.", "头骨", "a small hole in the back of the skull 头骨后部的小洞", 2),
 "vulnerable": ("vulnerable", "adj.", "脆弱的；易受伤害的", "highly vulnerable to disease 极易患病", 2),
 "clue": ("clue", "n.", "线索", "offering new clues 提供新线索", 2),
 "mystery": ("mystery", "n.", "谜；神秘的事", "has remained a mystery 一直是个谜；age-old mystery 千古之谜", 2),
 "teenager": ("teenager", "n.", "青少年（13–19岁）", "still a teenager 还是个青少年", 3),
 "rule": ("rule", "v.", "统治", "ruled Egypt for ten years 统治埃及十年", 3),
 "powerful": ("powerful", "adj.", "强大的；有权势的", "a powerful family 一个强大的家族", 3),
 "century": ("century", "n.", "世纪；一百年", "for centuries 数百年；centuries 复数", 3),
 "forgotten": ("forgotten", "adj.", "被遗忘的", "lay forgotten 被遗忘地躺着；forget v. 忘记", 3),
 "discovery": ("discovery", "n.", "发现", "the tomb's discovery in 1922 1922年墓穴被发现", 3),
 "extreme": ("extreme", "adj.", "极端的", "the most extreme possibility 最极端的可能", 3),
 "possibility": ("possibility", "n.", "可能性", "the most extreme possibility 最极端的可能；possible adj. 可能的", 3),
 "treasure": ("treasure", "n.", "宝藏；珍宝", "recording the treasures 记录这些珍宝", 3),
 "attempt": ("attempt", "v.", "试图；尝试", "attempted to remove 试图移出；attempt to do sth.", 3),
 "remove": ("remove", "v.", "移开；取出", "remove the mummy 移出木乃伊；removing it", 3),
 "damage": ("damage", "n.", "损坏；破坏", "a great deal of damage 很大的损坏", 3),
 "examination": ("examination", "n.", "检查；检验", "conducted an examination 进行检查；examine v. 检查", 3),
 "chest": ("chest", "n.", "胸部（课文小注：身体正面靠上的部分）", "bones in Tut's chest 图坦卡蒙胸部的骨头", 3),
 "blow": ("blow", "n.", "重击；一击", "a blow to the back of the head 头部后方的一击", 3),
 "embalmer": ("embalmer", "n.", "防腐处理师（课文小注：为下葬准备遗体的人）", "embalmers were preparing the body 防腐师在准备遗体", 3),
 "burial": ("burial", "n.", "下葬；埋葬", "preparing the body for burial 为下葬准备遗体", 3),
 "disease": ("disease", "n.", "疾病", "a bone disease 骨病；vulnerable to disease 易患病", 3),
 "similar": ("similar", "adj.", "相似的", "had similar DNA 有相似的DNA", 3),
 "malaria": ("malaria", "n.", "疟疾（课文小注：由蚊子传播的严重疾病）", "disease, such as malaria 疾病，例如疟疾", 3),
 "hidden": ("hidden", "adj.", "隐藏的", "found hidden in the Valley of the Kings 被发现在帝王谷中隐藏着", 3),
 "rob": ("rob", "v.", "抢劫；盗取", "rooms were robbed 房间被盗；robbed 过去分词", 3),
 "decorate": ("decorate", "v.", "装饰", "decorated with colorful paintings 用彩色绘画装饰", 3),
 "layer": ("layer", "n.", "层", "nine layers of wood, stone, and gold 木、石、金九层", 3),
 "shrine": ("shrine", "n.", "神龛；圣匣（这里指巨大的箱形龛）", "four huge boxes, or shrines 四个巨大的箱子，即神龛", 3),
 "sarcophagus": ("sarcophagus", "n.", "石棺（外棺）", "a box called a sarcophagus 一个叫石棺的箱子", 3),
 "mask": ("mask", "n.", "面具", "a stunning gold mask 一副惊艳的黄金面具", 3),
 "stunning": ("stunning", "adj.", "极美的；令人惊叹的", "a stunning gold mask 惊艳的黄金面具", 3),
 "cane": ("cane", "n.", "手杖；拐杖", "more than 130 canes 130多根手杖", 3),
 "dna": ("DNA", "n.", "脱氧核糖核酸（课文小注：携带生物外貌与功能信息的物质）", "analyzed Tut's DNA 分析图坦卡蒙的DNA", 3),
}
SURFACE = {
 "teenager": "teenager", "ruled": "rule", "powerful": "powerful",
 "centuries": "century", "forgotten": "forgotten", "tomb": "tomb",
 "discovery": "discovery", "mystery": "mystery", "murder": "murder",
 "extreme": "extreme", "possibility": "possibility", "offering": "offering",
 "clues": "clue", "archeologist": "archeologist", "treasures": "treasure",
 "attempted": "attempt", "remove": "remove", "mummy": "mummy",
 "attached": "attached", "coffin": "coffin", "caused": "caused",
 "damage": "damage", "archeologists": "archeologist", "conducted": "conducted",
 "examination": "examination", "theories": "theory", "chest": "chest",
 "injury": "injury", "skull": "skull", "blow": "blow",
 "murdered": "murder", "control": "take_control", "fracture": "fracture",
 "infection": "infection", "effective": "effective", "embalmers": "embalmer",
 "burial": "burial", "analyzed": "analyzed", "dna": "dna",
 "disease": "disease", "mummies": "mummy", "tombs": "tomb",
 "similar": "similar", "vulnerable": "vulnerable", "malaria": "malaria",
 "fractured": "fracture", "hidden": "hidden", "robbed": "rob",
 "decorated": "decorate", "layers": "layer", "shrines": "shrine",
 "shrine": "shrine", "sarcophagus": "sarcophagus", "coffins": "coffin",
 "mask": "mask", "stunning": "stunning", "canes": "cane",
}
CORE = ["murder", "offering", "attached", "caused", "conducted", "injury",
        "take_control", "infection", "effective", "analyzed",
        "tomb", "archeologist", "coffin", "mummy", "theory",
        "fracture", "skull", "vulnerable", "clue", "mystery"]
EXAMPLES = {
 "murder": "The police are looking for clues about the murder.",
 "offering": "She is offering me a cup of tea.",
 "attached": "The sticker was attached to the box.",
 "caused": "The storm caused a lot of damage.",
 "conducted": "Scientists conducted an experiment in the lab.",
 "injury": "He hurt his leg, but the injury was not serious.",
 "take_control": "The new leader wanted to take control of the city.",
 "infection": "Wash the cut well so you do not get an infection.",
 "effective": "This medicine is very effective.",
 "analyzed": "The doctor analyzed the test results carefully.",
 "tomb": "The king was buried in a stone tomb.",
 "archeologist": "The archeologist found an old coin in the ground.",
 "coffin": "The coffin was made of wood and gold.",
 "mummy": "The museum has an Egyptian mummy.",
 "theory": "There are many theories about the mystery.",
 "fracture": "The X-ray showed a fracture in his arm.",
 "skull": "The skull protects the brain.",
 "vulnerable": "Young birds are vulnerable to cold weather.",
 "clue": "The detective found an important clue.",
 "mystery": "No one knows the answer. It is a mystery.",
}

# Stored answer positions are deliberately varied; render-time shuffle decides display order.
MAIN_IDEAS = {
 "A": (["Scientists already know exactly how King Tut died.", "King Tut died young, and new technology is offering clues about his mysterious death.", "King Tut ruled Egypt for centuries."], "King Tut died young, and new technology is offering clues about his mysterious death."),
 "B": (["Howard Carter opened the tomb and damaged the mummy while removing it.", "Carter found the tomb empty.", "Carter repaired the mummy carefully."], "Howard Carter opened the tomb and damaged the mummy while removing it."),
 "C": (["DNA testing proved Tut was murdered.", "Carter discovered a fracture in 1922.", "X-rays in 1968 found missing chest bones, a hole in the skull, and a leg fracture, leading to theories about his death."], "X-rays in 1968 found missing chest bones, a hole in the skull, and a leg fracture, leading to theories about his death."),
 "D": (["New X-rays in 2005 showed the chest and skull damage was not from murder.", "Scientists in 2005 proved Tut died of malaria.", "Hawass opened the tomb in 2005."], "New X-rays in 2005 showed the chest and skull damage was not from murder."),
 "E": (["Tut's parents were brother and sister, and his DNA may have made him vulnerable to disease.", "DNA showed Tut was murdered by his father.", "Tut had no health problems at all."], "Tut's parents were brother and sister, and his DNA may have made him vulnerable to disease."),
 "F": (["The tomb was empty because robbers took everything.", "Layers of shrines and coffins protected Tut's body, which wore a stunning gold mask.", "Carter built nine layers to protect the tomb."], "Layers of shrines and coffins protected Tut's body, which wore a stunning gold mask."),
}

VOC_MEANING = [
 ("Some people believed King Tut's death was a ___, not an accident.", ["disease", "murder", "celebration"], "murder", "with murder the most extreme possibility"),
 ("New technology is ___ scientists new clues.", ["offering", "hiding", "asking"], "offering", "are offering new clues"),
 ("The mummy had become ___ to its gold coffin.", ["separated", "painted", "attached"], "attached", "it had become attached to its solid gold coffin"),
 ("In 1968, archeologists ___ an examination of the mummy.", ["forgot", "conducted", "watched"], "conducted", "archeologists conducted an examination"),
 ("Tut had been hurt; the ___ happened a few hours before his death.", ["injury", "infection", "discovery"], "injury", "an infection from the injury"),
 ("Could an ___ from the leg injury have killed Tut?", ["theory", "accident", "infection"], "infection", "Could an infection from the injury have killed Tut"),
 ("In 2005, scientists used new and more ___ X-ray technology.", ["effective", "simple", "ancient"], "effective", "new and more effective X-ray technology"),
 ("In 2008, the team ___ Tut's DNA.", ["buried", "analyzed", "damaged"], "analyzed", "Hawass and his team analyzed Tut's DNA"),
]
VOC_BANK = ["caused", "take control of", "tomb", "coffin", "theory", "fracture", "vulnerable", "clue"]
VOC_FILL = [
 ("Carter's team ___ a great deal of damage while removing the mummy.", "caused"),
 ("Were the killers people wanting to ___ Egypt?", "take control of"),
 ("King Tut's body was placed in a gold-filled ___.", "tomb"),
 ("The mummy was attached to its solid gold ___.", "coffin"),
 ("The hole in the skull led to a ___ about murder.", "theory"),
 ("A serious ___ was discovered on Tut's left leg.", "fracture"),
 ("His DNA may have left him highly ___ to disease.", "vulnerable"),
 ("DNA testing is offering scientists a new ___.", "clue"),
]
VOC_MATCH = [
 ("archeologist", "a scientist who studies very old things and places"),
 ("mummy", "a dead body that has been preserved for burial"),
 ("skull", "the bones of the head"),
 ("mystery", "something that is not known or understood"),
 ("murder", "the crime of killing a person on purpose"),
 ("infection", "an illness caused by bacteria or a virus entering the body"),
]
CHUNKS = [
 ("a2", ["He ruled Egypt for ten years,", "the last king of a powerful family", "that had ruled the country for centuries."],
  "the last king of… 是同位语，补充说明「他」是谁；that had ruled… 修饰 family，had ruled 表示在那之前已经统治了数百年。"),
 ("a5", ["Although we know a lot about his life,", "the reason for King Tut's death at such a young age", "has remained a mystery,", "with murder the most extreme possibility."],
  "Although = 虽然；the reason for… = ……的原因；with murder the most extreme possibility = 其中谋杀是最极端的可能。"),
 ("b3", ["When he and his team attempted to remove King Tut's mummy,", "they found that it had become attached", "to its solid gold coffin."],
  "attempt to do sth. = 试图做某事；find that… = 发现……；be attached to = 附着在……上。"),
 ("c5", ["There was a small hole in the back of the skull,", "and pieces of bone inside it,", "causing many to believe", "that Tut was killed by a blow to the back of the head."],
  "causing many to believe = 这使许多人相信；believe that… = 相信……；be killed by = 被……杀死。"),
 ("d2", ["They discovered that the damage to Tut's chest was caused by Howard Carter,", "and the hole in Tut's skull was made", "when embalmers were preparing the body for burial."],
  "was caused by = 是由……造成的（被动）；was made when… = 是在……的时候弄出来的。"),
 ("e5", ["They found Tut's father and mother,", "who had similar DNA,", "were actually brother and sister."],
  "who had similar DNA 修饰 father and mother；actually = 实际上。"),
 ("f3", ["Inside were walls decorated with colorful paintings", "and nine layers of wood, stone, and gold,", "protecting the body of the king."],
  "Inside were… = 里面是……（倒装，先说地点）；decorated with = 用……装饰；protecting… = 保护着……。"),
]
READ_Q = [
 ("GIST 主旨", "What is the passage mainly about?",
  ["How Howard Carter built King Tut's tomb.", "Why King Tut's death is still a mystery and how scientists study it.", "How to make a gold mask."],
  "Why King Tut's death is still a mystery and how scientists study it.", None),
 ("DETAIL 细节", "Why was the mummy damaged when Carter's team removed it?",
  ["It had become attached to its solid gold coffin.", "Robbers had broken it in ancient times.", "The coffin fell on it."],
  "It had become attached to its solid gold coffin.", "it had become attached to its solid gold coffin"),
 ("SCANNING 扫描", "What did the 1968 X-rays show in Tut's skull?",
  ["A gold mask.", "Pieces of bone inside a small hole.", "Missing teeth."],
  "Pieces of bone inside a small hole.", "There was a small hole in the back of the skull, and pieces of bone inside it"),
 ("DETAIL 细节", "What did the 2005 study rule out?",
  ["The theory that Tut was murdered.", "The idea that Tut had flat feet.", "The discovery of the tomb."],
  "The theory that Tut was murdered.", "this ruled out one theory\u2014that of murder"),
 ("DETAIL 细节", "What shocking discovery did DNA analysis make about Tut's parents?",
  ["They were archeologists.", "They lived in another country.", "They were brother and sister."],
  "They were brother and sister.", "were actually brother and sister"),
 ("VOCAB 词义", 'In paragraph E, "highly vulnerable to disease" is closest in meaning to ___.',
  ["easily harmed by disease", "protected from disease", "able to cure disease"], "easily harmed by disease", "left him highly vulnerable to disease"),
 ("INFERENCE 推理", "Why do the canes found in the tomb matter?",
  ["They show Tut probably could not walk properly.", "They were made of solid gold.", "Carter used them to open the tomb."],
  "They show Tut probably could not walk properly.", "This suggests that Tut was unable to walk properly"),
 ("DETAIL 细节", "How many mummy-shaped coffins were inside the sarcophagus?",
  ["Four.", "Nine.", "Three."],
  "Three.", "Inside it were three mummy-shaped coffins"),
]
NUMBERS = [  # (label, value, icon)
 ("Mummy-shaped coffins inside the sarcophagus", 3, "coffin"),
 ("Huge shrines Carter's team had to remove", 4, "shrine"),
 ("Layers of wood, stone, and gold protecting the king", 9, "layers"),
 ("Years King Tut ruled Egypt", 10, "crown"),
 ("Canes and walking sticks found in the tomb (more than ___)", 130, "cane"),
]
# Timeline skill: newly written items (not textbook timeline list).
# Order task: chips carry no years; the year is revealed after each correct placement.
SKILL_ORDER = [
 ("King Tut dies while he is still a teenager.", "c. 1322 b.c."),
 ("Howard Carter opens the tomb full of gold.", "1922"),
 ("Archeologists examine the mummy with simple X-rays.", "1968"),
 ("Hawass's team uses new, more effective X-rays.", "2005"),
 ("Hawass's team analyzes Tut's DNA.", "2008"),
]
SKILL_YEAR = [
 ("In which year did Howard Carter open King Tut's tomb?", ["1968", "1922", "2005"], "1922", "the tomb's discovery in 1922"),
 ("In which year did archeologists examine the mummy with simple X-rays?", ["1968", "1922", "2008"], "1968", "In 1968, archeologists conducted an examination"),
 ("In which year did new X-rays rule out the murder theory?", ["2008", "1968", "2005"], "2005", "In 2005, scientists under the direction of Egyptian archeologist Zahi Hawass"),
 ("In which year did Hawass and his team analyze Tut's DNA?", ["2005", "2008", "1922"], "2008", "in 2008, Hawass and his team analyzed Tut's DNA"),
]
SELF_Q = [
 ("King Tut died around ___.", ["1922", "1322 b.c.", "1968"], "1322 b.c.", "died around 1322 b.c."),
 ("He ruled Egypt for ___ years.", ["ten", "twenty", "two"], "ten", "He ruled Egypt for ten years"),
 ("The tomb was discovered in ___.", ["1968", "2005", "1922"], "1922", "the tomb's discovery in 1922"),
 ("Carter's team damaged the mummy while ___ it.", ["painting", "removing", "burying"], "removing", "damage to the mummy while removing it"),
 ("The 1968 X-rays showed that bones in Tut's ___ were missing.", ["chest", "leg", "skull"], "chest", "bones in Tut's chest were missing"),
 ("A serious fracture was discovered on Tut's left ___.", ["arm", "hand", "leg"], "leg", "fracture was discovered on Tut's left leg"),
 ("The hole in the skull was made by ___ preparing the body for burial.", ["robbers", "embalmers", "archeologists"], "embalmers", "the hole in Tut's skull was made when embalmers were preparing the body for burial"),
 ("Tut suffered from flat feet as well as a ___ disease.", ["bone", "heart", "eye"], "bone", "flat feet as well as a bone disease"),
 ("Tut's father and mother were actually ___.", ["cousins", "archeologists", "brother and sister"], "brother and sister", "were actually brother and sister"),
 ("His DNA may have left him vulnerable to disease, such as ___.", ["a cold", "malaria", "flat feet"], "malaria", "vulnerable to disease, such as malaria"),
 ("Inside the sarcophagus were ___ mummy-shaped coffins.", ["three", "four", "nine"], "three", "Inside it were three mummy-shaped coffins"),
 ("More than ___ canes and walking sticks were found in the tomb.", ["30", "13", "130"], "130", "More than 130 canes and walking sticks"),
]
PATTERNS = [
 ("be known as", "被称为；以……闻名", "Tutankhamen is usually known as King Tut today."),
 ("be placed in", "被安放在……里", "The body was placed in a gold-filled tomb."),
 ("attempt to do sth.", "试图做某事", "They attempted to remove King Tut's mummy."),
 ("cause damage to", "对……造成损坏", "They caused a great deal of damage to the mummy."),
 ("lead to", "导致；引向", "Three discoveries led to various theories about his death."),
 ("take control of", "控制；掌管", "Was he murdered by people wanting to take control of Egypt?"),
 ("rule out", "排除（某种可能）", "This ruled out one theory\u2014that of murder."),
 ("suffer from", "患有；受……之苦", "He suffered from flat feet as well as a bone disease."),
]
STAR_BREAKDOWN = {"main_idea": 6, "voc_meaning": 8, "voc_fill": 8, "voc_match": 6,
                  "chunks": 7, "read_q": 8, "numbers": 5, "number_rank": 1,
                  "skill_order": 5, "skill_year": 4, "self_q": 12}

def verify():
    rep = {"scanning_evidence": [], "answer_words": [], "numbers": [],
           "star_breakdown": STAR_BREAKDOWN, "star_total": sum(STAR_BREAKDOWN.values())}
    assert rep["star_total"] == 70, rep["star_total"]
    assert len(MAIN_IDEAS) == 6 and len(VOC_MEANING) == 8 and len(VOC_FILL) == 8
    assert len(VOC_MATCH) == 6 and len(CHUNKS) == 7 and len(READ_Q) == 8
    assert len(NUMBERS) == 5 and len(SKILL_ORDER) == 5 and len(SKILL_YEAR) == 4 and len(SELF_Q) == 12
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
    for i, (q, opts, ans, ev) in enumerate(SKILL_YEAR):
        ans_check(opts, ans, f"skillyear-{i}"); ev_check(ev, f"skillyear-{i}")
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
    assert vals == [3, 4, 9, 10, 130], vals
    rep["numbers"] = [{"label": f, "value": v} for f, v, _ in NUMBERS]
    for surf, key in SURFACE.items():
        assert key in WORDS, (surf, key)
    FP = {"a1":(12,"King","b.c"),"a2":(20,"He","centuries"),"a3":(20,"After","tomb"),"a4":(10,"There","1922"),"a5":(29,"Although","possibility"),"a6":(19,"Now","boy-king"),
          "b1":(18,"When","items"),"b2":(7,"Carter","treasures"),"b3":(23,"When","coffin"),"b4":(14,"Unfortunately","it"),
          "c1":(14,"In","technology"),"c2":(10,"Three","death"),"c3":(10,"The","missing"),"c4":(13,"Some","accident"),"c5":(34,"There","head"),"c6":(11,"Was","Egypt?"),"c7":(9,"A","leg"),"c8":(10,"Tut","death"),"c9":(9,"Could","Tut?"),
          "d1":(22,"In","mummy"),"d2":(29,"They","burial"),"d3":(16,"While","died"),
          "e1":(10,"Then","DNA"),"e2":(14,"They","disease"),"e3":(10,"This","walk"),"e4":(17,"When","discoveries"),"e5":(15,"They","sister"),"e6":(18,"The","malaria"),"e7":(15,"Did","death?"),"e8":(5,"No","sure"),"e9":(16,"But","mystery"),
          "f1":(13,"The","Kings"),"f2":(17,"Although","opened"),"f3":(21,"Inside","king"),"f4":(17,"To","shrines"),"f5":(15,"Each","gods"),"f6":(17,"Carter's","stone"),"f7":(10,"Inside","other"),"f8":(24,"In","mask")}
    assert len(FP) == 39
    for sid, (n, f, l) in FP.items():
        toks = sent_by_id[sid].split()
        assert len(toks) == n, (sid, len(toks), n)
        assert toks[0].strip('",') == f, (sid, toks[0], f)
        assert toks[-1].strip('."') == l, (sid, toks[-1], l)
    rep["fingerprint"] = "39/39 sentences match fingerprint (word count + first/last word)"
    json.dump(rep, open(os.path.join(APP, "tools/answer_verification.json"), "w"), indent=1, ensure_ascii=False)
    print("ANSWER VERIFICATION PASS:", len(rep["scanning_evidence"]), "evidence,",
          len(rep["answer_words"]), "answer words, fingerprint 39/39, stars", rep["star_total"],
          "stored-pos", rep["stored_answer_position_counts_mod3"])
    return rep

ICONS = {
 "pyramid": '<svg viewBox="0 0 100 100"><path d="M50 12 L92 84 H8 Z" fill="#f2c14e" stroke="#b7791f" stroke-width="4"/><path d="M50 12 L92 84 H50 Z" fill="#e0a32e"/><path d="M35 56h30M26 70h48" stroke="#b7791f" stroke-width="3"/><circle cx="80" cy="20" r="9" fill="#ffd166" stroke="#e08a00" stroke-width="3"/></svg>',
 "mask": '<svg viewBox="0 0 100 100"><path d="M50 8c16 0 24 12 24 30 0 24-10 44-24 54C36 82 26 62 26 38 26 20 34 8 50 8z" fill="#ffd166" stroke="#b7791f" stroke-width="4"/><path d="M26 30c8-6 16-9 24-9s16 3 24 9M28 44c7-5 14-7 22-7s15 2 22 7" stroke="#1b4f72" stroke-width="5" fill="none"/><ellipse cx="40" cy="52" rx="5" ry="3" fill="#123"/><ellipse cx="60" cy="52" rx="5" ry="3" fill="#123"/><path d="M44 72c4 3 8 3 12 0" stroke="#8a5a00" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
 "coffin": '<svg viewBox="0 0 100 100"><path d="M50 6c12 0 20 9 20 22l4 60H26l4-60c0-13 8-22 20-22z" fill="#ffd166" stroke="#b7791f" stroke-width="4"/><circle cx="50" cy="28" r="11" fill="#ffe9a8" stroke="#b7791f" stroke-width="3"/><ellipse cx="45" cy="27" rx="3" ry="2" fill="#123"/><ellipse cx="55" cy="27" rx="3" ry="2" fill="#123"/><path d="M34 52h32M36 66h28M38 80h24" stroke="#1b4f72" stroke-width="4" stroke-linecap="round"/></svg>',
 "shrine": '<svg viewBox="0 0 100 100"><rect x="10" y="18" width="80" height="66" rx="4" fill="#c98a2d" stroke="#8a5a00" stroke-width="4"/><rect x="24" y="30" width="52" height="42" rx="3" fill="#f2c14e" stroke="#8a5a00" stroke-width="3"/><rect x="38" y="42" width="24" height="20" fill="#ffe9a8" stroke="#8a5a00" stroke-width="3"/><path d="M10 18l40-10 40 10" fill="none" stroke="#8a5a00" stroke-width="4"/></svg>',
 "layers": '<svg viewBox="0 0 100 100"><path d="M50 12 L90 32 L50 52 L10 32 Z" fill="#a9742c" stroke="#7a4a00" stroke-width="3"/><path d="M14 48 L50 66 L86 48 L86 62 L50 80 L14 62 Z" fill="#c9ccd1" stroke="#666" stroke-width="3"/><path d="M14 72 L50 90 L86 72 L86 84 L50 98 L14 84 Z" fill="#ffd166" stroke="#b7791f" stroke-width="3" transform="translate(0,-6)"/></svg>',
 "crown": '<svg viewBox="0 0 100 100"><path d="M14 74 L10 30 L34 50 L50 18 L66 50 L90 30 L86 74 Z" fill="#ffd166" stroke="#b7791f" stroke-width="4"/><rect x="14" y="74" width="72" height="12" rx="3" fill="#f2c14e" stroke="#b7791f" stroke-width="3"/><circle cx="50" cy="58" r="6" fill="#c0392b"/><circle cx="28" cy="62" r="4" fill="#1b4f72"/><circle cx="72" cy="62" r="4" fill="#1b4f72"/></svg>',
 "cane": '<svg viewBox="0 0 100 100"><path d="M62 10a14 14 0 1 1-14 14" fill="none" stroke="#8a5a00" stroke-width="7" stroke-linecap="round"/><path d="M62 24 L44 92" stroke="#b7791f" stroke-width="7" stroke-linecap="round"/><path d="M56 44l-4 2M52 62l-4 2M48 80l-4 2" stroke="#7a4a00" stroke-width="3"/></svg>',
 "dna": '<svg viewBox="0 0 100 100"><path d="M34 8c32 14 32 28 0 42s-32 28 0 42" fill="none" stroke="#1b4f72" stroke-width="5"/><path d="M66 8c-32 14-32 28 0 42s32 28 0 42" fill="none" stroke="#c0392b" stroke-width="5"/><path d="M38 20h24M34 36h32M38 52h24M34 68h32M38 84h24" stroke="#888" stroke-width="3"/></svg>',
 "bone": '<svg viewBox="0 0 100 100"><rect x="14" y="10" width="72" height="80" rx="8" fill="#22303c"/><path d="M38 26c-8-6-18 2-14 10 3 6 10 6 14 2l24 24c-4 4-4 11 2 14 8 4 16-6 10-14l-24-24c4-4 4-11-2-14-4-2-8-1-10 2z" fill="#e8f0f2" transform="rotate(8 50 50)"/></svg>',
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
        tag = "Feature · Inside the Tomb" if p == "F" else f"Paragraph {p}"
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
    caps = "".join(f'<li>{wrap_sentence(c)}</li>' for c in CAPTIONS)
    h.append('<div class="card"><h3>课文小注（Footnotes）</h3><ul class="big">'
             '<li><b>X-ray technology</b> = a special way of taking pictures of the inside of something</li>'
             '<li><b>DNA</b> = the material that carries information on how a living thing will look or function</li>'
             '<li><b>chest</b> = the top part of the front of your body</li>'
             '<li><b>embalmers</b> = people who prepare a body for burial</li>'
             '<li><b>malaria</b> = a serious disease that is carried by mosquitoes</li></ul>'
             f'<h3>图片说明（Captions）</h3><ul class="big">{caps}</ul></div>')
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
        "skillOrder": SKILL_ORDER, "skillYear": SKILL_YEAR, "core": CORE,
        "passage": PASSAGE,
    }, ensure_ascii=False)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fdf6e3;color:#33302a}
header{background:linear-gradient(135deg,#f7d774,#f2c14e 55%,#ffe9c9);color:#5c3d00;padding:16px 16px 12px;text-align:center}
.brand{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:17px}
.brand img{width:72px;height:72px;object-fit:contain}
header h1{margin:4px 0 0;font-size:25px}header p{margin:4px 0 0;font-size:14px}
.stars{font-size:15px;font-weight:700;margin-top:6px}
nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}
nav button{border:2px solid #b7791f;background:#fff8e7;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}
nav button.on{background:#b7791f;color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px}
section.mode{display:none}section.mode.on{display:block}
.card{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.para{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.subhead{color:#1b4f72;margin:20px 4px 4px;font-size:20px}
.para-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.para-tag{background:#1b4f72;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}
.play-para{background:#b7791f;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}
.ptext{font-size:18px;line-height:1.75}
.sent{cursor:pointer;border-radius:6px;padding:1px 2px}.sent:hover{background:#fff3cd}.sent.playing{background:#fdeec9}
button.w{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}
.check{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}
.check-q{font-weight:700;margin-bottom:8px;font-size:16px;line-height:1.6}
.opt{display:block;width:100%;text-align:left;background:#fffaf0;border:2px solid #f0d48a;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}
.opt.right{background:#d3f9d8;border-color:#2b8a3e}.opt.wrong{background:#ffe3e3;border-color:#e63946}
.fb{font-weight:700;margin-top:6px;min-height:20px}
.wordgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:480px){.wordgrid{grid-template-columns:1fr}}
.wcard{background:#fff;border:2px solid #f0d48a;border-radius:14px;padding:12px}
.wcard b{font-size:18px}.wcard .pos{color:#888;font-size:12px}.wcard .gloss{font-size:14px;margin:4px 0}
.wcard .fam{font-size:12px;color:#666}.wcard .ex{font-size:13px;color:#555;margin-top:4px}
.speak{background:#b7791f;color:#fff;border:0;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:13px;margin-top:6px}
.speak:disabled{opacity:.5}
.chip{display:inline-block;background:#fff8e7;border:2px solid #e0a32e;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer;text-align:left}
.chip.used{opacity:.35}.chip.sel{background:#e0a32e;color:#fff}
.built{min-height:44px;background:#fffaf0;border:2px dashed #f0d48a;border-radius:12px;padding:10px;font-size:16px;margin:8px 0}
.tl-item{padding:6px 0;border-bottom:1px dashed #eee;font-size:16px}
.tl-year{display:inline-block;background:#1b4f72;color:#fff;border-radius:8px;padding:2px 9px;font-weight:700;margin-right:8px;font-size:14px}
.numrow{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin:10px 0;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.numrow svg{width:64px;height:64px;flex:0 0 64px}
.grams button{background:#fffaf0;border:2px solid #f0d48a;border-radius:999px;padding:7px 12px;margin:3px;cursor:pointer;font-size:15px}
.grams button.right{background:#d3f9d8;border-color:#2b8a3e}.grams button.wrong{background:#ffe3e3;border-color:#e63946}
.tier h3{margin:8px 0}.tier li{margin:3px 0;font-size:15px}
#popup{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#33302a;color:#fff;border-radius:16px;padding:14px 16px;max-width:92vw;width:420px;display:none;z-index:50;box-shadow:0 8px 30px rgba(0,0,0,.3)}
#popup b{font-size:20px}#popup .x{float:right;background:none;border:0;color:#fff;font-size:18px;cursor:pointer}
.big{font-size:17px;line-height:1.7}.hint{color:#666;font-size:13px}
.matchrow{display:flex;gap:8px;margin:6px 0}.matchrow button{flex:1}
.scorebox{text-align:center;font-size:20px;font-weight:700;padding:14px}
.finish{text-align:center}.finish img{width:80px;height:80px;object-fit:contain}
footer{text-align:center;padding:22px 16px 30px;color:#5c3d00}
footer img{width:72px;height:72px;object-fit:contain}
.hero-icons{display:flex;justify-content:center;gap:14px;margin-top:8px}
.hero-icons svg{width:56px;height:56px}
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
let stars=JSON.parse(localStorage.getItem("re2u3a_stars")||"{}");
function star(id){ if(!stars[id]){stars[id]=1; localStorage.setItem("re2u3a_stars",JSON.stringify(stars)); updStars();} }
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
  bw.onclick=()=>{ sel=wd; wwrap.querySelectorAll(".opt").forEach(x=>x.style.outline=""); bw.style.outline="3px solid #e0a32e"; };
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
    if(pos===order.length){ document.getElementById("rankfb").textContent="✅ 排序全对！3 最小，130 最大。"; if(!rtried)star("rank"); play("fb_done"); } }
   else{ rtried=true; document.getElementById("rankfb").textContent="❌ 顺序不对，从最小的数字开始。"; play("fb_try"); } };
  rc.appendChild(b); }); })();
// timeline skill: order events (chips shuffled, no years shown; year revealed on correct placement)
(function(){ const c=document.getElementById("skillorder");
 const built=document.createElement("div"); built.className="built"; built.id="tl-built";
 built.innerHTML="<div class='hint'>你的时间线会出现在这里（从最早到最晚）：</div>"; c.appendChild(built);
 const pool=document.createElement("div"); pool.id="tl-pool"; c.appendChild(pool);
 const fb=document.createElement("div"); fb.className="fb"; fb.id="tl-fb"; c.appendChild(fb);
 let pos=0, wrongHere=false;
 shuffle(DATA.skillOrder).forEach(ev=>{ const b=document.createElement("button"); b.className="chip"; b.textContent=ev[0];
  b.onclick=()=>{ if(ev[0]===DATA.skillOrder[pos][0]){ b.classList.add("used"); b.disabled=true;
     const row=document.createElement("div"); row.className="tl-item";
     row.innerHTML="<span class='tl-year'>"+ev[1]+"</span>"+ev[0]; built.appendChild(row);
     if(!wrongHere)star("tl"+pos); pos++; wrongHere=false; play("fb_yes");
     if(pos===DATA.skillOrder.length){ fb.textContent="✅ 时间线排对了！从 1322 b.c. 一直到 2008 年。"; play("fb_done"); }
     else fb.textContent="✅ 对！接下来呢？"; }
   else{ wrongHere=true; fb.textContent="❌ 还没到它。想想课文里它发生在哪一步之后。"; play("fb_try"); } };
  pool.appendChild(b); }); })();
mcq(document.getElementById("skillyear"), DATA.skillYear.map(v=>({q:v[0],opts:v[1],ans:v[2]})), "sy");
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
<title>Reading Explorer 2 · Unit 3A — Was King Tut Murdered?</title><style>__CSS__</style></head>
<body>
<header>
<div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
<h1>👑 Was King Tut Murdered?</h1><p>Reading Explorer 2 · Unit 3A</p>
<div class="hero-icons">__PYRAMID____MASK____DNA__</div>
<div class="stars">⭐ <span id="starnum">0</span> / <span id="startotal">70</span></div></header>
<nav>
<button data-mode="read" class="on">课文精读</button><button data-mode="vocab">词汇工坊</button>
<button data-mode="chunk">拆句训练</button><button data-mode="comp">阅读理解</button>
<button data-mode="skill">技能攻略</button><button data-mode="self">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read">
<div class="card"><p class="big">点句子听朗读，点黄色生词看意思听发音。每段有「整段跟读」，跟着读一遍！最后一段是课本的专题页 Inside King Tut's Tomb。</p>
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
<div class="card"><h2>技能攻略：制作事件时间线（Creating a Timeline of Events）</h2>
<p class="big">当一篇文章讲<b>很多年里发生的事</b>，把事件按时间排成一条线，就不会读乱。方法三步：① 找出每个事件和它的<b>年份</b>；② 按年份<b>从早到晚</b>排；③ 没有年份的事件，用 before / after / then 判断它夹在哪两个事件之间。</p>
<p class="big">⚠️ 注意 <b>b.c.</b>（公元前）：数字越大，年代越早。比如 <b>1322 b.c.</b> 比 1000 b.c. 更早，而且比任何公元年份（1922、2008……）都早得多。</p>
<p class="big">例：图坦卡蒙约在 <b>1322 b.c.</b> 去世，他的墓穴直到 <b>1922</b> 年才被发现——时间线上，1322 b.c. 排在最前面，1922 排在它后面三千多年。</p></div>
<div class="card"><h2>练习 1：排出时间线</h2><p class="hint">下面 5 个事件的顺序被打乱了。按发生时间<b>从最早到最晚</b>依次点它们，点对后年份会显示出来。</p><div id="skillorder"></div></div>
<div class="card"><h2>练习 2：年份对对碰</h2><p class="hint">每个事件发生在哪一年？回课文扫描年份再选。</p><div id="skillyear"></div></div>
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
                .replace("__PYRAMID__", ICONS["pyramid"]).replace("__MASK__", ICONS["mask"])
                .replace("__DNA__", ICONS["dna"])
                .replace("__ICONS__", icons_html).replace("__JS__", js))
    open(os.path.join(APP, "index.html"), "w").write(html)
    print("built index.html", len(html))

if __name__ == "__main__":
    build()
