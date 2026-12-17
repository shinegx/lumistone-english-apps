#!/usr/bin/env python3
"""Build REF Unit 11A The Mammoth's Tale. Options shuffled at render."""
import json, html

# ---------- passage (display text, verified vs source_notes) ----------
PARAS = [
 ("A", [
  ("s_a1","The strange animal in the ice looked like it was sleeping."),
  ("s_a2","Ten-year-old Kostia Khudi and his brother had never seen anything like it."),
  ("s_a3","Their father, a reindeer herder named Yuri Khudi, went to ask a friend for advice."),
  ("s_a4","But when he returned, the body had disappeared."),
 ]),
 ("B", [
  ("s_b1","Yuri soon found the animal's body leaning against a store in a nearby town."),
  ("s_b2","While he was away, his cousin had sold it to the store owner."),
  ("s_b3","Dogs had eaten part of the tail and ear."),
  ("s_b4","But it was still in almost “as close to perfect condition as you can imagine,” says scientist Daniel Fisher."),
  ("s_b5","The police came to help."),
  ("s_b6","The body was taken by helicopter to a museum."),
  ("s_b7","The animal was a baby mammoth from the Ice Age."),
  ("s_b8","It was female, so the scientists named it after Yuri's wife."),
 ]),
 ("C", [
  ("s_c1","From Siberia, the mammoth was sent to the Netherlands and Japan."),
  ("s_c2","Scientists there studied it in detail."),
  ("s_c3","Studies of her teeth and tusks showed she was just one month old when she died."),
  ("s_c4","Research has also shown us the sequence of events that led to her death."),
  ("s_c5","Lyuba fell and died near a muddy river."),
  ("s_c6","The mud helped keep her body frozen until she was found, 40,000 years later."),
  ("s_c7","Scientists hope that further studies will help explain how mammoths like Lyuba lived."),
  ("s_c8","They also want to know why mammoths became extinct."),
 ]),
]

WORDS = {
 "strange":("strange","adj. 奇怪的",""),
 "ice":("ice","n. 冰","in the ice 在冰里"),
 "sleeping":("sleep","v. 睡觉","looked like it was sleeping 看起来像在睡觉"),
 "reindeer":("reindeer","n. 驯鹿","a reindeer herder 驯鹿牧人"),
 "herder":("herder","n. 牧人","looks after a large group of animals"),
 "advice":("advice","n. 建议","ask a friend for advice 向朋友征求建议"),
 "returned":("return","v. 返回","when he returned 当他回来时"),
 "disappeared":("disappear","v. 消失","the body had disappeared 尸体不见了"),
 "leaning":("lean against","靠在……上","leaning against a store 靠在一家商店旁"),
 "nearby":("nearby","adj. 附近的","a nearby town 附近的小镇"),
 "cousin":("cousin","n. 堂/表亲",""),
 "sold":("sell","v. 卖","sell–sold–sold"),
 "owner":("owner","n. 主人；店主","the store owner 店主"),
 "tail":("tail","n. 尾巴",""),
 "perfect":("perfect","adj. 完美的","perfect condition 完美的状态"),
 "condition":("condition","n. 状态；状况","in perfect condition 保存完好"),
 "imagine":("imagine","v. 想象","as you can imagine 正如你能想象的"),
 "scientist":("scientist","n. 科学家","science n. 科学"),
 "police":("police","n. 警察","The police came to help. 警察来帮忙了。"),
 "helicopter":("helicopter","n. 直升机","by helicopter 乘直升机"),
 "museum":("museum","n. 博物馆",""),
 "female":("female","adj. 雌性的","反义词 male 雄性的"),
 "named":("name","v. 命名","named it after Yuri's wife 以尤里的妻子命名"),
 "sent":("send","v. 送；寄","send–sent–sent；was sent 被送往"),
 "detail":("detail","n. 细节","in detail 详细地"),
 "teeth":("tooth","n. 牙齿","tooth–teeth"),
 "tusks":("tusk","n. 长牙；獠牙","long, curved tusks 又长又弯的长牙"),
 "research":("research","n. 研究","Research has shown us 研究向我们表明"),
 "sequence":("sequence","n. 顺序；一系列","the sequence of events 事件的先后顺序"),
 "events":("event","n. 事件",""),
 "muddy":("muddy","adj. 泥泞的","a muddy river 泥泞的河边"),
 "mud":("mud","n. 泥","wet mud 湿泥"),
 "frozen":("frozen","adj. 冻结的","keep her body frozen 让她的身体保持冻结"),
 "further":("further","adj. 进一步的","further studies 进一步的研究"),
 "explain":("explain","v. 解释","help explain 帮助解释"),
 "extinct":("extinct","adj. 灭绝的","became extinct 灭绝了"),
}
EXAMPLES = {
 "disappear":"When Yuri returned, the body had disappeared.",
 "further":"Scientists hope further studies will explain how mammoths lived.",
 "imagine":"It was as close to perfect as you can imagine.",
 "in detail":"Scientists studied the mammoth in detail.",
 "nearby":"Yuri found the body in a nearby town.",
 "owner":"His cousin had sold it to the store owner.",
 "perfect":"The body was in almost perfect condition.",
 "store":"The body was leaning against a store.",
 "mammoth":"Lyuba was a baby mammoth from the Ice Age.",
 "extinct":"Scientists want to know why mammoths became extinct.",
 "tusk":"Studies of her teeth and tusks showed her age.",
 "herder":"Yuri Khudi was a reindeer herder.",
 "advice":"He went to ask a friend for advice.",
 "condition":"The body was still in almost perfect condition.",
 "frozen":"The mud helped keep her body frozen.",
 "museum":"The body was taken by helicopter to a museum.",
 "helicopter":"The police helped take the body by helicopter.",
 "female":"The baby mammoth was female.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","two boys find a strange animal in the ice, but it disappears",
   ["scientists study a baby mammoth in Japan","mammoths became extinct 4,000 years ago","a store owner buys a mammoth"]),
 q("What does paragraph B mainly tell us?","The body is found again and taken to a museum",
   ["Lyuba fell near a muddy river","Mammoths had long, curved tusks","Scientists study Lyuba's teeth"]),
 q("Paragraph C is mainly about ___ .","what scientists learned from studying Lyuba",
   ["how Yuri's cousin sold the body","why dogs ate part of the tail","where reindeer herders live"]),
]

CARDS = [
 ("disappear","v. 消失","the body had disappeared 尸体不见了"),
 ("further","adj. 进一步的","further studies 进一步的研究"),
 ("imagine","v. 想象","as you can imagine 正如你能想象的"),
 ("in detail","详细地","study it in detail 详细研究它"),
 ("nearby","adj. 附近的","a nearby town 附近的小镇"),
 ("owner","n. 主人；店主","the store owner 店主"),
 ("perfect","adj. 完美的","perfect condition 完美的状态"),
 ("store","n. 商店","leaning against a store 靠在商店旁"),
 ("mammoth","n. 猛犸象","a baby mammoth 一只小猛犸象"),
 ("extinct","adj. 灭绝的","became extinct 灭绝了"),
 ("tusk","n. 长牙；獠牙","teeth and tusks 牙齿和长牙"),
 ("herder","n. 牧人","a reindeer herder 驯鹿牧人"),
 ("advice","n. 建议","ask for advice 征求建议"),
 ("condition","n. 状态；状况","in perfect condition 保存完好"),
 ("frozen","adj. 冻结的","keep her body frozen 保持冻结"),
 ("museum","n. 博物馆","taken to a museum 被送到博物馆"),
 ("helicopter","n. 直升机","by helicopter 乘直升机"),
 ("female","adj. 雌性的","反义词 male 雄性的"),
]

VOCAB1 = [
 q("But when Yuri returned, the body had ___ .","disappeared",["imagined","leaned","frozen"]),
 q("Scientists hope that ___ studies will help explain how mammoths lived.","further",["nearby","perfect","female"]),
 q("It was as close to perfect condition as you can ___ .","imagine",["disappear","lean","sell"]),
 q("Scientists in the Netherlands and Japan studied it ___ .","in detail",["in danger","in action","in fact"]),
 q("Yuri found the body leaning against a store in a ___ town.","nearby",["frozen","perfect","female"]),
 q("His cousin had sold it to the store ___ .","owner",["herder","scientist","cousin"]),
 q("The body was still in almost ___ condition.","perfect",["nearby","muddy","strange"]),
 q("The animal's body was leaning against a ___ .","store",["museum","river","helicopter"]),
]
VOCAB2 = [
 q("Lyuba was a baby ___ from the Ice Age.","mammoth",["elephant","reindeer","scientist"]),
 q("Scientists want to know why mammoths became ___ .","extinct",["frozen","perfect","nearby"]),
 q("Studies of her teeth and ___ showed she was one month old.","tusks",["tails","ears","stores"]),
 q("Yuri Khudi was a reindeer ___ .","herder",["owner","scientist","police officer"]),
 q("The mud helped keep her body ___ for 40,000 years.","frozen",["perfect","female","nearby"]),
 q("The body was taken by helicopter to a ___ .","museum",["store","river","town"]),
]
MATCH = [
 ("disappear","to go away so it can no longer be seen"),
 ("imagine","to picture something in your mind"),
 ("in detail","very carefully, looking at every part"),
 ("nearby","close; not far away"),
 ("owner","the person who owns something"),
 ("perfect","as good as it can possibly be"),
]

REBUILD = [
 (["The strange animal in the ice","looked like","it was sleeping."],"look like：看起来像"),
 (["Their father, a reindeer herder named Yuri Khudi,","went to ask a friend","for advice."],"ask sb. for advice：向某人征求建议"),
 (["Yuri soon found the animal's body","leaning against a store","in a nearby town."],"lean against：靠在……上"),
 (["While he was away,","his cousin had sold it","to the store owner."],"while：当……的时候"),
 (["The body was taken","by helicopter","to a museum."],"was taken：被带走（被动语态）"),
 (["It was female,","so the scientists named it","after Yuri's wife."],"name … after …：以……命名"),
 (["The mud helped keep her body frozen","until she was found,","40,000 years later."],"until：直到……为止"),
]

READING = [
 q("Who first saw the strange animal in the ice?","Kostia Khudi and his brother",
   ["Daniel Fisher and the police","The store owner and his cousin","Scientists in Japan"]),
 q("Why did Yuri go to see a friend?","To ask for advice",["To sell the body","To buy a store","To study mammoths"]),
 q("What happened while Yuri was away?","His cousin sold the body to a store owner",
   ["Dogs took the body to a museum","The police found the body in the ice","Scientists sent the body to Japan"]),
 q("What had dogs eaten?","Part of the tail and ear",["The teeth and tusks","The whole body","Part of the store"]),
 q("How was the body taken to the museum?","By helicopter",["By reindeer","By boat","It was carried by dogs"]),
 q("Why was the baby mammoth named Lyuba?","It was named after Yuri's wife",
   ["It was named after the town","It was named after Daniel Fisher","Lyuba means 'ice' in Siberia"]),
 q("To which two places was the mammoth sent from Siberia?","The Netherlands and Japan",
   ["France and Japan","The Netherlands and China","Japan and the United States"]),
 q("How old was Lyuba when she died?","One month old",["Ten years old","4,000 years old","40,000 years old"]),
 q("Where did Lyuba fall and die?","Near a muddy river",["In a nearby town","Inside a museum","Against a store"]),
 q("What do scientists still want to know?","Why mammoths became extinct",
   ["Who sold the body","Where the store was","How old Kostia was"]),
]
NUMBERS = [
 q("Ten — What does this number tell us?","Kostia Khudi was ten years old",
   ["Lyuba was ten months old","Ten scientists studied Lyuba","The body was found ten years later"]),
 q("One month — What is true about this time?","Lyuba was just one month old when she died",
   ["Yuri was away for one month","The body was in the store for one month","Scientists studied her for one month"]),
 q("40,000 — What does this number mean?","Lyuba was found 40,000 years after she died",
   ["Mammoths became extinct 40,000 years ago","40,000 mammoths lived in Siberia","The body weighed 40,000 kilograms"]),
 q("4,000 — What happened about this many years ago?","Woolly mammoths became extinct",
   ["Lyuba fell near a river","Kostia found the body","The museum was built"]),
 q("470,000 — What does this number describe?","About 470,000 elephants are living today",
   ["470,000 mammoths lived in Siberia","Lyuba's body was 470,000 years old","470,000 people visited the museum"]),
]
ORDER_EVENTS = [
 "Lyuba falls and dies near a muddy river (40,000 years ago)",
 "Kostia and his brother find the strange animal in the ice",
 "Yuri's cousin sells the body to a store owner",
 "The body is taken by helicopter to a museum",
 "Scientists study Lyuba in the Netherlands and Japan",
]

SKILL = [
 q("“The body was taken by helicopter to a museum.” The receiver of the action is ___ .","the body",
   ["the helicopter","the museum","the police"]),
 q("“The mammoth was sent to the Netherlands and Japan.” This sentence is ___ .","passive — the mammoth receives the action",
   ["active — the mammoth does the action","about the future","a question"]),
 q("“Dogs had eaten part of the tail.” The doer of the action is ___ .","dogs",
   ["part of the tail","the ear","Yuri"]),
 q("Which sentence is passive?","The baby mammoth was named after Yuri's wife.",
   ["Scientists studied it in detail.","Lyuba fell near a muddy river.","Yuri found the body in a nearby town."]),
 q("“His cousin had sold it to the store owner.” In passive form, this becomes ___ .","It had been sold to the store owner.",
   ["It had sold to the store owner.","It was sell to the store owner.","It sells to the store owner."]),
 q("“Scientists will study the body further.” In passive form, this becomes ___ .","The body will be studied further.",
   ["The body will study further.","The body is study further.","The body studied further by will."]),
]
SPEED = [
 q("How old was Kostia?","Ten years old",["One month old","40,000 years old","Four years old"]),
 q("How old was Lyuba when she died?","One month old",["Ten years old","4,000 years old","40,000 years old"]),
 q("How many years later was Lyuba found?","40,000 years",["4,000 years","470,000 years","Ten years"]),
]

# Listening: audio sentence -> question (stem/options do not leak the answer;
# options stay locked until the audio finishes, Next appears after answering)
LISTEN = [
 {"audio":"s_a4","q":"What happened when the father came back?",
  "opts":[{"t":"The body was no longer there.","ok":1},{"t":"The body was in a museum."},{"t":"The dogs were sleeping."},{"t":"The store was closed."}]},
 {"audio":"s_b2","q":"What did the cousin do?",
  "opts":[{"t":"He sold the body to a store owner.","ok":1},{"t":"He took the body to Japan."},{"t":"He asked a friend for advice."},{"t":"He studied the teeth and tusks."}]},
 {"audio":"s_b6","q":"How did the body travel to the museum?",
  "opts":[{"t":"By helicopter.","ok":1},{"t":"By reindeer."},{"t":"By boat."},{"t":"On foot."}]},
 {"audio":"s_c3","q":"How old was Lyuba when she died?",
  "opts":[{"t":"One month old.","ok":1},{"t":"Ten years old."},{"t":"One year old."},{"t":"Four thousand years old."}]},
 {"audio":"s_c6","q":"How long was Lyuba's body frozen before she was found?",
  "opts":[{"t":"40,000 years.","ok":1},{"t":"4,000 years."},{"t":"400 years."},{"t":"40 years."}]},
]

TIERS = [
 ("必须掌握（目标词）","disappear · further · imagine · in detail · nearby · owner · perfect · store"),
 ("中考高频","advice · condition · explain · female · frozen · museum · strange · extinct"),
 ("先认识，不强求","mammoth · tusk · herder · reindeer · helicopter · sequence"),
]
PATTERNS = [
 ("The body was taken by helicopter","be + 过去分词：被动语态，承受者作主语"),
 ("the mammoth was sent to the Netherlands","was sent：被送往（send–sent–sent）"),
 ("named it after Yuri's wife","name … after …：以……命名"),
 ("leaning against a store","lean against：靠在……上"),
 ("ask a friend for advice","ask sb. for advice：向某人征求建议"),
 ("as close to perfect condition as you can imagine","as … as you can imagine：尽可能接近完美"),
 ("keep her body frozen until she was found","keep + 宾语 + 形容词；until 直到……为止"),
 ("the sequence of events that led to her death","lead to：导致；that 引导定语从句"),
 ("in detail / in danger / in fact","in + 名词短语：详细地 / 在危险中 / 事实上"),
]
FINAL = [
 q("The strange animal in the ice looked like it was ___ .","sleeping",["running","eating","hiding"]),
 q("Kostia Khudi was ___ years old.","ten",["one","forty","four"]),
 q("Yuri went to ask a friend for ___ .","advice",["money","food","a helicopter"]),
 q("When Yuri returned, the body had ___ .","disappeared",["imagined","leaned","frozen"]),
 q("The body was leaning against a ___ in a nearby town.","store",["museum","river","school"]),
 q("Dogs had eaten part of the ___ and ear.","tail",["tusk","tooth","hair"]),
 q("The body was taken by ___ to a museum.","helicopter",["reindeer","boat","train"]),
 q("The scientists named the mammoth after Yuri's ___ .","wife",["cousin","brother","friend"]),
 q("Scientists studied Lyuba ___ in the Netherlands and Japan.","in detail",["in danger","in action","in fact"]),
 q("Lyuba was just ___ old when she died.","one month",["ten years","one year","40,000 years"]),
 q("The mud helped keep her body ___ .","frozen",["perfect","female","nearby"]),
 q("“The body was taken to a museum” is a ___ sentence.","passive",["active","future","question"]),
]

DATA = {"mainIdea":MAIN_IDEA,"cards":CARDS,"vocab1":VOCAB1,"vocab2":VOCAB2,
        "match":MATCH,"rebuild":REBUILD,"reading":READING,"numbers":NUMBERS,
        "order":ORDER_EVENTS,"skill":SKILL,"speed":SPEED,"final":FINAL,
        "listen":LISTEN,"examples":EXAMPLES}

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


# --- 11A charts ---
ps_rows=[("Active","The boys found a mammoth.","Subject = doer（动作发出者）","#2b8a3e"),
 ("Passive","A mammoth was found (by the boys).","Subject = receiver（动作承受者）","#1971c2"),
 ("Past passive","It had been sold to the store owner.","had been + past participle","#e8590c"),
 ("Future passive","It will be studied by scientists.","will be + past participle","#862e9c")]
rows=""
for i,(name,use,ex,color) in enumerate(ps_rows):
    y=52+i*72
    rows+=f'<rect x="4" y="{y-26}" width="692" height="62" rx="12" fill="{color}" opacity="0.12"/>'
    rows+=f'<text x="16" y="{y}" font-size="17" font-weight="700" fill="{color}">{name}</text>'
    rows+=f'<text x="190" y="{y}" font-size="15" fill="#555">{use}</text>'
    rows+=f'<text x="16" y="{y+24}" font-size="15" fill="#333">{ex}</text>'
TIMELINE=f'''<svg viewBox="0 0 700 345" class="info" role="img" aria-label="Understanding passive sentences chart">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Understanding Passive Sentences — Doer or Receiver?</text>{rows}</svg>'''
SECTION='''<svg viewBox="0 0 700 300" class="info" role="img" aria-label="Mammoth and elephant facts">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Woolly Mammoth vs. Elephant</text>
<text x="16" y="70" font-size="16" fill="#1971c2" font-weight="700">Mammoth hair</text><text x="220" y="70" font-size="15" fill="#333">long and thick</text>
<text x="16" y="120" font-size="16" fill="#e8590c" font-weight="700">Mammoth tusks</text><text x="220" y="120" font-size="15" fill="#333">long and curved</text>
<text x="16" y="170" font-size="16" fill="#862e9c" font-weight="700">Elephant tusks</text><text x="220" y="170" font-size="15" fill="#333">short and straight</text>
<text x="16" y="220" font-size="16" fill="#2b8a3e" font-weight="700">Elephants today</text><text x="220" y="220" font-size="15" fill="#333">about 470,000 living</text>
<text x="16" y="270" font-size="15" fill="#666">Mammoths became extinct about 4,000 years ago</text></svg>'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 11A — The Mammoth's Tale</title>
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
<header>{LOGO}<h1>🦣 The Mammoth's Tale</h1>
<p>Reading Explorer Foundations · Unit 11A · Giants of the Past</p><p>LumiStone 光石语言学苑</p>
<div class="stars">⭐ <span id="starCount">0</span> / 74</div>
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
<div class="card"><b>图片说明</b><p>Lyuba is the best-preserved mammoth mummy in the world.（柳芭是世界上保存最完好的猛犸象木乃伊。）</p><p>Lyuba died when she fell into wet mud near a river. The ground froze and kept her body whole. In 2006, melting caused her body to wash free.（柳芭掉进河边湿泥中死去，地面冻结保存了她的身体；2006 年融化使她的身体被冲出。）</p></div>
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
<h3>🎧 听力挑战：先听音频，再答题</h3><p>点播放听一句课文，音频播完选项才会解锁；答对后点「下一题」。</p><div id="listen"></div>
<h3>🔢 数字侦探：课文里的数字</h3><div id="numbers"></div>
<h3>⏳ 时间排序挑战</h3><p>按时间先后顺序，依次点击四件事。</p><div id="order"></div></section>

<section class="mode" id="m-skill"><h2>技能攻略：Understanding Passive Sentences（理解被动句）</h2>
<div class="card"><p>主动句里主语是<b>动作发出者（doer）</b>；被动句里主语是<b>动作承受者（receiver）</b>，发出者如果出现，通常跟在 <b>by</b> 后面。被动结构：<b>be + 过去分词</b>。读课文时先问：主语是做动作的人，还是被动作影响的人？</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>被动句侦探练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>速读卡：Lyuba Numbers</b><p>Kostia: ten years old · Lyuba: one month old · Found: 40,000 years later</p></div>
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
const KEY='ref11a_stars';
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


/* listening: options locked until audio ends; Next appears after correct */
(function(){{
  const box=document.getElementById('listen');
  let idx=0;
  function render(){{
    box.innerHTML='';
    if(idx>=DATA.listen.length){{
      box.innerHTML='<div class="fb">🎉 听力挑战完成！</div>';play('fb_done');return;}}
    const item=DATA.listen[idx];
    const wrap=document.createElement('div');wrap.className='card';
    const qt=document.createElement('div');qt.className='q';
    qt.textContent='第 '+(idx+1)+' / '+DATA.listen.length+' 题：'+item.q;
    const playBtn=document.createElement('button');playBtn.className='act';
    playBtn.textContent='▶ 播放音频';
    const fb=document.createElement('div');fb.className='fb';
    const opts=shuffle(item.opts);
    window.__posLog.push(opts.findIndex(o=>o.ok));
    const btns=[];
    let unlocked=false,done=false;
    playBtn.onclick=()=>{{
      if(curAudio)curAudio.pause();
      curAudio=new Audio('assets/audio/'+item.audio+'.mp3');
      playBtn.textContent='🔊 播放中…';
      curAudio.onended=()=>{{unlocked=true;playBtn.textContent='▶ 再听一次';
        btns.forEach(b=>b.disabled=false);}};
      curAudio.play().catch(()=>{{unlocked=true;btns.forEach(b=>b.disabled=false);}});
    }};
    wrap.appendChild(qt);wrap.appendChild(playBtn);
    opts.forEach(o=>{{const b=document.createElement('button');b.className='opt';
      b.textContent=o.t;b.disabled=true;
      b.onclick=()=>{{if(!unlocked||done)return;
        if(o.ok){{done=true;b.classList.add('right');fb.textContent='✅ 答对了！';
          play('fb_yes');award('li'+idx);
          const nx=document.createElement('button');nx.className='act';
          nx.textContent=idx===DATA.listen.length-1?'完成':'下一题';
          nx.onclick=()=>{{idx++;render();}};wrap.appendChild(nx);}}
        else{{b.classList.add('wrong');fb.textContent='❌ 再听一次，想一想';play('fb_try');}}}};
      btns.push(b);wrap.appendChild(b);}});
    wrap.appendChild(fb);box.appendChild(wrap);
  }}
  render();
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

with open('/home/hatch/workspace/lumistone-apps/ref/unit11a/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
