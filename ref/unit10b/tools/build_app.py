#!/usr/bin/env python3
"""Build REF Unit 10B When Weird Weather Strikes. Options shuffled at render."""
import json, html

# ---------- passage (display text, verified vs source_notes) ----------
PARAS = [
 ("A", [
  ("s_a1","Most of us know about hurricanes, droughts, and floods."),
  ("s_a2","But from time to time, nature delivers a weather event that is really unusual."),
 ]),
 ("B", [
  ("s_b1","One day in 2005, people in a small town in Serbia saw an unusual sight."),
  ("s_b2","It was raining frogs!"),
  ("s_b3","Without any warning, they found their streets filling with the little jumping creatures."),
  ("s_b4","“There were thousands of them,” one person told a local newspaper."),
  ("s_b5","“I thought perhaps a plane carrying frogs had exploded,” said another."),
  ("s_b6","Scientists believe a tornado passed over a lake and sucked up the frogs."),
  ("s_b7","It then dropped them on the town, far away."),
 ]),
 ("C", [
  ("s_c1","As if tornadoes aren't dangerous enough, some can actually be made of fire."),
  ("s_c2","When a wildfire reaches very high temperatures, it causes the air to heat up and then rise."),
  ("s_c3","Cooler air moves quickly to replace the hot air."),
  ("s_c4","This creates strong winds, which suck up the fire."),
  ("s_c5","When this happens—like it did in 2014, in Denver, United States—a fire tornado is created."),
  ("s_c6","A tornado like this can become 15 meters wide and grow as tall as a 40-story building."),
 ]),
 ("D", [
  ("s_d1","In 1942, hundreds of thousand-year-old skeletons were found under the ice of Lake Roopkund in the Himalayas."),
  ("s_d2","Many had holes in their skulls—but they weren't hurt in any other way."),
  ("s_d3","For years, the cause of their deaths was a mystery."),
  ("s_d4","Today, scientists think they were killed by giant hailstones."),
  ("s_d5","Hailstones are balls of ice that form when raindrops turn into ice."),
  ("s_d6","The ice pieces increase in size until the wind cannot hold them up."),
  ("s_d7","This results in hailstones falling to the ground, often at speeds of over 160 kilometers an hour."),
  ("s_d8","For the unlucky people at Lake Roopkund, there was nowhere to run."),
 ]),
]

WORDS = {
 "hurricanes":("hurricane","n. 飓风",""),
 "droughts":("drought","n. 干旱",""),
 "floods":("flood","n. 洪水",""),
 "delivers":("deliver","v. 送来；带来","deliver a weather event 带来一种天气现象"),
 "unusual":("unusual","adj. 不寻常的","反义词 usual 平常的；同义词 strange / weird"),
 "sight":("sight","n. 景象","an unusual sight 一幅不寻常的景象"),
 "warning":("warning","n. 警告；预兆","without any warning 毫无预兆地"),
 "creatures":("creature","n. 生物；动物","little jumping creatures 跳来跳去的小生物"),
 "thousands":("thousand","n. 千","thousands of 数以千计的"),
 "local":("local","adj. 当地的","a local newspaper 当地报纸"),
 "perhaps":("perhaps","adv. 也许","= maybe"),
 "plane":("plane","n. 飞机","= airplane"),
 "exploded":("explode","v. 爆炸","explosion n. 爆炸"),
 "believe":("believe","v. 相信；认为",""),
 "tornado":("tornado","n. 龙卷风","tornadoes 龙卷风（复数）"),
 "tornadoes":("tornado","n. 龙卷风",""),
 "sucked":("suck up","吸起；卷起","suck up the frogs 把青蛙吸起来"),
 "dropped":("drop","v. 掉落；使落下","drop them on the town 把它们丢到镇上"),
 "dangerous":("dangerous","adj. 危险的","danger n. 危险"),
 "actually":("actually","adv. 实际上；竟然",""),
 "wildfire":("wildfire","n. 野火；森林大火","wild + fire"),
 "temperatures":("temperature","n. 温度；气温","very high temperatures 很高的温度"),
 "causes":("cause","v. 导致；使发生","cause the air to rise 使空气上升"),
 "rise":("rise","v. 上升","rise–rose–risen"),
 "cooler":("cool","adj. 较凉的","cool–cooler–coolest"),
 "replace":("replace","v. 代替；取代","replace the hot air 取代热空气"),
 "creates":("create","v. 造成；产生","create strong winds 形成强风"),
 "suck":("suck up","吸起；卷起","suck up the fire 把火吸起来"),
 "created":("create","v. 造成；产生","a fire tornado is created 火龙卷形成了"),
 "meters":("meter","n. 米","15 meters wide 15 米宽"),
 "wide":("wide","adj. 宽的","15 meters wide 15 米宽"),
 "story":("story","n. 层（楼层）","a 40-story building 40 层楼"),
 "skeletons":("skeleton","n. 骨架；骸骨",""),
 "ice":("ice","n. 冰","under the ice 在冰层下"),
 "holes":("hole","n. 洞；孔","holes in their skulls 头骨上的洞"),
 "skulls":("skull","n. 头骨",""),
 "hurt":("hurt","v. 受伤；伤害","weren't hurt 没有受伤"),
 "deaths":("death","n. 死亡","the cause of their deaths 他们的死因"),
 "mystery":("mystery","n. 谜；奥秘","was a mystery 是个谜"),
 "scientists":("scientist","n. 科学家","science n. 科学"),
 "killed":("kill","v. 杀死；使丧生","were killed by 被……杀死"),
 "giant":("giant","adj. 巨大的","giant hailstones 巨大的冰雹"),
 "hailstones":("hailstone","n. 冰雹","hail + stone"),
 "form":("form","v. 形成","form when raindrops turn into ice"),
 "raindrops":("raindrop","n. 雨滴","rain + drop"),
 "pieces":("piece","n. 块；片","ice pieces 冰块"),
 "increase":("increase","v. 增加；变大","increase in size 体积变大"),
 "size":("size","n. 大小；尺寸","in size 在体积上"),
 "results":("result in","导致；造成","result in hailstones falling 导致冰雹落下"),
 "speeds":("speed","n. 速度","at speeds of over 160 kilometers an hour"),
 "unlucky":("unlucky","adj. 不幸的","反义词 lucky 幸运的"),
}
EXAMPLES = {
 "actually":"Some tornadoes can actually be made of fire.",
 "deliver":"Nature delivers a really unusual weather event.",
 "drop":"The tornado dropped the frogs on the town.",
 "explode":"He thought a plane had exploded.",
 "increase":"The ice pieces increase in size.",
 "local":"One person told a local newspaper.",
 "unusual":"It was a really unusual sight.",
 "warning":"The frogs came without any warning.",
 "tornado":"A tornado passed over a lake.",
 "hailstone":"Giant hailstones can kill people.",
 "skeleton":"Hundreds of skeletons were found under the ice.",
 "skull":"Many had holes in their skulls.",
 "mystery":"For years, the cause was a mystery.",
 "giant":"The hailstones were giant balls of ice.",
 "creature":"The streets were filling with little jumping creatures.",
 "suck up":"Strong winds suck up the fire.",
 "wildfire":"A wildfire can create a fire tornado.",
 "dangerous":"Tornadoes are very dangerous.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","nature sometimes delivers a really unusual weather event",
   ["hurricanes are the most dangerous weather","people should read local newspapers","scientists study Lake Roopkund"]),
 q("What does paragraph B mainly tell us?","Frogs rained down on a small town in Serbia",
   ["A plane exploded over Serbia","Tornadoes are made of fire","Hailstones killed hundreds of people"]),
 q("Paragraph C is mainly about ___ .","how a wildfire can create a tornado of fire",
   ["why Denver is a dangerous city","how to stop a wildfire","why cool air is dangerous"]),
 q("What is the main idea of paragraph D?","Giant hailstones probably killed the people at Lake Roopkund",
   ["Skeletons were found in the Himalayas in 1942","Ice can form on a lake","People should run from hailstones"]),
]

CARDS = [
 ("actually","adv. 实际上；竟然",""),("deliver","v. 送来；带来","deliver an event 带来一个事件"),
 ("drop","v. 掉落；使落下","drop on the town 落到镇上"),("explode","v. 爆炸","explosion 爆炸（名词）"),
 ("increase","v. 增加；变大","increase in size 体积变大"),("local","adj. 当地的","a local newspaper 当地报纸"),
 ("unusual","adj. 不寻常的","同义词 strange / weird"),("warning","n. 警告；预兆","without any warning 毫无预兆"),
 ("tornado","n. 龙卷风",""),("hailstone","n. 冰雹","hail + stone"),
 ("skeleton","n. 骨架；骸骨",""),("skull","n. 头骨",""),
 ("mystery","n. 谜；奥秘",""),("giant","adj. 巨大的","giant hailstones 巨大的冰雹"),
 ("creature","n. 生物；动物",""),("suck up","吸起；卷起","suck up the fire 把火吸起来"),
 ("wildfire","n. 野火；森林大火","wild + fire"),("dangerous","adj. 危险的","danger 危险（名词）"),
]

VOCAB1 = [
 q("Some tornadoes can ___ be made of fire. It is really true.","actually",["locally","usually","perhaps"]),
 q("From time to time, nature ___ a really unusual weather event.","delivers",["explodes","increases","warns"]),
 q("The tornado ___ the frogs on the town, far away.","dropped",["delivered","exploded","increased"]),
 q("“I thought a plane carrying frogs had ___ ,” said one person.","exploded",["dropped","delivered","increased"]),
 q("The ice pieces ___ in size until the wind cannot hold them up.","increase",["explode","drop","deliver"]),
 q("One person told a ___ newspaper about the frogs.","local",["giant","dangerous","unlucky"]),
 q("People in Serbia saw an ___ sight: it was raining frogs!","unusual",["ordinary","normal","usual"]),
 q("Without any ___ , their streets filled with frogs.","warning",["mystery","sight","creature"]),
]
VOCAB2 = [
 q("A ___ passed over a lake and sucked up the frogs.","tornado",["hailstone","wildfire","skeleton"]),
 q("Scientists think giant ___ killed the people at Lake Roopkund.","hailstones",["tornadoes","creatures","warnings"]),
 q("Hundreds of ___ were found under the ice in 1942.","skeletons",["hailstones","tornadoes","newspapers"]),
 q("For years, the cause of their deaths was a ___ .","mystery",["warning","sight","creature"]),
 q("When a ___ reaches very high temperatures, a fire tornado can form.","wildfire",["hailstone","skeleton","lake"]),
 q("The strong winds ___ the fire and create a fire tornado.","suck up",["drop on","run from","fill with"]),
]
MATCH = [
 ("actually","really; in fact"),
 ("explode","to burst suddenly into pieces"),
 ("increase","to become bigger or more"),
 ("local","nearby; of the place where you live"),
 ("unusual","not normal; strange"),
 ("warning","a sign or message that danger is coming"),
]

REBUILD = [
 (["But from time to time,","nature delivers a weather event","that is really unusual."],"from time to time：不时；偶尔"),
 (["Without any warning,","they found their streets filling","with the little jumping creatures."],"without any warning：毫无预兆地"),
 (["Scientists believe a tornado","passed over a lake","and sucked up the frogs."],"suck up：吸起、卷起"),
 (["When a wildfire reaches very high temperatures,","it causes the air","to heat up and then rise."],"cause sth. to do：导致……做"),
 (["Cooler air moves quickly","to replace","the hot air."],"replace：代替、取代"),
 (["The ice pieces increase in size","until the wind","cannot hold them up."],"until：直到……为止"),
 (["This results in hailstones","falling to the ground,","often at speeds of over 160 kilometers an hour."],"result in：导致、造成"),
]

READING = [
 q("Where did it rain frogs in 2005?","In a small town in Serbia",["In Denver, United States","At Lake Roopkund","In the Himalayas"]),
 q("What filled the streets of the Serbian town?","Little jumping creatures",["Balls of ice","Burning plants","Holes and skulls"]),
 q("What did one person think had happened to a plane?","It had exploded",["It had dropped ice","It had landed on a lake","It had delivered newspapers"]),
 q("According to scientists, where did the frogs come from?","A lake the tornado passed over",["A local newspaper office","A 40-story building","The ice of Lake Roopkund"]),
 q("What moves in to replace the hot air above a wildfire?","Cooler air",["Rain","Frogs","Hailstones"]),
 q("In which city did a fire tornado happen in 2014?","Denver",["A town in Serbia","Kyoto","A city in the Himalayas"]),
 q("How wide can a fire tornado become?","15 meters wide",["40 meters wide","160 meters wide","1,500 meters wide"]),
 q("Where were the skeletons found in 1942?","Under the ice of Lake Roopkund",["In a small town in Serbia","In Denver, United States","Under a 40-story building"]),
 q("What was strange about the skeletons?","Many had holes in their skulls but no other injuries",
   ["They were made of ice","They were only a few years old","They were found in a newspaper"]),
 q("When do hailstones form?","When raindrops turn into ice",
   ["When a tornado passes over a lake","When cooler air replaces hot air","When a wildfire reaches high temperatures"]),
]
NUMBERS = [
 q("2005 — What happened in this year?","It rained frogs in a small town in Serbia",
   ["A fire tornado formed in Denver","Skeletons were found at Lake Roopkund","Hailstones fell at 160 kilometers an hour"]),
 q("2014 — What is true about this year?","A fire tornado was created in Denver",
   ["Frogs rained down in Serbia","Hundreds of skeletons were found","A plane exploded over a lake"]),
 q("15 — What does this number tell us?","A fire tornado can become 15 meters wide",
   ["Hailstones fall 15 meters an hour","15 frogs fell on the town","The skeletons were 15 years old"]),
 q("40 — What does this number describe?","A fire tornado can grow as tall as a 40-story building",
   ["40 people died at Lake Roopkund","The ice was 40 meters thick","40 tornadoes hit Denver"]),
 q("1942 — What happened in this year?","Hundreds of skeletons were found under the ice of Lake Roopkund",
   ["It rained frogs in Serbia","A fire tornado formed in Denver","Scientists solved the mystery of the deaths"]),
 q("160 — What does this number mean?","Hailstones often fall at speeds of over 160 kilometers an hour",
   ["The hailstones were 160 meters wide","160 frogs fell on the town","The lake is 160 kilometers long"]),
]
ORDER_EVENTS = [
 "People at Lake Roopkund are killed by giant hailstones (about a thousand years ago)",
 "Hundreds of skeletons are found under the ice of Lake Roopkund (1942)",
 "Frogs rain down on a small town in Serbia (2005)",
 "A fire tornado is created in Denver (2014)",
]

SKILL = [
 q("“A tornado passed over a lake and sucked up the frogs.” The cause is ___ .","the tornado passing over the lake",
   ["the frogs raining on the town","the local newspaper report","the streets filling with creatures"]),
 q("“It causes the air to heat up and then rise.” Which word signals a cause–effect link?","causes",
   ["when","very","then"]),
 q("“This creates strong winds, which suck up the fire.” The effect of the cooler air moving in is ___ .","strong winds are created",
   ["the wildfire reaches high temperatures","the air heats up and rises","a plane explodes"]),
 q("“This results in hailstones falling to the ground.” The cause here is ___ .","the ice pieces growing too big for the wind to hold up",
   ["the hailstones hitting the ground","the people having nowhere to run","the skeletons being found in 1942"]),
 q("Which sentence shows an effect first, then its cause?","It was raining frogs because a tornado had sucked them up from a lake.",
   ["A tornado sucked up frogs, so it rained frogs.","The ice grew too big, so hailstones fell.","Cooler air moved in, so strong winds formed."]),
]
SPEED = [
 q("Where did it rain frogs?","A small town in Serbia",["Denver","Lake Roopkund","The Himalayas"]),
 q("How wide can a fire tornado become?","15 meters",["40 meters","160 meters","1,500 meters"]),
 q("How fast do hailstones often fall?","Over 160 kilometers an hour",["15 kilometers an hour","40 kilometers an hour","Over 1,500 kilometers an hour"]),
]

TIERS = [
 ("必须掌握（目标词）","actually · deliver · drop · explode · increase · local · unusual · warning"),
 ("中考高频","cause · create · result in · dangerous · mystery · giant · replace · believe"),
 ("先认识，不强求","hailstone · skeleton · skull · wildfire · creature · suck up"),
]
PATTERNS = [
 ("causes the air to heat up and then rise","cause + 宾语 + to do：导致……（因果信号词 cause）"),
 ("This creates strong winds","create：造成、产生（因果信号词）"),
 ("This results in hailstones falling","result in + doing：导致……（因果信号词）"),
 ("from time to time","不时；偶尔"),
 ("without any warning","毫无预兆地"),
 ("sucked up the frogs / suck up the fire","suck up：吸起、卷起"),
 ("increase in size until the wind cannot hold them up","until：直到……为止；in size 体积上"),
 ("as tall as a 40-story building","as … as：和……一样；40-story 40 层的"),
 ("As if tornadoes aren't dangerous enough","as if … not enough：好像……还不够似的"),
]
FINAL = [
 q("Nature sometimes ___ a really unusual weather event.","delivers",["explodes","increases","warns"]),
 q("It was raining frogs in a small town in ___ .","Serbia",["Denver","the Himalayas","Lake Roopkund"]),
 q("Without any ___ , the streets filled with frogs.","warning",["mystery","sight","size"]),
 q("A tornado ___ the frogs from a lake.","sucked up",["dropped on","ran from","filled with"]),
 q("Some tornadoes can ___ be made of fire.","actually",["locally","usually","perhaps"]),
 q("Cooler air moves in to ___ the hot air.","replace",["explode","deliver","increase"]),
 q("A fire tornado can grow as tall as a ___ building.","40-story",["15-story","160-story","1942-story"]),
 q("The skeletons were found under the ___ of Lake Roopkund.","ice",["fire","streets","newspaper"]),
 q("Many skeletons had holes in their ___ .","skulls",["creatures","warnings","sizes"]),
 q("The ice pieces ___ in size until the wind cannot hold them up.","increase",["explode","drop","deliver"]),
 q("Hailstones often fall at speeds of over ___ kilometers an hour.","160",["15","40","1,942"]),
 q("“This results in hailstones falling” — results in means ___ .","causes / leads to",
   ["happens before","is the same as","is a mystery"]),
]

DATA = {"mainIdea":MAIN_IDEA,"cards":CARDS,"vocab1":VOCAB1,"vocab2":VOCAB2,
        "match":MATCH,"rebuild":REBUILD,"reading":READING,"numbers":NUMBERS,
        "order":ORDER_EVENTS,"skill":SKILL,"speed":SPEED,"final":FINAL,
        "examples":EXAMPLES}
# ---------- passage HTML (static, scripts-off readable) ----------
import re
def sent_html(sid, text):
    out=[]
    for tok in re.split(r'(\s+)', text):
        m=re.match(r"^([A-Za-z'’\-]+)([.,!?—]*)$", tok)
        if m and m.group(1).lower() in WORDS:
            lemma,gloss,fam = WORDS[m.group(1).lower()]
            out.append(f'<button class="w" data-lemma="{lemma}" data-gloss="{html.escape(gloss)}" '
                       f'data-fam="{html.escape(fam)}">{html.escape(tok)}</button>')
        else:
            out.append(html.escape(tok))
    return f'<span class="sent" data-audio="{sid}">'+"".join(out)+'</span>'

paras_html=""
HEADINGS={}
for tag,sents in PARAS:
    if tag in HEADINGS:
        paras_html+=f'<h3 class="para-heading">{HEADINGS[tag]}</h3>'
    body=" ".join(sent_html(sid,t) for sid,t in sents)
    paras_html+=f'''<div class="para"><div class="para-head"><span class="para-tag">Paragraph {tag}</span>
<button class="play-para" data-audio="p_{tag.lower()}">▶ 整段跟读</button></div>
<p class="ptext">{body}</p><div class="check" data-check="{tag}"></div></div>'''

cards_html="".join(
 f'<div class="wcard"><b>{w}</b><div class="gloss">{g}</div>'
 + (f'<div class="fam">{f}</div>' if f else '')
 + f'<div class="ex">{EXAMPLES[w]}</div>'
 + f'<button class="speak" data-audio="w_{w.replace(chr(32),chr(95))}">🔊 单词</button> '
 + f'<button class="speak" data-audio="x_{w.replace(chr(32),chr(95))}">🔊 例句</button></div>'
 for w,g,f in CARDS)

tiers_html="".join(f'<div class="tier"><b>{t}</b><p>{w}</p></div>' for t,w in TIERS)
patterns_html="".join(f'<div class="tier"><b>{p}</b><p>{d}</p></div>' for p,d in PATTERNS)

LOGO = '''<svg class="logo" viewBox="0 0 100 100" aria-label="小光石"><polygon points="50,6 88,38 50,94 12,38" fill="#f5a623"/><polygon points="50,6 88,38 50,38" fill="#ffd98a"/><polygon points="50,6 50,38 12,38" fill="#f7c65c"/><circle cx="41" cy="52" r="3.4" fill="#5b3a00"/><circle cx="59" cy="52" r="3.4" fill="#5b3a00"/><path d="M42 63 Q50 70 58 63" stroke="#5b3a00" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="34" cy="60" r="4" fill="#ffb3a0" opacity=".8"/><circle cx="66" cy="60" r="4" fill="#ffb3a0" opacity=".8"/></svg>'''

# SVG tense chart (skill mode)
tense_rows=[("Simple present","facts","Wild weather is natural.","#2b8a3e"),
 ("Present continuous","changing situations","The weather is changing.","#1971c2"),
 ("Simple past","finished events","Cars floated down the streets.","#e8590c"),
 ("Present perfect","recent / unfinished","Rains have caused floods.","#862e9c")]
rows=""
for i,(name,use,ex,color) in enumerate(tense_rows):
    y=52+i*72
    rows+=f'<rect x="4" y="{y-26}" width="692" height="62" rx="12" fill="{color}" opacity="0.12"/>'
    rows+=f'<text x="16" y="{y}" font-size="17" font-weight="700" fill="{color}">{name}</text>'
    rows+=f'<text x="230" y="{y}" font-size="15" fill="#555">= {use}</text>'
    rows+=f'<text x="16" y="{y+24}" font-size="15" fill="#333">{ex}</text>'
TIMELINE=f'''<svg viewBox="0 0 700 345" class="info" role="img" aria-label="Understanding tenses chart">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Understanding Tenses — What Each Tense Tells You</text>{rows}</svg>'''

SECTION='''<svg viewBox="0 0 700 300" class="info" role="img" aria-label="Wild weather facts">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Wild Weather Around the World</text>
<text x="16" y="70" font-size="16" fill="#1971c2" font-weight="700">Floods</text><text x="150" y="70" font-size="15" fill="#333">heavy rains — many parts of the world</text>
<text x="16" y="120" font-size="16" fill="#e8590c" font-weight="700">Droughts</text><text x="150" y="120" font-size="15" fill="#333">Brazil and Australia</text>
<text x="16" y="170" font-size="16" fill="#c0392b" font-weight="700">Heat waves</text><text x="150" y="170" font-size="15" fill="#333">Europe — killed thousands</text>
<text x="16" y="220" font-size="16" fill="#862e9c" font-weight="700">Storms</text><text x="150" y="220" font-size="15" fill="#333">more hurricanes and tornadoes, more power</text>
<text x="16" y="270" font-size="15" fill="#666">2017 financial cost: 340 billion dollars</text></svg>'''


# --- 10B charts (override 10A) ---
ce_rows=[("Cause","a tornado passes over a lake","Effect: frogs are sucked up, then dropped on a town","#1971c2"),
 ("Cause","a wildfire heats the air; cooler air moves in","Effect: strong winds suck up the fire — a fire tornado","#e8590c"),
 ("Cause","ice pieces increase in size; wind cannot hold them","Effect: hailstones fall at over 160 km an hour","#862e9c"),
 ("Signal words","cause · create · result in · make","Ask: Which event happened first? Did it change the next?","#2b8a3e")]
rows=""
for i,(name,use,ex,color) in enumerate(ce_rows):
    y=52+i*72
    rows+=f'<rect x="4" y="{y-26}" width="692" height="62" rx="12" fill="{color}" opacity="0.12"/>'
    rows+=f'<text x="16" y="{y}" font-size="17" font-weight="700" fill="{color}">{name}</text>'
    rows+=f'<text x="170" y="{y}" font-size="15" fill="#555">{use}</text>'
    rows+=f'<text x="16" y="{y+24}" font-size="15" fill="#333">{ex}</text>'
TIMELINE=f'''<svg viewBox="0 0 700 345" class="info" role="img" aria-label="Understanding cause and effect chart">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Understanding Cause and Effect — Why It Happened, What Happened</text>{rows}</svg>'''
SECTION='''<svg viewBox="0 0 700 300" class="info" role="img" aria-label="Weird weather facts">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Three Weird Weather Events</text>
<text x="16" y="70" font-size="16" fill="#1971c2" font-weight="700">Frog rain</text><text x="170" y="70" font-size="15" fill="#333">Serbia, 2005 — thousands of frogs, no warning</text>
<text x="16" y="120" font-size="16" fill="#e8590c" font-weight="700">Fire tornado</text><text x="170" y="120" font-size="15" fill="#333">Denver, 2014 — 15 meters wide, 40 stories tall</text>
<text x="16" y="170" font-size="16" fill="#862e9c" font-weight="700">Giant hail</text><text x="170" y="170" font-size="15" fill="#333">Lake Roopkund — skeletons found in 1942</text>
<text x="16" y="220" font-size="16" fill="#2b8a3e" font-weight="700">Hail speed</text><text x="170" y="220" font-size="15" fill="#333">over 160 kilometers an hour</text>
<text x="16" y="270" font-size="15" fill="#666">Cause → Effect: look for cause, create, result in</text></svg>'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 10B — When Weird Weather Strikes</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fdf6ec;color:#33302b}}
header{{background:linear-gradient(135deg,#f2c48d,#e8875a);color:#4a2c14;padding:18px 16px 12px;text-align:center;position:relative}}
header h1{{margin:0;font-size:20px;padding:0 44px}}header p{{margin:4px 0 0;font-size:14px}}
.logo{{position:absolute;top:10px;right:12px;width:46px;height:46px}}
.stars{{font-size:15px;font-weight:700;margin-top:6px}}
nav{{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}}
nav button{{border:2px solid #c96f2e;background:#fdf0e2;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}}
nav button.on{{background:#c96f2e;color:#fff;font-weight:700}}
main{{max-width:760px;margin:0 auto;padding:14px}}
section.mode{{display:none}}section.mode.on{{display:block}}
.card,.para{{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}}
.para-head{{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}}
.para-tag{{background:#c96f2e;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}}
.play-para,.speak,.act{{background:#c96f2e;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}}
.speak{{padding:6px 12px;font-size:13px;margin-top:6px}}
.ptext{{font-size:18px;line-height:1.75}}
.sent{{cursor:pointer;border-radius:6px;padding:1px 2px}}.sent:hover{{background:#fff3cd}}.sent.playing{{background:#d3f9d8}}
button.w{{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}}
.check{{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}}
.q{{font-weight:700;margin:14px 0 8px;font-size:16px}}
.opt{{display:block;width:100%;text-align:left;background:#fdf6ec;border:2px solid #e8b06a;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}}
.opt.right{{background:#d3f9d8;border-color:#2b8a3e}}.opt.wrong{{background:#ffe3e3;border-color:#e63946}}
.fb{{font-weight:700;margin-top:6px;min-height:20px}}
.wordgrid{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.wcard{{background:#fff;border:2px solid #f0d3ae;border-radius:14px;padding:12px}}
.wcard b{{font-size:18px}}.gloss{{font-size:14px;margin:4px 0}}.fam{{font-size:12px;color:#666}}.ex{{font-size:13px;color:#555;margin-top:4px}}
.chip{{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}}
.chip.used{{opacity:.35;pointer-events:none}}.chip.sel{{background:#4dabf7;color:#fff}}
.slot{{min-height:44px;border:2px dashed #e8b06a;border-radius:12px;padding:8px;margin:8px 0;font-size:16px;background:#fffdf7}}
.tier{{background:#fff;border-left:5px solid #e8875a;border-radius:10px;padding:10px 14px;margin:10px 0}}
.tier p{{margin:4px 0;font-size:15px}}
.info{{width:100%;height:auto;background:#fffdf7;border-radius:12px}}
#popup{{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#fff;border:2px solid #e8875a;border-radius:16px;padding:14px 18px;box-shadow:0 8px 30px rgba(0,0,0,.2);display:none;z-index:50;max-width:92vw}}
#popup b{{font-size:20px}}#popup .close{{float:right;border:0;background:none;font-size:18px;cursor:pointer}}
footer{{text-align:center;padding:22px 10px 30px;color:#8a6d4b;font-size:14px}}
.timer{{font-weight:800;color:#c0392b;font-size:18px}}
h2{{font-size:20px}}h3{{font-size:17px;margin-top:22px}}
</style></head><body>
<header>{LOGO}<h1>🐸 When Weird Weather Strikes</h1>
<p>Reading Explorer Foundations · Unit 10B · Forces of Nature</p><p>LumiStone 光石语言学苑</p>
<div class="stars">⭐ <span id="starCount">0</span> / 70</div>
<button class="speak" data-audio="title">🔊 听标题</button></header>
<div id="diag" style="background:#fff3cd;color:#7a4a00;text-align:center;padding:8px;font-size:14px">正在加载训练程序…如果长时间停在这里，请截图发给老师。</div>
<nav id="nav">
<button class="on" onclick="showMode('m-read',this)">课文精读</button>
<button onclick="showMode('m-vocab',this)">词汇工坊</button>
<button onclick="showMode('m-rebuild',this)">拆句训练</button>
<button onclick="showMode('m-comp',this)">阅读理解</button>
<button onclick="showMode('m-skill',this)">技能攻略</button>
<button onclick="showMode('m-check',this)">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read"><h2>课文精读</h2>
<p>点句子听朗读，点黄色生词看意思，每段听完做一道主旨题。</p>
<div class="card"><b>图片说明</b><p>A giant cloud of dust, called a haboob, covers the city of Phoenix, Arizona, USA. The wall of dust is 1,500 meters tall and 160 kilometers long.（一团巨大的尘云——哈布沙尘暴——笼罩着美国亚利桑那州凤凰城，尘墙高 1,500 米、长 160 公里。）</p><p>A tornado of fire is formed by strong winds in a forest fire.（森林火灾中的强风形成了火龙卷。）</p><p>Some hailstones can be as large as tennis balls.（有些冰雹可以大到网球那么大。）</p></div>
{paras_html}</section>

<section class="mode" id="m-vocab"><h2>词汇工坊</h2><h3>生词卡片</h3>
<div class="wordgrid">{cards_html}</div>
<h3>练习 1：选词填空</h3><div id="vocab1"></div>
<h3>练习 2：词库填空</h3><div id="vocab2"></div>
<h3>练习 3：配对（词 ↔ 英文解释）</h3><p>先点左边的词，再点右边的解释。</p><div id="match"></div>
</section>

<section class="mode" id="m-rebuild"><h2>拆句训练</h2>
<p>点语块，按正确顺序拼成课文原句。</p><div id="rebuild"></div></section>

<section class="mode" id="m-comp"><h2>阅读理解</h2><div id="reading"></div>
<h3>🔢 数字侦探：课文里的数字</h3><div id="numbers"></div>
<h3>⏳ 时间排序挑战</h3><p>按时间先后顺序，依次点击四件事。</p><div id="order"></div></section>

<section class="mode" id="m-skill"><h2>技能攻略：Understanding Cause and Effect（理解因果关系）</h2>
<div class="card"><p><b>Cause（原因）</b>是让事情发生的动作，<b>Effect（结果）</b>是它带来的后果。找因果先盯信号词：<b>cause、create、result in、make</b>；没有信号词时问自己两句：哪件事先发生？它改变了后面那件事吗？</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>因果侦探练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>速读卡：Weird Weather Numbers</b><p>Frog rain: Serbia, 2005 · Fire tornado: 15 meters wide · Hail: over 160 kilometers an hour</p></div>
<div id="speed"></div></section>

<section class="mode" id="m-check"><h2>分层自查</h2><h3>知识点分层</h3>{tiers_html}
<h3>句型宝库</h3>{patterns_html}
<h3>终极自查（12 题）</h3><div id="final"></div></section>
</main>
<div id="popup"><button class="close" onclick="document.getElementById('popup').style.display='none'">✕</button>
<b id="popWord"></b><div id="popGloss"></div><div id="popFam" class="fam"></div><div id="popEx" class="ex"></div>
<button class="speak" id="popAudio">🔊 发音</button></div>
<footer>LumiStone语言学苑出品<br>语言之中，遇见文化根脉 · Where Language Meets Heritage</footer>
<script>
const DATA={json.dumps(DATA,ensure_ascii=False)};
window.__posLog=[];  /* QC: correct-option position per render */
function shuffle(a){{a=a.slice();for(let i=a.length-1;i>0;i--){{const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}}return a;}}
const KEY='ref10b_stars';
let stars=new Set(JSON.parse(localStorage.getItem(KEY)||'[]'));
function award(id){{if(!stars.has(id)){{stars.add(id);localStorage.setItem(KEY,JSON.stringify([...stars]));document.getElementById('starCount').textContent=stars.size;}}}}
document.getElementById('starCount').textContent=stars.size;
let curAudio=null;
function play(name){{if(curAudio)curAudio.pause();curAudio=new Audio('assets/audio/'+name+'.mp3');curAudio.play().catch(()=>{{}});}}
document.addEventListener('click',e=>{{
  const s=e.target.closest('[data-audio]');
  if(s&&!e.target.closest('button.w')){{play(s.dataset.audio);
    if(s.classList.contains('sent')){{document.querySelectorAll('.sent.playing').forEach(x=>x.classList.remove('playing'));s.classList.add('playing');}}}}
  const w=e.target.closest('button.w');
  if(w){{const p=document.getElementById('popup');p.style.display='block';
    document.getElementById('popWord').textContent=w.dataset.lemma;
    document.getElementById('popGloss').textContent=w.dataset.gloss;
    document.getElementById('popFam').textContent=w.dataset.fam||'';
    const ex=DATA.examples[w.dataset.lemma];
    document.getElementById('popEx').textContent=ex||'';
    document.getElementById('popAudio').onclick=()=>play('w_'+w.dataset.lemma.replace(/ /g,'_'));
    play('w_'+w.dataset.lemma.replace(/ /g,'_'));}}
}});
window.showMode=function(id,btn){{document.querySelectorAll('section.mode').forEach(s=>s.classList.remove('on'));
  document.querySelectorAll('nav button').forEach(x=>x.classList.remove('on'));
  document.getElementById(id).classList.add('on');if(btn)btn.classList.add('on');window.scrollTo(0,0);}};
window.addEventListener('error',function(e){{var d=document.getElementById('diag');
  if(d){{d.style.display='block';d.style.background='#ffe3e3';d.textContent='程序出错：'+e.message+' 请截图发给老师。';}}}});
/* ---- generic choice renderer: options shuffled EVERY render ---- */
function renderChoice(box,q,starId,onDone){{
  const opts=shuffle(q.opts);
  window.__posLog.push(opts.findIndex(o=>o.ok));
  const wrap=document.createElement('div');
  const qt=document.createElement('div');qt.className='q';qt.textContent=q.q;wrap.appendChild(qt);
  const fb=document.createElement('div');fb.className='fb';
  let done=false;
  opts.forEach(o=>{{const b=document.createElement('button');b.className='opt';b.textContent=o.t;
    b.onclick=()=>{{if(done)return;
      if(o.ok){{done=true;b.classList.add('right');fb.textContent='✅ 答对了！'+(q.note||'');play('fb_yes');award(starId);if(onDone)onDone(true);}}
      else{{b.classList.add('wrong');fb.textContent='❌ 再想想';play('fb_try');}}}};
    wrap.appendChild(b);}});
  wrap.appendChild(fb);box.appendChild(wrap);return wrap;
}}
function renderQuiz(boxId,qs,prefix,shuffleQs=true){{
  const box=document.getElementById(boxId);
  const order=shuffleQs?shuffle(qs.map((q,i)=>[q,i])):qs.map((q,i)=>[q,i]);
  order.forEach(([q,i])=>renderChoice(box,q,prefix+i));
}}
document.querySelectorAll('[data-check]').forEach((el,i)=>renderChoice(el,DATA.mainIdea[i],'mi'+i));
renderQuiz('vocab1',DATA.vocab1,'v1_');
renderQuiz('vocab2',DATA.vocab2,'v2_');
renderQuiz('reading',DATA.reading,'r_');
renderQuiz('numbers',DATA.numbers,'n_');
renderQuiz('skill',DATA.skill,'sk_',false);
renderQuiz('final',DATA.final,'f_');

/* matching: definitions shuffled */
(function(){{
  const box=document.getElementById('match');
  const defs=shuffle(DATA.match.map((m,i)=>({{d:m[1],i}})));
  window.__posLog.push(-1);
  let sel=null;const solved=new Set();
  const wrow=document.createElement('div'),drow=document.createElement('div');
  DATA.match.forEach((m,i)=>{{const c=document.createElement('button');c.className='chip';c.textContent=m[0];
    c.onclick=()=>{{if(solved.has(i))return;sel=i;wrow.querySelectorAll('.chip').forEach(x=>x.classList.remove('sel'));c.classList.add('sel');}};
    wrow.appendChild(c);}});
  defs.forEach(o=>{{const b=document.createElement('button');b.className='opt';b.textContent=o.d;
    b.onclick=()=>{{if(sel===null||solved.has(o.i))return;
      if(sel===o.i){{solved.add(o.i);b.classList.add('right');award('m_'+o.i);play('fb_yes');
        wrow.children[o.i].classList.add('used');sel=null;}}
      else{{b.classList.add('wrong');play('fb_try');setTimeout(()=>b.classList.remove('wrong'),700);}}}};
    drow.appendChild(b);}});
  box.appendChild(wrow);box.appendChild(drow);
}})();

/* sentence rebuild: chips shuffled */
(function(){{
  const box=document.getElementById('rebuild');
  DATA.rebuild.forEach((item,idx)=>{{
    const [chunks,note]=item;
    const wrap=document.createElement('div');wrap.className='card';
    wrap.innerHTML='<div class="q">第 '+(idx+1)+' 句</div>';
    const slot=document.createElement('div');slot.className='slot';
    const pool=document.createElement('div');const fb=document.createElement('div');fb.className='fb';
    let picked=[];
    shuffle(chunks).forEach(c=>{{const b=document.createElement('button');b.className='chip';b.textContent=c;
      b.onclick=()=>{{picked.push(c);b.classList.add('used');slot.textContent=picked.join(' ');
        if(picked.length===chunks.length){{
          if(picked.join('|')===chunks.join('|')){{fb.textContent='✅ 拼对了！'+note;play('fb_yes');award('rb'+idx);}}
          else{{fb.textContent='❌ 顺序不对，已重置，再试一次';play('fb_try');
            picked=[];slot.textContent='';pool.querySelectorAll('.chip').forEach(x=>x.classList.remove('used'));}}}}}};
      pool.appendChild(b);}});
    const reset=document.createElement('button');reset.className='act';reset.textContent='重来';
    reset.onclick=()=>{{picked=[];slot.textContent='';pool.querySelectorAll('.chip').forEach(x=>x.classList.remove('used'));}};
    wrap.appendChild(slot);wrap.appendChild(pool);wrap.appendChild(reset);wrap.appendChild(fb);
    box.appendChild(wrap);
  }});
}})();

/* ordering challenge: events shuffled */
(function(){{
  const box=document.getElementById('order');
  const fb=document.createElement('div');fb.className='fb';
  let next=0;
  shuffle(DATA.order.map((t,i)=>({{t,i}}))).forEach(o=>{{
    const b=document.createElement('button');b.className='opt';b.textContent=o.t;
    b.onclick=()=>{{if(o.i===next){{b.classList.add('right');next++;
        if(next===DATA.order.length){{fb.textContent='✅ 顺序全对！';play('fb_done');
          award('ord1');award('ord2');award('ord3');}}}}
      else{{b.classList.add('wrong');fb.textContent='❌ 顺序不对，从头再来';play('fb_try');
        next=0;box.querySelectorAll('.opt').forEach(x=>x.classList.remove('right','wrong'));}}}};
    box.appendChild(b);}});
  box.appendChild(fb);
}})();

/* speed challenge: 10s timer, options shuffled */
(function(){{
  const box=document.getElementById('speed');
  DATA.speed.forEach((q,i)=>{{
    const start=document.createElement('button');start.className='act';
    start.textContent='开始第 '+(i+1)+' 题（10 秒）';
    const holder=document.createElement('div');
    start.onclick=()=>{{start.remove();
      const t=document.createElement('div');t.className='timer';let left=10;t.textContent='⏱ '+left;
      holder.appendChild(t);
      const iv=setInterval(()=>{{left--;t.textContent='⏱ '+left;
        if(left<=0){{clearInterval(iv);t.textContent='⏱ 时间到！再点一次重来';
          holder.querySelectorAll('.opt').forEach(b=>b.disabled=true);}}}},1000);
      renderChoice(holder,q,'sp'+i,()=>clearInterval(iv));}};
    box.appendChild(start);box.appendChild(holder);
  }});
}})();
var _d=document.getElementById('diag');if(_d)_d.style.display='none';
</script></body></html>'''

with open('/home/hatch/workspace/lumistone-apps/ref/unit10b/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
