#!/usr/bin/env python3
"""Build REF Unit 12A The Robots are Coming! Options shuffled at render.
Passage is a multi-source reconstruction (labelled as such in the app),
not a verbatim textbook reproduction."""
import json, html

# ---------- passage (multi-source reconstruction, A-E) ----------
PARAS = [
 ("A", [
  ("s_a1","In movies such as Star Wars and Transformers, robots can talk, fight, and even think like humans."),
  ("s_a2","Real robots began in a much simpler way."),
  ("s_a3","The first robots did simple jobs in factories."),
  ("s_a4","They could operate machines and build cars, working 24 hours a day, seven days a week."),
  ("s_a5","But they could not walk, talk, or act like people."),
 ]),
 ("B", [
  ("s_b1","New technology has changed what robots can do."),
  ("s_b2","Today, some robots can act more like humans."),
  ("s_b3","For example, ASIMO, a robot from Japan, first appeared in 2000."),
  ("s_b4","ASIMO walks on two legs and can climb stairs, run, and dance."),
  ("s_b5","It can also talk to people and answer simple questions."),
 ]),
 ("C", [
  ("s_c1","Other robots are made to work with people, not just machines."),
  ("s_c2","Social robots can show signs of emotion, like smiling or looking sad."),
  ("s_c3","They do not really feel emotions, but people still enjoy talking with them."),
  ("s_c4","Such robots may one day take care of children or the elderly."),
  ("s_c5","They may also help firefighters, for example by going into dangerous places first."),
  ("s_c6","Still, some people feel uncomfortable when a robot looks almost human."),
 ]),
 ("D", [
  ("s_d1","Engineers are also copying animals."),
  ("s_d2","A snake-bot can move through small spaces, like a real snake."),
  ("s_d3","A frog-bot can jump over rocks and other objects on rough ground."),
  ("s_d4","A sticky-bot can walk up walls."),
  ("s_d5","SpotMini, a robot dog with four legs, can open doors and carry things."),
 ]),
 ("E", [
  ("s_e1","Robots are no longer only in factories and movies."),
  ("s_e2","They are becoming part of our daily lives."),
  ("s_e3","In the future, robots may help with daily work, daily exercise, and even daily events at home."),
  ("s_e4","This is a sign that robots will play a bigger part in our lives."),
  ("s_e5","The robots are coming, and they may soon be working beside us every day."),
 ]),
]

WORDS = {
 "movies":("movie","n. 电影","in movies 在电影里"),
 "robots":("robot","n. 机器人","robots can talk 机器人能说话"),
 "humans":("human","n. 人类","like humans 像人类一样"),
 "simpler":("simple","adj. 简单的","a much simpler way 简单得多的方式"),
 "simple":("simple","adj. 简单的","simple jobs 简单的工作"),
 "factories":("factory","n. 工厂","in factories 在工厂里"),
 "operate":("operate","v. 操作；操控","operate machines 操作机器"),
 "machines":("machine","n. 机器","operate machines 操作机器"),
 "build":("build","v. 建造；制造","build cars 制造汽车"),
 "act":("act","v. 行动；表现","act like people 像人一样行动"),
 "technology":("technology","n. 科技；技术","new technology 新科技"),
 "example":("example","n. 例子","for example 例如"),
 "asimo":("ASIMO","n. 阿西莫（日本本田机器人）","a robot from Japan 来自日本的机器人"),
 "japan":("Japan","n. 日本","a robot from Japan 来自日本的机器人"),
 "appeared":("appear","v. 出现","first appeared in 2000 2000年首次出现"),
 "legs":("leg","n. 腿","walks on two legs 用两条腿走路"),
 "climb":("climb","v. 爬；攀登","climb stairs 爬楼梯"),
 "stairs":("stair","n. 楼梯","climb stairs 爬楼梯"),
 "dance":("dance","v. 跳舞","run, and dance 奔跑和跳舞"),
 "questions":("question","n. 问题","answer simple questions 回答简单问题"),
 "social":("social","adj. 社交的","social robots 社交机器人"),
 "signs":("sign","n. 迹象；标志","signs of emotion 情绪的迹象"),
 "sign":("sign","n. 迹象；标志","a sign that … ……的迹象"),
 "emotion":("emotion","n. 情绪；情感","signs of emotion 情绪的迹象"),
 "emotions":("emotion","n. 情绪；情感","feel emotions 感受情绪"),
 "smiling":("smile","v. 微笑","like smiling 比如微笑"),
 "sad":("sad","adj. 难过的","looking sad 看起来难过"),
 "feel":("feel","v. 感觉；感受","feel emotions 感受情绪；feel uncomfortable 感到不舒服"),
 "enjoy":("enjoy","v. 喜欢；享受","enjoy talking with them 喜欢和它们聊天"),
 "elderly":("elderly","adj./n. 老年的；老年人","the elderly 老年人"),
 "firefighters":("firefighter","n. 消防员","help firefighters 帮助消防员"),
 "dangerous":("dangerous","adj. 危险的","dangerous places 危险的地方"),
 "uncomfortable":("uncomfortable","adj. 不舒服的；不自在的","feel uncomfortable 感到不自在"),
 "engineers":("engineer","n. 工程师","engineers are copying animals 工程师在模仿动物"),
 "copying":("copy","v. 模仿；复制","copying animals 模仿动物"),
 "animals":("animal","n. 动物","copying animals 模仿动物"),
 "snake-bot":("snake-bot","n. 蛇形机器人","like a real snake 像真蛇一样"),
 "spaces":("space","n. 空间；空隙","small spaces 狭小的空间"),
 "frog-bot":("frog-bot","n. 青蛙机器人","jump over rocks 跳过岩石"),
 "jump":("jump","v. 跳","jump over rocks 跳过岩石"),
 "rocks":("rock","n. 岩石；石头","jump over rocks 跳过岩石"),
 "objects":("object","n. 物体；东西","other objects 其他物体"),
 "rough":("rough","adj. 粗糙的；不平的","rough ground 不平的地面"),
 "ground":("ground","n. 地面","on rough ground 在不平的地面上"),
 "sticky-bot":("sticky-bot","n. 黏性机器人（能爬墙）","walk up walls 爬上墙"),
 "walls":("wall","n. 墙","walk up walls 爬上墙"),
 "spotmini":("SpotMini","n. SpotMini 机器狗","a robot dog with four legs 四条腿的机器狗"),
 "doors":("door","n. 门","open doors 开门"),
 "carry":("carry","v. 搬运；携带","carry things 搬东西"),
 "daily":("daily","adj. 每日的；日常的","daily lives 日常生活；daily work 日常工作"),
 "lives":("life","n. 生活","daily lives 日常生活（life 的复数 lives）"),
 "future":("future","n. 未来","in the future 在未来"),
 "exercise":("exercise","n. 锻炼；运动","daily exercise 每日锻炼"),
 "events":("event","n. 事件；活动","daily events 日常活动"),
 "bigger":("big","adj. 大的","a bigger part 更重要的角色"),
 "beside":("beside","prep. 在……旁边","working beside us 在我们身边工作"),
}
EXAMPLES = {
 "act":"Today, some robots can act more like humans.",
 "daily":"Robots are becoming part of our daily lives.",
 "factory":"The first robots did simple jobs in factories.",
 "operate":"They could operate machines and build cars.",
 "rough":"A frog-bot can jump over rocks on rough ground.",
 "sign":"This is a sign that robots will play a bigger part in our lives.",
 "simple":"The first robots did simple jobs in factories.",
 "uncomfortable":"Some people feel uncomfortable when a robot looks almost human.",
 "robot":"ASIMO is a robot from Japan.",
 "technology":"New technology has changed what robots can do.",
 "emotion":"Social robots can show signs of emotion.",
 "elderly":"Such robots may one day take care of the elderly.",
 "firefighter":"Robots may help firefighters in dangerous places.",
 "engineer":"Engineers are also copying animals.",
 "climb":"ASIMO can climb stairs, run, and dance.",
 "jump":"A frog-bot can jump over rocks.",
 "wall":"A sticky-bot can walk up walls.",
 "future":"In the future, robots may help at home.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","the first real robots did simple factory jobs",
   ["ASIMO can climb stairs and dance","social robots can show emotion","a sticky-bot can walk up walls"]),
 q("What does paragraph B mainly tell us?","New technology lets some robots act more like humans",
   ["Robots work 24 hours a day in factories","Engineers are copying animals","Robots will help with daily exercise"]),
 q("Paragraph C is mainly about ___ .","social robots that work with people and show signs of emotion",
   ["movie robots that can think like humans","a robot dog with four legs","robots building cars in factories"]),
 q("Paragraph D is mainly about ___ .","robots that copy animals, like snakes, frogs, and dogs",
   ["robots that feel real emotions","the first robots in factories","robots in Star Wars and Transformers"]),
 q("Paragraph E is mainly about ___ .","robots are becoming part of our daily lives",
   ["ASIMO first appeared in 2000","some people feel uncomfortable with robots","a snake-bot moves through small spaces"]),
]

CARDS = [
 ("act","v. 行动；表现","act like humans 像人类一样行动"),
 ("daily","adj. 每日的；日常的","daily life / work / exercise / events"),
 ("factory","n. 工厂","in factories 在工厂里"),
 ("operate","v. 操作；操控","operate machines 操作机器"),
 ("rough","adj. 粗糙的；不平的","rough ground 不平的地面"),
 ("sign","n. 迹象；标志","signs of emotion 情绪的迹象"),
 ("simple","adj. 简单的","simple jobs 简单的工作"),
 ("uncomfortable","adj. 不舒服的；不自在的","feel uncomfortable 感到不自在"),
 ("robot","n. 机器人","a robot from Japan 来自日本的机器人"),
 ("technology","n. 科技；技术","new technology 新科技"),
 ("emotion","n. 情绪；情感","feel emotions 感受情绪"),
 ("elderly","adj./n. 老年的；老年人","the elderly 老年人"),
 ("firefighter","n. 消防员","help firefighters 帮助消防员"),
 ("engineer","n. 工程师","engineers are copying animals"),
 ("climb","v. 爬；攀登","climb stairs 爬楼梯"),
 ("jump","v. 跳","jump over rocks 跳过岩石"),
 ("wall","n. 墙","walk up walls 爬上墙"),
 ("future","n. 未来","in the future 在未来"),
]

VOCAB1 = [
 q("The first robots did ___ jobs in factories.","simple",["social","rough","daily"]),
 q("Factory robots could ___ machines and build cars.","operate",["climb","copy","carry"]),
 q("Today, some robots can ___ more like humans.","act",["feel","sign","wall"]),
 q("Robots are becoming part of our ___ lives.","daily",["rough","simple","dangerous"]),
 q("A frog-bot can jump over rocks on ___ ground.","rough",["simple","social","daily"]),
 q("Social robots can show ___ of emotion, like smiling.","signs",["stairs","walls","doors"]),
 q("Some people feel ___ when a robot looks almost human.","uncomfortable",["daily","simple","rough"]),
 q("Cars are built in a ___ by robots and workers.","factory",["wall","stair","event"]),
]
VOCAB2 = [
 q("Robots may help with daily ___ at home and in the office. (daily + 搭配)","work",["walls","stairs","rocks"]),
 q("A robot coach could help you with daily ___ every morning. (daily + 搭配)","exercise",["emotion","factory","sign"]),
 q("Robots may even help with daily ___ , like parties and meetings. (daily + 搭配)","events",["legs","doors","machines"]),
 q("The ___ can move through small spaces, like a real snake.","snake-bot",["frog-bot","sticky-bot","SpotMini"]),
 q("The ___ can jump over rocks on rough ground.","frog-bot",["snake-bot","sticky-bot","ASIMO"]),
 q("The ___ can walk up walls.","sticky-bot",["snake-bot","frog-bot","SpotMini"]),
]
MATCH = [
 ("act","to do something; to behave in a certain way"),
 ("factory","a building where things are made by machines"),
 ("operate","to control or use a machine"),
 ("rough","not smooth or flat"),
 ("sign","something that shows what may happen"),
 ("uncomfortable","not feeling relaxed or well"),
]

REBUILD = [
 (["The first robots","did simple jobs","in factories."],"did simple jobs：做简单的工作"),
 (["Today, some robots","can act","more like humans."],"act like：像……一样行动"),
 (["Social robots can show","signs of emotion,","like smiling or looking sad."],"signs of emotion：情绪的迹象；like 举例"),
 (["A frog-bot can jump","over rocks and other objects","on rough ground."],"jump over：跳过；rough ground 不平的地面"),
 (["They are becoming","part of","our daily lives."],"become part of：成为……的一部分"),
 (["The robots are coming,","and they may soon be working","beside us every day."],"may soon be working：不久可能就在……工作"),
]

READING = [
 q("In movies such as Star Wars, what can robots do?","Talk, fight, and even think like humans",
   ["Only build cars","Only climb stairs","Show signs of emotion"]),
 q("What did the first real robots do?","Simple jobs in factories",
   ["They danced and talked","They took care of the elderly","They walked up walls"]),
 q("What could factory robots do?","Operate machines and build cars",
   ["Answer simple questions","Feel emotions","Jump over rocks"]),
 q("Where is ASIMO from?","Japan",["China","America","England"]),
 q("What can ASIMO do?","Climb stairs, run, and dance",
   ["Walk up walls","Move like a snake","Open doors with four legs"]),
 q("Do social robots really feel emotions?","No, they only show signs of emotion",
   ["Yes, they feel happy and sad","Yes, but only when they smile","The passage does not say"]),
 q("Who may social robots take care of one day?","Children or the elderly",
   ["Firefighters only","Engineers only","Movie actors"]),
 q("How does a snake-bot move?","Through small spaces, like a real snake",
   ["It jumps over rocks","It walks up walls","It walks on two legs"]),
 q("What can SpotMini do?","Open doors and carry things",
   ["Answer simple questions","Show signs of emotion","Build cars in a factory"]),
 q("Why do some people feel uncomfortable?","A robot looks almost human",
   ["Robots work at night","Robots are too simple","Robots live in factories"]),
]
NUMBERS = [
 q("24 hours — What does this number tell us?","Factory robots could work all day",
   ["ASIMO dances for a day","Social robots smile all day","SpotMini carries things all day"]),
 q("Seven days — What is true?","Factory robots could work every day of the week",
   ["ASIMO appeared seven times","Robots help with seven events","A frog-bot jumps seven times"]),
 q("2000 — What happened in this year?","ASIMO first appeared",
   ["The first factory robot was built","SpotMini opened a door","Robots became part of daily life"]),
 q("Two legs — Which robot walks this way?","ASIMO",["SpotMini","A snake-bot","A sticky-bot"]),
 q("Four legs — Which robot has this many legs?","SpotMini, the robot dog",
   ["ASIMO","A frog-bot","A social robot"]),
]
ORDER_EVENTS = [
 "The first robots do simple jobs in factories",
 "ASIMO first appears (2000) and acts more like a human",
 "Social robots show signs of emotion and work with people",
 "Engineers copy animals: snake-bot, frog-bot, sticky-bot, SpotMini",
 "Robots become part of our daily lives",
]

SKILL = [
 q("Which words tell you an example is coming?","such as / for example / like",
   ["but / still / only","first / today / future","can / may / will"]),
 q("“In movies such as Star Wars and Transformers…” — Star Wars is an example of ___ .","a movie with robots",
   ["a factory","a social robot","new technology"]),
 q("“For example, ASIMO…” — ASIMO is an example of ___ .","a robot that acts more like a human",
   ["a factory robot","a robot that copies an animal","a movie robot"]),
 q("“signs of emotion, like smiling or looking sad” — smiling is an example of ___ .","a sign of emotion",
   ["a daily event","a simple job","rough ground"]),
 q("“move through small spaces, like a real snake” — the words “like a real snake” help you ___ .","picture how the snake-bot moves",
   ["know when it was built","know who made it","count its legs"]),
 q("Why do writers give examples?","To make an idea clear and easy to picture",
   ["To make the passage longer only","To hide the main idea","To replace all the facts"]),
]
SPEED = [
 q("ASIMO first appeared in ___ .","2000",["2020","1990","2045"]),
 q("SpotMini has ___ legs.","four",["two","six","no"]),
 q("A sticky-bot can ___ .","walk up walls",["jump over rocks","answer questions","build cars"]),
]

# Listening: audio sentence -> question (stem/options do not leak the answer;
# options stay locked until the audio finishes, Next appears after answering)
LISTEN = [
 {"audio":"s_b4","q":"What can this robot do?",
  "opts":[{"t":"Climb stairs, run, and dance.","ok":1},{"t":"Walk up walls."},{"t":"Jump over rocks."},{"t":"Open doors and carry things."}]},
 {"audio":"s_c2","q":"What can these robots show?",
  "opts":[{"t":"Signs of emotion.","ok":1},{"t":"Simple factory jobs."},{"t":"Daily exercise."},{"t":"Rough ground."}]},
 {"audio":"s_d3","q":"What can this robot jump over?",
  "opts":[{"t":"Rocks and other objects.","ok":1},{"t":"Stairs and doors."},{"t":"Walls and cars."},{"t":"Children and the elderly."}]},
 {"audio":"s_a4","q":"How long could these robots work?",
  "opts":[{"t":"24 hours a day, seven days a week.","ok":1},{"t":"Only in the morning."},{"t":"Two hours a day."},{"t":"Only on weekends."}]},
 {"audio":"s_e3","q":"What may robots help with in the future?",
  "opts":[{"t":"Daily work, exercise, and events.","ok":1},{"t":"Movies and factories only."},{"t":"Stairs and walls."},{"t":"Signs and emotions."}]},
]

TIERS = [
 ("必须掌握（目标词）","act · daily · factory · operate · rough · sign · simple · uncomfortable"),
 ("中考高频","technology · future · emotion · social · dangerous · engineer · climb · carry · beside · space"),
 ("先认识，不强求","ASIMO · SpotMini · snake-bot · frog-bot · sticky-bot · elderly · firefighter"),
]
PATTERNS = [
 ("such as Star Wars and Transformers","such as + 例子：例如……（举例信号词）"),
 ("For example, ASIMO …","for example：例如（举例信号词）"),
 ("like smiling or looking sad","like + 例子：比如……"),
 ("act like humans / act more like humans","act like：像……一样行动"),
 ("daily work / daily exercise / daily events / daily life","daily 的固定搭配：日常工作/锻炼/活动/生活"),
 ("take care of children or the elderly","take care of：照顾……；the elderly 老年人"),
 ("feel uncomfortable","feel + 形容词：感到……"),
 ("no longer only in factories","no longer：不再……"),
 ("play a bigger part in our lives","play a part in：在……中起作用"),
 ("may one day take care of …","may + 动词原形：将来可能……"),
]
FINAL = [
 q("The first robots did simple jobs in ___ .","factories",["movies","walls","events"]),
 q("They could ___ machines and build cars.","operate",["climb","copy","smile"]),
 q("Some robots can ___ more like humans.","act",["feel","sign","carry"]),
 q("ASIMO is a robot from ___ .","Japan",["China","America","England"]),
 q("Social robots can show signs of ___ .","emotion",["exercise","technology","ground"]),
 q("Such robots may take care of children or the ___ .","elderly",["engineers","firefighters","actors"]),
 q("Some people feel ___ when a robot looks almost human.","uncomfortable",["daily","simple","rough"]),
 q("A frog-bot can jump over rocks on ___ ground.","rough",["simple","social","daily"]),
 q("A sticky-bot can walk up ___ .","walls",["stairs","doors","rocks"]),
 q("Robots are becoming part of our ___ lives.","daily",["rough","simple","dangerous"]),
 q("“Such as” and “for example” tell you ___ .","an example is coming",
   ["a time is coming","a question is coming","the passage is ending"]),
 q("This is a ___ that robots will play a bigger part in our lives.","sign",["wall","leg","factory"]),
]

DATA = {"mainIdea":MAIN_IDEA,"cards":CARDS,"vocab1":VOCAB1,"vocab2":VOCAB2,
        "match":MATCH,"rebuild":REBUILD,"reading":READING,"numbers":NUMBERS,
        "order":ORDER_EVENTS,"skill":SKILL,"speed":SPEED,"final":FINAL,
        "listen":LISTEN,"examples":EXAMPLES}
TOTAL_STARS = (len(MAIN_IDEA)+len(VOCAB1)+len(VOCAB2)+len(MATCH)+len(REBUILD)
               +len(READING)+len(NUMBERS)+3+len(SKILL)+len(SPEED)+len(FINAL)+len(LISTEN))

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



# --- 12A visuals: Identifying Examples signal-word map + robot chart ---
TIMELINE='''<svg viewBox="0 0 700 330" class="info" role="img" aria-label="Identifying examples signal words">
<text x="4" y="22" font-size="17" font-weight="700" fill="#4a2c14">Identifying Examples — 举例信号词地图</text>
<rect x="4" y="40" width="692" height="62" rx="12" fill="#1971c2" opacity="0.12"/>
<text x="14" y="66" font-size="16" font-weight="700" fill="#1971c2">such as</text>
<text x="14" y="90" font-size="15" fill="#333">movies such as Star Wars and Transformers</text>
<rect x="4" y="112" width="692" height="62" rx="12" fill="#2b8a3e" opacity="0.12"/>
<text x="14" y="138" font-size="16" font-weight="700" fill="#2b8a3e">for example</text>
<text x="14" y="162" font-size="15" fill="#333">For example, ASIMO can climb stairs, run, and dance.</text>
<rect x="4" y="184" width="692" height="62" rx="12" fill="#e8590c" opacity="0.12"/>
<text x="14" y="210" font-size="16" font-weight="700" fill="#e8590c">like</text>
<text x="14" y="234" font-size="15" fill="#333">signs of emotion, like smiling or looking sad</text>
<rect x="4" y="256" width="692" height="62" rx="12" fill="#862e9c" opacity="0.12"/>
<text x="14" y="282" font-size="16" font-weight="700" fill="#862e9c">such + noun</text>
<text x="14" y="306" font-size="15" fill="#333">Such robots may take care of children or the elderly.</text></svg>'''
SECTION='''<svg viewBox="0 0 700 320" class="info" role="img" aria-label="Robots at a glance chart">
<text x="4" y="22" font-size="17" font-weight="700" fill="#4a2c14">Robots at a Glance — 谁能做什么？</text>
<rect x="4" y="40" width="692" height="56" rx="12" fill="#1971c2" opacity="0.12"/>
<text x="14" y="64" font-size="16" font-weight="700" fill="#1971c2">Factory robots</text>
<text x="14" y="86" font-size="15" fill="#333">operate machines, build cars, work 24 hours a day</text>
<rect x="4" y="106" width="692" height="56" rx="12" fill="#2b8a3e" opacity="0.12"/>
<text x="14" y="130" font-size="16" font-weight="700" fill="#2b8a3e">ASIMO (Japan, 2000)</text>
<text x="14" y="152" font-size="15" fill="#333">two legs: climb stairs, run, dance, talk</text>
<rect x="4" y="172" width="692" height="56" rx="12" fill="#e8590c" opacity="0.12"/>
<text x="14" y="196" font-size="16" font-weight="700" fill="#e8590c">Social robots</text>
<text x="14" y="218" font-size="15" fill="#333">show signs of emotion; may care for children / elderly</text>
<rect x="4" y="238" width="692" height="70" rx="12" fill="#862e9c" opacity="0.12"/>
<text x="14" y="262" font-size="16" font-weight="700" fill="#862e9c">Animal robots</text>
<text x="14" y="286" font-size="15" fill="#333">snake-bot: small spaces · frog-bot: jump · sticky-bot: walls</text>
<text x="14" y="306" font-size="15" fill="#333">SpotMini: four legs, open doors, carry things</text></svg>'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 12A — The Robots are Coming!</title>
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

/* ===== Bright redesign (style only) ===== */
body{{ background:
    radial-gradient(420px 300px at 110% -60px, rgba(255,201,60,.55), rgba(255,201,60,0) 70%),
    radial-gradient(380px 280px at -80px 320px, rgba(78,168,255,.35), rgba(78,168,255,0) 70%),
    radial-gradient(360px 260px at 115% 720px, rgba(255,107,107,.28), rgba(255,107,107,0) 70%),
    linear-gradient(180deg,#FFF3D6 0%,#FFF9EE 45%,#FFF6E3 100%); color:#12315E; }}
header h1{{color:#0B2A5B; font-weight:900;}}
nav{{background:rgba(255,249,238,.96); box-shadow:0 4px 0 rgba(255,201,60,.45), 0 10px 22px rgba(18,49,94,.12);}}
nav button{{border-color:#FFC93C; background:#FFFDF7; color:#12315E; font-weight:700;}}
nav button.on{{background:linear-gradient(180deg,#FFC93C,#FFB703); color:#0B2A5B;}}
.card,.para,.food{{border:3px solid #FFE1A8; box-shadow:0 6px 0 rgba(255,201,60,.45), 0 14px 28px rgba(18,49,94,.12);}}
.para:nth-of-type(even){{border-color:#BDEBFF; box-shadow:0 6px 0 rgba(78,168,255,.4), 0 14px 28px rgba(18,49,94,.12);}}
.wcard{{border:3px solid #FFD9E8; box-shadow:0 5px 0 rgba(255,107,107,.35);}}
.wcard .pos,.wcard .fam,.wcard .ex,.hint{{color:#4A6390;}}
.opt{{border-color:#FFC93C; background:#FFFDF7; color:#12315E;}}
.chip{{background:#D6EBFF; border-color:#4EA8FF; color:#0B2A5B; font-weight:700;}}
.built{{border-color:#FFC93C; background:#FFF9EE;}}
.speak,.play-para{{box-shadow:0 4px 0 rgba(18,49,94,.35);}}
footer,.built-by,.final{{color:#4A6390;}}
</style><noscript><style>#diag{{display:none}}section.mode{{display:block}}</style></noscript></head><body>
<header>{LOGO}<h1>🤖 The Robots are Coming!</h1>
<p>Reading Explorer Foundations · Unit 12A · Technology</p><p>LumiStone 光石语言学苑</p>
<div class="stars">⭐ <span id="starCount">0</span> / {TOTAL_STARS}</div>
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
<div class="card"><b>读前想一想</b><p>电影里的机器人能说话、能思考；真实世界的机器人呢？本课从工厂机器人讲到会爬楼梯的 ASIMO、社交机器人和模仿动物的机器人。</p><p class="fam">注：课文为多源重构版（按课本事实重写），非逐字原文；生词、句型与事实与课本一致。</p></div>
{paras_html}</section>

<section class="mode" id="m-vocab"><h2>词汇工坊</h2><h3>生词卡片</h3>
<div class="wordgrid">{cards_html}</div>
<div class="card"><b>词汇策略：daily 的固定搭配（collocations with daily）</b><p>daily life 日常生活 · daily work 日常工作 · daily exercise 每日锻炼 · daily events 日常活动</p><p class="fam">daily 是形容词，后面常跟名词：daily + 名词 = 每日的……。记住整块搭配，比单记 daily 更管用。</p></div>
<h3>练习 1：选词填空</h3><div id="vocab1"></div>
<h3>练习 2：词库填空</h3><div id="vocab2"></div>
<h3>练习 3：配对（词 ↔ 英文解释）</h3><p>先点左边的词，再点右边的解释。</p><div id="match"></div>
</section>

<section class="mode" id="m-rebuild"><h2>拆句训练</h2>
<p>点语块，按正确顺序拼成课文原句。</p><div id="rebuild"></div></section>

<section class="mode" id="m-comp"><h2>阅读理解</h2><div id="reading"></div>
<h3>🎧 听力挑战：先听音频，再答题</h3><p>点播放听一句课文，音频播完选项才会解锁；答对后点「下一题」。</p><div id="listen"></div>
<h3>🔢 数字侦探：课文里的数字</h3><div id="numbers"></div>
<h3>⏳ 时间排序挑战</h3><p>按时间先后顺序，依次点击五件事。</p><div id="order"></div></section>

<section class="mode" id="m-skill"><h2>技能攻略：Identifying Examples（识别例子）</h2>
<div class="card"><p>作者讲一个大观点时，常常举<b>例子（examples）</b>让你一下子看懂。例子前面常有<b>信号词</b>：<b>such as</b>、<b>for example</b>、<b>like</b>。读的时候圈出信号词，再问自己：这个例子在说明哪个观点？</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>例子侦探练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>速读卡：Robot Facts</b><p>ASIMO: Japan, 2000, two legs · SpotMini: four legs · sticky-bot: walks up walls</p></div>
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
const KEY='ref12a_stars';
let _saved=JSON.parse(localStorage.getItem(KEY)||'[]');
let stars=new Set(Array.isArray(_saved)?_saved:(_saved.ids||[]));
function award(id){{if(!stars.has(id)){{stars.add(id);localStorage.setItem(KEY,JSON.stringify({{count:stars.size,ids:[...stars]}}));document.getElementById('starCount').textContent=stars.size;}}}}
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
</script><script src="../../shared/lumi-account.js"></script><script>if(window.LumiAccount)LumiAccount.watchUnit("ref-unit12a");</script></body></html>'''

with open('/home/hatch/workspace/lumistone-apps/ref/unit12a/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
