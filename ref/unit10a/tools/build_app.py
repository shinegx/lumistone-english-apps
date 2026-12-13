#!/usr/bin/env python3
"""Build REF Unit 10A Wild Weather. Options shuffled at render."""
import json, html

# ---------- passage (display text, fingerprint-verified vs source_notes) ----------
PARAS = [
 ("A", [
  ("s_a1","In late June 2018, the weather forecast for western Japan predicted heavy rain, but no one was prepared for what was to come."),
  ("s_a2","By mid-July, large areas were flooded."),
  ("s_a3","Some areas received over 100 centimeters of rain."),
  ("s_a4","Cars and trucks floated down the streets."),
  ("s_a5","Whole buildings were washed away."),
  ("s_a6","At least 225 people died, and millions had to leave their homes."),
 ]),
 ("B", [
  ("s_b1","The weather is changing."),
  ("s_b2","Over the last few years, heavy rains have caused floods in many parts of the world."),
  ("s_b3","There have been droughts in Brazil and Australia."),
  ("s_b4","Heat waves in Europe have killed thousands."),
  ("s_b5","There have been more hurricanes and tornadoes, and they have struck with more power than ever before."),
  ("s_b6","In 2017 alone, the financial cost from weather events around the world was 340 billion dollars."),
 ]),
 ("C", [
  ("s_c1","As more wild weather events happen, people are asking questions:"),
  ("s_c2","What is happening with the weather?"),
  ("s_c3","And why?"),
  ("s_c4","Is this natural, or are we to blame?"),
 ]),
 ("D", [
  ("s_d1","The answer seems to be: a little of both."),
  ("s_d2","Wild weather is natural."),
  ("s_d3","But most scientists agree human activity has made the Earth warmer."),
  ("s_d4","This global warming makes heat waves more likely."),
  ("s_d5","The higher temperatures also cause more water to enter the air."),
  ("s_d6","This causes heavier and more frequent rain."),
  ("s_d7","Many scientists also believe global warming makes hurricanes and other storms stronger."),
 ]),
 ("E", [
  ("s_e1","This means we're likely to see more wild weather."),
  ("s_e2","“[But] we don't have to just stand there and take it,” says scientist Michael Oppenheimer."),
  ("s_e3","He and other experts say we need to stop the Earth from getting warmer."),
  ("s_e4","We also need to be prepared, to do things that will help save lives."),
 ]),
]

WORDS = {
 "forecast":("forecast","n./v. 预报","fore- 在前 + cast 投掷"),
 "predicted":("predict","v. 预测","prediction n. 预测"),
 "prepared":("prepared","adj. 有准备的","be prepared for 为……做准备"),
 "flooded":("flood","v. 淹没；n. 洪水","floods 洪水（复数）"),
 "received":("receive","v. 收到；遭受",""),
 "centimeters":("centimeter","n. 厘米","100 centimeters = 1 metre"),
 "floated":("float","v. 漂浮","反义词 sink 下沉"),
 "trucks":("truck","n. 卡车",""),
 "whole":("whole","adj. 整个的","whole buildings 整栋建筑"),
 "least":("at least","至少","at least 225 至少225"),
 "millions":("million","n. 百万","millions of 数以百万计的"),
 "changing":("change","v. 改变；变化","weather is changing 天气正在变化"),
 "caused":("cause","v. 导致；引起","cause floods 引发洪水"),
 "floods":("flood","n. 洪水",""),
 "droughts":("drought","n. 干旱","反义词 flood 洪水"),
 "heat":("heat","n. 热","heat wave 热浪"),
 "waves":("wave","n. 浪；波","heat waves 热浪"),
 "killed":("kill","v. 杀死；使丧生",""),
 "thousands":("thousand","n. 千","thousands of 数以千计的"),
 "hurricanes":("hurricane","n. 飓风",""),
 "tornadoes":("tornado","n. 龙卷风",""),
 "struck":("strike","v. 袭击；打击","strike–struck–struck"),
 "power":("power","n. 力量；威力","powerful adj. 强大的"),
 "financial":("financial","adj. 财政的；金钱上的","finance n. 财政"),
 "cost":("cost","n. 成本；代价","financial cost 经济损失"),
 "events":("event","n. 事件","weather events 天气事件"),
 "billion":("billion","n. 十亿","340 billion 3400亿"),
 "wild":("wild","adj. 狂野的；极端的","wild weather 极端天气"),
 "natural":("natural","adj. 自然的","nature n. 自然"),
 "blame":("blame","v. 责备；归咎于","be to blame 应受责备"),
 "scientists":("scientist","n. 科学家","science n. 科学"),
 "agree":("agree","v. 同意","agree with sb. 同意某人"),
 "activity":("activity","n. 活动","human activity 人类活动"),
 "global":("global","adj. 全球的","global warming 全球变暖"),
 "warming":("warming","n. 变暖","warm adj. 温暖的"),
 "likely":("likely","adj. 很可能的","be likely to do 很可能做"),
 "temperatures":("temperature","n. 温度；气温","higher temperatures 更高的气温"),
 "enter":("enter","v. 进入","enter the air 进入空气中"),
 "heavier":("heavy","adj. 更重的；更大的（雨）","heavy rain 大雨"),
 "frequent":("frequent","adj. 频繁的","frequently adv. 频繁地"),
 "believe":("believe","v. 相信；认为",""),
 "stronger":("strong","adj. 更强的","strong–stronger–strongest"),
 "experts":("expert","n. 专家",""),
 "large":("large","adj. 大的","large areas 大片地区"),
}
EXAMPLES = {
 "forecast":"The forecast says it will rain tomorrow.",
 "blame":"Don't blame me for the bad weather.",
 "financial":"The financial cost was very high.",
 "float":"Wood can float on water.",
 "large":"Large areas were flooded.",
 "power":"The storm struck with great power.",
 "temperature":"The temperature is higher today.",
 "flood":"The flood covered the streets.",
 "drought":"The drought lasted for months.",
 "hurricane":"The hurricane hit Florida in 2017.",
 "tornado":"A tornado can destroy houses.",
 "global":"Global warming is a serious problem.",
 "likely":"We are likely to see more rain.",
 "frequent":"Rain is more frequent now.",
 "natural":"Wild weather is natural.",
 "expert":"Experts say we must be prepared.",
 "predict":"Scientists predict heavier rain.",
 "prepare":"We need to be prepared.","at least":"At least 225 people died.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","a deadly flood in western Japan in 2018",
   ["how scientists predict the weather","why Japan has four seasons","a heat wave in Europe"]),
 q("What does paragraph B mainly tell us?","Wild weather events are happening in many parts of the world",
   ["Japan received over 100 centimeters of rain","Scientists agree about global warming","We need to be prepared"]),
 q("Paragraph C is mainly about ___ .","the questions people are asking about the weather",
   ["the cost of weather events","how hurricanes form","the life of a scientist"]),
 q("What is the main idea of paragraph D?","Global warming is making wild weather worse",
   ["Wild weather is only natural","Rain is good for farms","Temperatures never change"]),
 q("Paragraph E tells us that we should ___ .","stop the Earth from getting warmer and be prepared",
   ["just stand there and take it","move to another country","stop watching the weather forecast"]),
]

CARDS = [
 ("forecast","n./v. 预报","fore- + cast"),("blame","v. 责备；归咎于","be to blame"),
 ("financial","adj. 财政的；金钱上的","finance 财政"),("float","v. 漂浮","反义词 sink"),
 ("large","adj. 大的","large areas 大片地区"),("power","n. 力量；威力","powerful 强大的"),
 ("temperature","n. 温度；气温","higher temperatures"),("at least","至少","at least 225"),
 ("flood","n./v. 洪水；淹没",""),("drought","n. 干旱","反义词 flood"),
 ("hurricane","n. 飓风",""),("tornado","n. 龙卷风",""),
 ("global","adj. 全球的","global warming 全球变暖"),("likely","adj. 很可能的","be likely to do"),
 ("frequent","adj. 频繁的","frequently 频繁地"),("natural","adj. 自然的","nature 自然"),
 ("expert","n. 专家",""),("predict","v. 预测","prediction 预测"),
]

VOCAB1 = [
 q("The weather ___ says it will rain tomorrow.","forecast",["blame","power","temperature"]),
 q("Don't ___ me for the bad weather. It is not my fault.","blame",["float","forecast","predict"]),
 q("Wood can ___ on water, but a stone cannot.","float",["blame","forecast","strike"]),
 q("The ___ cost of the flood was billions of dollars.","financial",["natural","frequent","large"]),
 q("The storm struck the coast with great ___ .","power",["temperature","forecast","blame"]),
 q("The ___ today is 35 degrees. It is very hot.","temperature",["power","flood","drought"]),
 q("___ areas of the city were under water.","Large",["Frequent","Natural","Financial"]),
 q("___ 225 people died in the flood. The number may be higher.","At least",["At last","At first","At once"]),
]
VOCAB2 = [
 q("Heavy rain caused a ___ in the town.","flood",["drought","forecast","temperature"]),
 q("There was no rain for months. It was a long ___ .","drought",["flood","hurricane","wave"]),
 q("A ___ hit Florida with strong winds and heavy rain.","hurricane",["drought","forecast","expert"]),
 q("___ warming makes heat waves more likely.","Global",["Natural","Frequent","Financial"]),
 q("We are ___ to see more wild weather in the future.","likely",["natural","large","financial"]),
 q("Rain is heavier and more ___ than before.","frequent",["natural","large","global"]),
]
MATCH = [
 ("forecast","a report that says what the weather will be like"),
 ("blame","to say someone caused something bad"),
 ("float","to stay on top of water"),
 ("power","strength or force"),
 ("temperature","how hot or cold something is"),
 ("financial","about money"),
]

REBUILD = [
 (["Cars and trucks","floated","down the streets."],"float 漂浮"),
 (["At least 225 people died,","and millions had to","leave their homes."],"at least 至少；have to 不得不"),
 (["Heavy rains","have caused floods","in many parts of the world."],"现在完成时 have caused：已经造成"),
 (["They have struck","with more power","than ever before."],"than ever before：比以往任何时候都……"),
 (["This global warming","makes heat waves","more likely."],"make + 宾语 + 形容词：使……更可能"),
 (["The higher temperatures","also cause more water","to enter the air."],"cause sb./sth. to do：导致……做"),
 (["We also need to be prepared,","to do things","that will help save lives."],"be prepared：做好准备"),
]

READING = [
 q("When did the flood in western Japan happen?","In July 2018",["In June 2017","In July 2017","In June 2019"]),
 q("How much rain did some areas of Japan receive?","Over 100 centimeters",["Over 10 centimeters","About 225 centimeters","340 centimeters"]),
 q("At least how many people died in the Japan flood?","225",["100","340","1,000"]),
 q("Which two countries had droughts?","Brazil and Australia",["Japan and Europe","Brazil and Japan","Australia and Europe"]),
 q("Where have heat waves killed thousands?","In Europe",["In Brazil","In Japan","In Australia"]),
 q("What was the financial cost of weather events in 2017?","340 billion dollars",["225 billion dollars","100 billion dollars","340 million dollars"]),
 q("What do most scientists agree on?","Human activity has made the Earth warmer",
   ["Wild weather is only natural","The Earth is getting colder","Humans cannot change the weather"]),
 q("Why does more water enter the air?","Because temperatures are higher",
   ["Because there are more hurricanes","Because people use more water","Because the sea is smaller"]),
 q("What does global warming do to rain?","It makes rain heavier and more frequent",
   ["It stops rain completely","It makes rain lighter","It only rains in Japan"]),
 q("Who said we don't have to just stand there and take it?","Michael Oppenheimer",
   ["A weather forecaster in Japan","A farmer in Brazil","An expert in Europe"]),
]
NUMBERS = [
 q("2018 — What happened in western Japan in this year?","A flood killed at least 225 people",
   ["A drought killed thousands","A hurricane hit Florida","The weather cost 340 billion dollars"]),
 q("100 — What does this number tell us?","Some areas received over 100 centimeters of rain",
   ["100 people died in the flood","The temperature was 100 degrees","100 buildings were washed away"]),
 q("225 — What does this number mean?","At least 225 people died in the flood",
   ["225 buildings were flooded","Rain fell for 225 days","225 trucks floated away"]),
 q("2017 — What is true about this year?","Weather events cost 340 billion dollars",
   ["Japan had its worst flood","Europe had no heat waves","Scientists stopped global warming"]),
 q("340 billion — What does this number describe?","The financial cost of weather events in 2017",
   ["The number of people who left home","The amount of rain in Japan","The cost of one hurricane"]),
]
ORDER_EVENTS = [
 "The forecast predicted heavy rain in western Japan (late June 2018)",
 "Large areas of Japan were flooded (mid-July 2018)",
 "Millions of people had to leave their homes",
 "Experts say: stop the warming and be prepared",
]

SKILL = [
 q("“The weather is changing.” Which tense is this?","Present continuous — a changing situation",
   ["Simple past — a finished event","Simple present — a fact","Present perfect — a recent event"]),
 q("“Cars and trucks floated down the streets.” Which tense is this?","Simple past — a finished past event",
   ["Present continuous — a changing situation","Simple present — a fact","Present perfect — a recent event"]),
 q("“Heavy rains have caused floods.” Which tense is this?","Present perfect — recent events with results now",
   ["Simple past — one finished event","Present continuous — happening now","Simple present — a general fact"]),
 q("“Wild weather is natural.” Which tense is this?","Simple present — a fact",
   ["Present continuous — a changing situation","Simple past — a finished event","Present perfect — a recent event"]),
 q("“People are asking questions.” What does the tense show?","A situation that is changing / happening around now",
   ["A finished event in 2018","A fact that is always true","An event that will never happen"]),
]
SPEED = [
 q("How much rain fell in some areas of Japan?","Over 100 centimeters",["Over 10 centimeters","225 centimeters","340 centimeters"]),
 q("How many people died, at least?","225",["100","340","1,000"]),
 q("What did weather events cost in 2017?","340 billion dollars",["225 billion dollars","100 billion dollars","34 billion dollars"]),
]

TIERS = [
 ("必须掌握（目标词）","forecast · blame · financial · float · large · power · temperature · at least"),
 ("中考高频","cause · natural · likely · frequent · global · expert · predict · prepare"),
 ("先认识，不强求","flood · drought · hurricane · tornado · centimeter · billion"),
]
PATTERNS = [
 ("have caused / have been / have struck","现在完成时：过去发生、与现在有关（近年来一直如此）"),
 ("is changing / are asking","现在进行时：正在变化的情况"),
 ("floated / died / was","一般过去时：2018 年已结束的事件"),
 ("makes heat waves more likely","make + 宾语 + 形容词比较级：使……更可能"),
 ("cause more water to enter the air","cause + 宾语 + to do：导致……"),
 ("more power than ever before","than ever before：比以往任何时候都……"),
 ("are we to blame?","be to blame：应受责备（主动表被动）"),
 ("be likely to see","be likely to do：很可能做某事"),
]
FINAL = [
 q("The weather ___ predicted heavy rain.","forecast",["blame","power","temperature"]),
 q("Cars and trucks ___ down the streets.","floated",["blamed","predicted","struck"]),
 q("___ 225 people died in the flood.","At least",["At last","At first","At once"]),
 q("There have been ___ in Brazil and Australia.","droughts",["floods","hurricanes","heat waves"]),
 q("Heat waves in Europe have killed ___ .","thousands",["millions of dollars","100 centimeters","experts"]),
 q("The ___ cost in 2017 was 340 billion dollars.","financial",["natural","frequent","global"]),
 q("Is this natural, or are we to ___ ?","blame",["float","forecast","predict"]),
 q("Human activity has made the Earth ___ .","warmer",["colder","smaller","quieter"]),
 q("Higher ___ cause more water to enter the air.","temperatures",["forecasts","droughts","experts"]),
 q("Rain is heavier and more ___ now.","frequent",["natural","financial","large"]),
 q("We're ___ to see more wild weather.","likely",["natural","global","financial"]),
 q("“The weather is changing” uses the present continuous to show ___ .","a changing situation",
   ["a finished past event","a general fact","a future plan"]),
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
HEADINGS={"B":"Changing Weather","C":"Warmer and Wetter"}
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

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 10A — Wild Weather</title>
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
<header>{LOGO}<h1>🌩️ Wild Weather</h1>
<p>Reading Explorer Foundations · Unit 10A · Forces of Nature</p><p>LumiStone 光石语言学苑</p>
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
<div class="card"><b>图片说明</b><p>Areas along the Kamo River in Kyoto, Japan, were affected by heavy flooding in July 2018.（2018年7月，日本京都鸭川沿岸地区遭受严重洪水。）</p><p>Lightning can heat the air around it to five times the temperature of the sun.（闪电能把周围空气加热到太阳表面温度的五倍。）</p></div>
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

<section class="mode" id="m-skill"><h2>技能攻略：Understanding Tenses（理解时态）</h2>
<div class="card"><p>时态告诉你事件的<b>时间状态</b>：一般现在时讲<b>事实</b>，现在进行时讲<b>正在变化</b>，一般过去时讲<b>已结束的事件</b>，现在完成时讲<b>近期发生、与现在有关</b>。读课文时圈出动词，时态就帮你理清时间线。</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>时态侦探练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>速读卡：Japan Flood 2018</b><p>Rain: over 100 centimeters · Died: at least 225 · 2017 cost: 340 billion dollars</p></div>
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
const KEY='ref10a_stars';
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

with open('/home/hatch/workspace/lumistone-apps/ref/unit10a/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
