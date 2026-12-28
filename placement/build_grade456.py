# -*- coding: utf-8 -*-
"""由一年级已通过样品模板生成四/五/六年级入学测试（降一级版）。用法: python3 build_grade456.py 4|5|6
Lucian 2026-12-27 定：四年级按SM2课文水平、五年级按SM3、六年级按SM4出题；
仅限课文内容不加扩展、全程鼓励、听力短句慢速。1-3年级不动。"""
import os, sys, json, re, shutil
G = sys.argv[1]
BASE = os.path.expanduser("~/workspace/lumistone-apps/placement")
tpl = open(os.path.join(BASE, "grade1/index.html"), encoding="utf-8").read()

def L(audio, en, answer, opts): return dict(sec="listen", type="hear-qa", audio=audio, en=en, cn="慢慢听，选出正确答案。听不清可以再点一次喇叭", answer=answer, opts=[[o] for o in opts])
def V(word, answer, opts): return dict(sec="vocab", type="vocab", word=word, en="Choose the best word.", cn="慢慢想，选出最合适的词", answer=answer, opts=[[o] for o in opts])
def R(passage, en, answer, opts): return dict(sec="read", type="passage", passage=passage, en=en, cn="慢慢读，回答问题", answer=answer, opts=[[o] for o in opts])
def WS(cn, keys, minw): return dict(sec="write", type="write-sentence", cn=cn, keys=keys, minWords=minw)
def SW(cn, topic, keys, fillmin): return dict(sec="write", type="write-sandwich", cn=cn, topic=topic, keys=keys, fillMin=fillmin)
def SP(audio, word): return dict(sec="speak", type="speak", audio=audio, word=word)
def ST(audio, word): return dict(sec="speak", type="speak", audio=audio, word=word, topic=1)

DATA = {
"4": dict(title="四年级", level="按 Super Minds 2-3 之间、偏 Super Minds 2 的过渡水平测评",
 cards=[("第一部分","👂 听力 Listening","听短句，回答问题（7题）"),
        ("第二部分","📚 词汇语法 Vocabulary & Grammar","课文里的词和句型（7题）"),
        ("第三部分","📖 阅读 Reading","读两篇小短文（7题）"),
        ("第四部分","✏️ 写作 Writing","重点词连句子，再写三明治小短文（5题）"),
        ("第五部分","🎤 口语 Speaking","跟读两句，再聊一个小话题（3题）")],
 Q=[
  L("l_picnic","What do they need for the picnic?","some juice",["some cheese","some juice","some bread"]),
  L("l_can","What can the boy do?","ride a bike",["swim","ride a bike","sing"]),
  L("l_park","When do they go to the park?","on Saturday",["on Friday","on Sunday","on Saturday"]),
  L("l_rain","Why does the girl take an umbrella?","It is raining.",["It is sunny.","It is raining.","It is snowing."]),
  L("l_bus","How does Anna go to school today?","by bus",["on foot","by bike","by bus"]),
  L("l_cat","Where is the cat?","under the chair",["on the table","under the chair","in the box"]),
  L("l_tall","Who is the tallest boy?","Jack",["Sam","Tom","Jack"]),
  V("We have ___ bread and cheese for the picnic.","some",["some","any","a"]),
  V("There isn't ___ milk in the fridge.","any",["some","any","many"]),
  V("I ___ ride a bike, but I can't swim.","can",["can","am","have"]),
  V("Look! The birds ___ in the tree.","are singing",["is singing","sings","are singing"]),
  V("Yesterday we ___ to the park.","went",["go","went","goes"]),
  V("Shall we ___ a picnic this Saturday?","have",["have","has","having"]),
  V("Lily is ___ than her brother.","taller",["tall","tallest","taller"]),
  R("Our school has a small garden. Last spring, we planted tomatoes there. Every Friday, two students water the plants. In June, we picked red tomatoes. We ate them at lunch. They were yummy!",
    "What did the students plant?","tomatoes",["apples","tomatoes","flowers"]),
  R("Our school has a small garden. Last spring, we planted tomatoes there. Every Friday, two students water the plants. In June, we picked red tomatoes. We ate them at lunch. They were yummy!",
    "When do two students water the plants?","every Friday",["every Monday","every Friday","every Sunday"]),
  R("Our school has a small garden. Last spring, we planted tomatoes there. Every Friday, two students water the plants. In June, we picked red tomatoes. We ate them at lunch. They were yummy!",
    "Where did they eat the tomatoes?","at lunch",["at home","in the garden","at lunch"]),
  R("Leo has a blue kite. On Sunday, he went to the park with his dad. The wind was strong. The kite flew high in the sky. Then the string broke. The kite fell into a tree. A kind man helped Leo. Leo was happy.",
    "What colour is Leo's kite?","blue",["red","blue","green"]),
  R("Leo has a blue kite. On Sunday, he went to the park with his dad. The wind was strong. The kite flew high in the sky. Then the string broke. The kite fell into a tree. A kind man helped Leo. Leo was happy.",
    "Who went to the park with Leo?","his dad",["his mum","his dad","his teacher"]),
  R("Leo has a blue kite. On Sunday, he went to the park with his dad. The wind was strong. The kite flew high in the sky. Then the string broke. The kite fell into a tree. A kind man helped Leo. Leo was happy.",
    "Why did the kite fall into a tree?","The string broke.",["The wind stopped.","Leo dropped it.","The string broke."]),
  R("Leo has a blue kite. On Sunday, he went to the park with his dad. The wind was strong. The kite flew high in the sky. Then the string broke. The kite fell into a tree. A kind man helped Leo. Leo was happy.",
    "How did Leo feel at the end?","happy",["sad","angry","happy"]),
  WS("用重点词写一个句子：yesterday（昨天）· park（公园）· friends（朋友）",[["yesterday"],["park"],["friend","friends"]],4),
  WS("用 Shall we 提一个建议：Shall we · picnic（野餐）· Saturday（周六）",[["shall we"],["picnic"],["saturday"]],4),
  WS("用比较级写一个句子：bigger（更大）· elephant（大象）· dog（狗）",[["bigger"],["elephant"],["dog"]],4),
  SW("三明治短文：写写你最喜欢的动物。上面一层写主题，中间夹心写2句细节，下面一层写结尾。慢慢写，你可以的。",
     "My favourite animal",[["animal","dog","cat","rabbit","panda","bird","fish","elephant","tiger","lion","monkey","horse","bear","duck","pig"]],5),
  SW("三明治短文：写写你的周末。上面一层写主题，中间夹心写2句你打算做的事，下面一层写结尾。",
     "My weekend",[["will","going to","plan","want","play","go"]],5),
  SP("s_yesterday","Yesterday I went to the park with my friends."),
  SP("s_taller","My brother is taller than me."),
  ST("s_topic","What is your favourite food?"),
 ],
 clips={
  "l_picnic":("We have some bread and some cheese. We need some juice too.",0.85),
  "l_can":("Can you swim? No, I can't. I can ride a bike.",0.85),
  "l_park":("Let's go to the park on Saturday. Good idea!",0.85),
  "l_rain":("Look! It is raining. Take an umbrella.",0.85),
  "l_bus":("Anna is late today. She is going to school by bus.",0.85),
  "l_cat":("Where is the cat? It is under the chair.",0.85),
  "l_tall":("Sam is taller than me. Jack is taller than Sam. Jack is the tallest boy.",0.85),
  "s_yesterday":("Yesterday I went to the park with my friends.",0.85),
  "s_taller":("My brother is taller than me.",0.85),
  "s_topic":("What is your favourite food?",0.85)},
 praise={"listen":"听力很棒，短句里的关键信息都能听准，耳朵很灵，做得好",
  "vocab":"课文词句记得牢，some、any、can、Shall we 在句子里都用得对，基本功扎实",
  "read":"阅读很稳，小短文的细节找得准，读得很认真",
  "write":"写作有进步，能用重点词连成句子，三明治短文结构完整，这是很好的习惯"},
 gap={"listen":"听力慢慢练就会好：这次听力 {listen}，多听课文短句，抓关键词，慢慢来",
  "vocab":"词汇语法再练一练：这次 {vocab}，把课文句型在句子里多读几遍就会顺",
  "read":"阅读慢慢加量：这次阅读 {read}，先在短文里找到答案句，再选，不着急",
  "write":"写作慢慢练：这次写作 {write}，先把重点词连成完整句子，再用三明治写短文"},
 rec_js="""  if(overall>=92&&(pct("read")===null||pct("read")>=80)){
    rec="Super Minds 3 后半程起步，衔接 Super Minds 4";
    recWhy="本次按 Super Minds 2-3 之间、偏 Super Minds 2 的过渡水平测评，孩子答得非常稳，说明上一册已经掌握好，可以加快进度往 Super Minds 4 走。";
  }else if(overall>=85){
    rec="Super Minds 3 主线";
    recWhy="本次按 Super Minds 2-3 之间、偏 Super Minds 2 的过渡水平测评，孩子达标了，说明可以顺利进 Super Minds 3：短篇阅读、核心句型在句子里练，写作从连句到三明治短文一步步来。";
  }else{
    rec="先在 Super Minds 2 把基本功夯实，再进 Super Minds 3";
    recWhy="本次按 Super Minds 2-3 之间、偏 Super Minds 2 的过渡水平测评。先在这一册把核心词汇和句型练扎实、建立信心，适应后再进阶 Super Minds 3 会更稳、学得更顺。慢慢来，孩子可以的。";
  }""",
),
"5": dict(title="五年级", level="按 Super Minds 3-4 之间、偏 Super Minds 3 的过渡水平测评",
 cards=[("第一部分","👂 听力 Listening","听短对话，回答问题（7题）"),
        ("第二部分","📚 词汇语法 Vocabulary & Grammar","过去时、比较级、建议句型（7题）"),
        ("第三部分","📖 阅读 Reading","读两篇小短文（7题）"),
        ("第四部分","✏️ 写作 Writing","重点词连句子，再写三明治小短文（5题）"),
        ("第五部分","🎤 口语 Speaking","跟读两句，再聊一个小话题（3题）")],
 Q=[
  L("l_library","What did Mia borrow?","a book about animals",["a book about animals","a story about space","a map"]),
  L("l_tall","Who is the tallest boy?","Jack",["Sam","Tom","Jack"]),
  L("l_farm","When are they going to the farm?","on Saturday",["on Friday","on Sunday","on Saturday"]),
  L("l_picnic","What do they still need?","some juice",["some cheese","some juice","some bread"]),
  L("l_zoo","Where did they go yesterday?","to the zoo",["to the park","to the zoo","to school"]),
  L("l_weather","What is the weather like today?","sunny",["rainy","windy","sunny"]),
  L("l_train","What time does the train leave?","at half past nine",["at nine o'clock","at half past nine","at ten o'clock"]),
  V("Yesterday we ___ to the museum.","went",["go","went","goes"]),
  V("This bag is ___ than that one.","heavier",["heavy","heavier","heaviest"]),
  V("Lily is ___ than her brother.","taller",["tall","tallest","taller"]),
  V("Shall we ___ to the park this Saturday?","go",["go","goes","going"]),
  V("How about ___ football after school?","playing",["play","plays","playing"]),
  V("Have you ever ___ to the Great Wall?","been",["go","been","went"]),
  V("This is the ___ building in our town.","tallest",["taller","tallest","more tall"]),
  R("Our school has a small garden behind the library. Last spring, Class 4 planted tomatoes and sunflowers there. Every Friday, two students water the plants. In June, we picked many red tomatoes and ate them at lunch. The sunflowers grew taller than our teacher!",
    "Where is the school garden?","behind the library",["behind the library","next to the gym","in front of the school"]),
  R("Our school has a small garden behind the library. Last spring, Class 4 planted tomatoes and sunflowers there. Every Friday, two students water the plants. In June, we picked many red tomatoes and ate them at lunch. The sunflowers grew taller than our teacher!",
    "When did the class plant the tomatoes?","last spring",["last autumn","last spring","last winter"]),
  R("Our school has a small garden behind the library. Last spring, Class 4 planted tomatoes and sunflowers there. Every Friday, two students water the plants. In June, we picked many red tomatoes and ate them at lunch. The sunflowers grew taller than our teacher!",
    "What grew taller than the teacher?","the sunflowers",["the tomatoes","the sunflowers","the trees"]),
  R("Leo made a blue kite with his dad. On Sunday, they went to the park to fly it. The wind was strong, and the kite flew higher and higher. Suddenly, the string broke and the kite fell into a tall tree. A kind man helped Leo get it down. Leo was happy because the kite was not broken.",
    "Who made the kite with Leo?","his dad",["his mum","his dad","his teacher"]),
  R("Leo made a blue kite with his dad. On Sunday, they went to the park to fly it. The wind was strong, and the kite flew higher and higher. Suddenly, the string broke and the kite fell into a tall tree. A kind man helped Leo get it down. Leo was happy because the kite was not broken.",
    "Why did the kite fall into a tree?","The string broke.",["The wind stopped.","Leo dropped it.","The string broke."]),
  R("Leo made a blue kite with his dad. On Sunday, they went to the park to fly it. The wind was strong, and the kite flew higher and higher. Suddenly, the string broke and the kite fell into a tall tree. A kind man helped Leo get it down. Leo was happy because the kite was not broken.",
    "How did Leo feel at the end?","happy",["sad","angry","happy"]),
  R("Leo made a blue kite with his dad. On Sunday, they went to the park to fly it. The wind was strong, and the kite flew higher and higher. Suddenly, the string broke and the kite fell into a tall tree. A kind man helped Leo get it down. Leo was happy because the kite was not broken.",
    "Which is the best title?","Leo and His Kite",["A Day at School","Leo and His Kite","The Tall Tree"]),
  WS("用重点词写一个过去发生的句子：yesterday（昨天）· museum（博物馆）",[["yesterday"],["museum"]],4),
  WS("用比较级写一个句子：bigger（更大）· elephant（大象）· dog（狗）",[["bigger"],["elephant"],["dog"]],4),
  WS("用 will 写一个计划：will · travel（旅行）· next year（明年）",[["will"],["travel","visit","go"],["next year"]],4),
  SW("三明治短文：写写你最喜欢的动物。上面一层写主题，中间夹心写2-3句细节，下面一层写结尾。慢慢写，你可以的。",
     "My favourite animal",[["animal","dog","cat","rabbit","panda","bird","fish","elephant","tiger","lion","monkey","horse","bear","duck","pig"]],7),
  SW("三明治短文：写写你的周末计划。上面一层写主题，中间夹心写2-3句，下面一层写结尾。",
     "My weekend plan",[["will","going to","plan","want"]],7),
  SP("s_yesterday","Yesterday I went to the park with my friends."),
  SP("s_should","You should drink more water every day."),
  ST("s_topic","What is your favourite subject? Why?"),
 ],
 clips={
  "l_library":("I went to the library yesterday. I borrowed a book about animals. It is very interesting.",0.85),
  "l_tall":("Sam is taller than me. Jack is taller than Sam. Jack is the tallest boy.",0.85),
  "l_farm":("Are we going to the farm on Friday? No, on Saturday.",0.85),
  "l_picnic":("We have some bread and some cheese. We still need some juice.",0.85),
  "l_zoo":("Where did you go yesterday? We went to the zoo. We saw pandas.",0.85),
  "l_weather":("It rained yesterday. Today it is sunny and warm.",0.85),
  "l_train":("When does the train leave? It will leave at half past nine.",0.85),
  "s_yesterday":("Yesterday I went to the park with my friends.",0.85),
  "s_should":("You should drink more water every day.",0.85),
  "s_topic":("What is your favourite subject? Why?",0.85)},
 praise={"listen":"听力很棒，对话里的时间、人物都能听准，耳朵很灵，做得好",
  "vocab":"课文句型记得牢，过去时、比较级、建议句型在句子里都用得对，基本功扎实",
  "read":"阅读很稳，短文细节找得准，还能选出好标题，读得很认真",
  "write":"写作有进步，能用重点词连成句子，三明治短文结构完整，这是很好的习惯"},
 gap={"listen":"听力慢慢练就会好：这次听力 {listen}，多听课文对话，抓关键词，慢慢来",
  "vocab":"词汇语法再练一练：这次 {vocab}，过去时和比较级在句子里多读几遍就会顺",
  "read":"阅读慢慢加量：这次阅读 {read}，先在短文里找到答案句，再选，不着急",
  "write":"写作慢慢练：这次写作 {write}，先把重点词连成完整句子，再用三明治写短文"},
 rec_js="""  if(overall>=92&&(pct("read")===null||pct("read")>=80)){
    rec="Super Minds 4 主线 + KET 方向预备";
    recWhy="本次按 Super Minds 3-4 之间、偏 Super Minds 3 的过渡水平测评，孩子答得非常稳，说明上一册已经掌握好，可以进 Super Minds 4 并往 KET 方向储备。";
  }else if(overall>=85){
    rec="Super Minds 4 主线";
    recWhy="本次按 Super Minds 3-4 之间、偏 Super Minds 3 的过渡水平测评，孩子达标了，说明可以顺利进 Super Minds 4：核心语法在句子里练，听说读写一步步往上走。";
  }else{
    rec="先在 Super Minds 3 把基本功夯实，再进 Super Minds 4";
    recWhy="本次按 Super Minds 3-4 之间、偏 Super Minds 3 的过渡水平测评。先在这一册把过去时、比较级和短篇阅读练扎实、建立信心，适应后再进阶 Super Minds 4 会更稳。慢慢来，孩子可以的。";
  }""",
),
"6": dict(title="六年级", level="按 Super Minds 4-5 之间、偏 Super Minds 4 的过渡水平测评",
 cards=[("第一部分","👂 听力 Listening","听短对话，回答问题（7题）"),
        ("第二部分","📚 词汇语法 Vocabulary & Grammar","have been、最高级、will、should（7题）"),
        ("第三部分","📖 阅读 Reading","读通知和邮件（7题）"),
        ("第四部分","✏️ 写作 Writing","重点词连句子，再写三明治小短文（5题）"),
        ("第五部分","🎤 口语 Speaking","跟读两句，再聊一个小话题（3题）")],
 Q=[
  L("l_train","What time does the train leave?","at half past nine",["at nine o'clock","at half past nine","at ten o'clock"]),
  L("l_shopping","How much is the notebook today?","six pounds",["five pounds","six pounds","ten pounds"]),
  L("l_club","When does the art club meet?","on Thursday afternoon",["on Tuesday afternoon","on Thursday morning","on Thursday afternoon"]),
  L("l_health","What does the doctor tell the boy to do?","drink more water and rest",["take some medicine","drink more water and rest","stay in bed for a week"]),
  L("l_weather","What will the weather be like on Sunday?","sunny",["rainy","windy","sunny"]),
  L("l_lost","What does the lost bag look like?","It is green with a white star.",["It is blue with a white star.","It is green with a white star.","It is green with a yellow flower."]),
  L("l_announce","Where will the school concert be?","in the sports hall",["in the music room","in the sports hall","in the library"]),
  V("Have you ever ___ to the Great Wall?","been",["go","been","went"]),
  V("This is the ___ building in our town.","tallest",["taller","tallest","more tall"]),
  V("It is cloudy. I think it ___ rain later.","will",["will","wills","is will"]),
  V("You look tired. You ___ go to bed earlier.","should",["should","shoulds","are should"]),
  V("How ___ sugar do we need for the cake?","much",["many","much","few"]),
  V("I have ___ finished my homework. Let's play!","already",["already","yet","ever"]),
  V("Take an umbrella. It ___ rain later.","might",["might","mights","is might"]),
  R("SCHOOL TRIP. Next Friday, Grade 6 will visit the Science Museum. Please come to school at 8:00. The bus leaves at 8:15. Bring a notebook and a pen. Please bring your own lunch. We will come back at about 3:30.",
    "What time does the bus leave?","at 8:15",["at 8:00","at 8:15","at 3:30"]),
  R("SCHOOL TRIP. Next Friday, Grade 6 will visit the Science Museum. Please come to school at 8:00. The bus leaves at 8:15. Bring a notebook and a pen. Please bring your own lunch. We will come back at about 3:30.",
    "What should students bring for lunch?","their own lunch",["money","their own lunch","nothing"]),
  R("SCHOOL TRIP. Next Friday, Grade 6 will visit the Science Museum. Please come to school at 8:00. The bus leaves at 8:15. Bring a notebook and a pen. Please bring your own lunch. We will come back at about 3:30.",
    "Where will Grade 6 go next Friday?","the Science Museum",["the zoo","the library","the Science Museum"]),
  R("Dear Emma, I have moved to a new house near the river. My new school is bigger than my old school. I have two new friends. We ride our bikes to school together. I miss you. Please come and visit me in the summer holiday. Love, Sophie",
    "Where is Sophie's new house?","near the river",["near the school","near the river","near Emma's house"]),
  R("Dear Emma, I have moved to a new house near the river. My new school is bigger than my old school. I have two new friends. We ride our bikes to school together. I miss you. Please come and visit me in the summer holiday. Love, Sophie",
    "How does Sophie go to school?","by bike with her friends",["by bus alone","on foot with Emma","by bike with her friends"]),
  R("Dear Emma, I have moved to a new house near the river. My new school is bigger than my old school. I have two new friends. We ride our bikes to school together. I miss you. Please come and visit me in the summer holiday. Love, Sophie",
    "When does Sophie want Emma to visit?","in the summer holiday",["next weekend","in the summer holiday","at Christmas"]),
  R("Dear Emma, I have moved to a new house near the river. My new school is bigger than my old school. I have two new friends. We ride our bikes to school together. I miss you. Please come and visit me in the summer holiday. Love, Sophie",
    "How does Sophie feel about Emma?","She misses her.",["She is angry with her.","She misses her.","She has forgotten her."]),
  WS("写一个去过的地方：have visited（去过）· museum（博物馆）",[["have visited","has visited","have been","has been"],["museum"]],5),
  WS("用 should 给一个建议：should · exercise（运动）· every day（每天）",[["should"],["exercise","sport","run","walk"],["every day","daily"]],5),
  WS("用 because 写一个观点句：I think · reading（阅读）· because",[["i think"],["reading","read"],["because"]],6),
  SW("三明治短文：写写健康的一天。上面一层写主题，中间夹心写2-3句，下面一层写结尾。慢慢写，你可以的。",
     "A healthy day",[["healthy","health","exercise","fruit","vegetable","sleep","water","breakfast"]],8),
  SW("三明治短文：写写你梦想的工作。上面一层写主题，中间夹心写2-3句，下面一层写结尾。",
     "My dream job",[["want","dream","job","teacher","doctor","scientist","artist","player","cook","driver","nurse","engineer","singer","writer","farmer"]],8),
  SP("s_visited","I have visited the Science Museum twice."),
  SP("s_should","You should drink more water and exercise every day."),
  ST("s_topic","What can we do to keep our school clean?"),
 ],
 clips={
  "l_train":("When does the train leave? It will leave at half past nine.",0.85),
  "l_shopping":("How much is this notebook? It was ten pounds. Today it is six pounds.",0.85),
  "l_club":("Is the art club on Tuesday? No. It meets on Thursday afternoon.",0.85),
  "l_health":("You have a cold. Drink more water and rest at home.",0.85),
  "l_weather":("It will rain on Saturday. Sunday will be sunny and warm.",0.85),
  "l_lost":("I lost my bag. It is green with a white star on it.",0.85),
  "l_announce":("The school concert is on Friday. Many parents are coming, so it will be in the sports hall, not the music room.",0.85),
  "s_visited":("I have visited the Science Museum twice.",0.85),
  "s_should":("You should drink more water and exercise every day.",0.85),
  "s_topic":("What can we do to keep our school clean?",0.85)},
 praise={"listen":"听力很棒，对话里的时间、价格、原因都能听准，耳朵很灵，做得好",
  "vocab":"课文句型记得牢，have been、最高级、should 在句子里都用得对，基本功扎实",
  "read":"阅读很稳，通知和邮件里找信息快，读得很认真",
  "write":"写作有进步，能用重点词连成句子，三明治短文结构完整，表达清楚"},
 gap={"listen":"听力慢慢练就会好：这次听力 {listen}，多听课文对话，抓时间、数字等关键词，慢慢来",
  "vocab":"词汇语法再练一练：这次 {vocab}，have been 和最高级在句子里多读几遍就会顺",
  "read":"阅读慢慢加量：这次阅读 {read}，先在短文里找到答案句，再选，不着急",
  "write":"写作慢慢练：这次写作 {write}，先把重点词连成完整句子，再用三明治写短文"},
 rec_js="""  if(overall>=92&&(pct("read")===null||pct("read")>=80)){
    rec="Super Minds 5 主线 + PET 方向预备，衔接 Reading Explorer Foundations";
    recWhy="本次按 Super Minds 4-5 之间、偏 Super Minds 4 的过渡水平测评，孩子答得非常稳，说明上一册已经掌握好，可以进 Super Minds 5 并往 PET 和初中阅读衔接。";
  }else if(overall>=85){
    rec="Super Minds 5 主线";
    recWhy="本次按 Super Minds 4-5 之间、偏 Super Minds 4 的过渡水平测评，孩子达标了，说明可以顺利进 Super Minds 5：核心语法在句子里练，阅读写作一步步往上走。";
  }else{
    rec="先在 Super Minds 4 把基本功夯实，再进 Super Minds 5";
    recWhy="本次按 Super Minds 4-5 之间、偏 Super Minds 4 的过渡水平测评。先在这一册把 have been、最高级和短文阅读练扎实、建立信心，适应后再进阶 Super Minds 5 会更稳。慢慢来，孩子可以的。";
  }""",
),
}

d = DATA[G]
html = tpl
html = html.replace("一年级入学测试", d["title"] + "入学测试")
html = html.replace("听力 · 拼读 · 阅读 · 组句 · 口语小测评 · 共30分钟 · 五部分连贯完成 · 家长陪同完成",
                    "听力 · 词汇语法 · 阅读 · 写作 · 口语测评 · 共45分钟 · 五部分连贯完成 · 家长陪同完成<br>" + d["level"] + " · 慢慢做，不着急，你可以的")
html = html.replace("开始测试（30分钟）", "开始测试（45分钟）")
html = html.replace('<span class="t" id="timer">30:00</span>', '<span class="t" id="timer">45:00</span>')
html = html.replace("var TEST_MINUTES=30;", "var TEST_MINUTES=45;")
html = html.replace("未在30分钟内做完", "未在45分钟内做完")
# 全程鼓励文案
html = html.replace('ok?"⭐ 答对啦，真棒！":"💪 没关系，继续加油！"',
                    'ok?"⭐ 答对啦，做得好！慢慢来，你可以的！":"💪 没关系，慢慢来，继续加油，你可以的！"')
html = html.replace("做得很好，休息一下眼睛。",
                    "做得好！慢慢来，你可以的。休息一下眼睛。")
html = html.replace("还剩5分钟，加油，马上就完成啦！",
                    "还剩5分钟，慢慢做，不着急，马上就完成啦！")
# 首页五卡
cards = "\n".join(
  f'<button class="mode" data-startall="1"><span class="tag">{tag}</span><h2>{h}</h2><p>{p}</p><p style="margin-top:6px;color:#FF6B6B;font-size:13px">▶ 点任意卡片开始</p></button>'
  for tag, h, p in d["cards"])
html, n = re.subn(r'<button class="mode" data-startall="1">.*?</button>\n<button class="mode" data-startall="1"><span class="tag">第五部分</span>.*?</button>',
                  lambda m: cards, html, flags=re.S)
assert n == 1, "cards"
# 附加样式
html = html.replace("</style>", """
.passage{font-size:19px;line-height:1.55;font-weight:600;background:#F7FBFF;border:3px solid #e3ecfa;border-radius:16px;padding:14px;text-align:left;margin:8px 0}
textarea.winput,input.winput{width:100%;font-family:inherit;font-size:18px;font-weight:600;color:var(--ink);border:3px solid #bcd6f5;border-radius:14px;padding:12px;margin:6px 0;resize:vertical}
textarea.winput{min-height:64px}
.wlabel{font-weight:900;color:var(--purple);margin:10px 0 2px}
.keywords{background:#FFF6E3;border-radius:14px;padding:10px 14px;font-weight:800;text-align:center;margin:8px 0}
</style>""", 1)
# 题库
q_js = "var Q=" + json.dumps(d["Q"], ensure_ascii=False, indent=1) + ";"
html, n = re.subn(r"var Q=\[.*?\n\];", lambda m: q_js, html, flags=re.S)
assert n == 1, "Q"
html = html.replace('var SECNAME={listen:"👂 听力 Listen",phonics:"🔤 拼读 Phonics",read:"📖 阅读 Reading",sentence:"🧩 组句 Sentence",speak:"🎤 口语 Speaking"};',
                    'var SECNAME={listen:"👂 听力 Listening",vocab:"📚 词汇语法 Vocabulary & Grammar",read:"📖 阅读 Reading",write:"✏️ 写作 Writing",speak:"🎤 口语 Speaking"};')
html = html.replace('var SECORDER=["listen","phonics","read","sentence","speak"];',
                    'var SECORDER=["listen","vocab","read","write","speak"];')
# 渲染题头：新增题型
new_heads = """  else if(q.type==="hear-qa"){head.innerHTML='<p class="qen">Listen and choose.</p><p class="qcn">'+q.cn+'</p><div class="center"><button class="spk" id="spk">🔊</button></div><p class="qen" style="font-size:20px">'+q.en+'</p>';}
  else if(q.type==="vocab"){head.innerHTML='<p class="qen">'+q.en+'</p><p class="qcn">'+q.cn+'</p><div class="display" style="font-size:26px">'+q.word+'</div>';}
  else if(q.type==="passage"){head.innerHTML='<div class="passage">'+q.passage+'</div><p class="qen" style="font-size:20px">'+q.en+'</p><p class="qcn">'+q.cn+'</p>';}
  else if(q.type==="write-sentence"){head.innerHTML='<p class="qen">Write a sentence.</p><p class="qcn">'+q.cn+'</p><div class="keywords">重点词：'+q.keys.map(function(g){return g[0];}).join(" · ")+'</div><textarea class="winput" id="wText" placeholder="在这里写你的英文句子。慢慢写，你可以的"></textarea><div class="center"><button class="btn purple" id="checkBtn">检查 ✓</button></div>';}
  else if(q.type==="write-sandwich"){head.innerHTML='<p class="qen">🥪 Sandwich writing</p><p class="qcn">'+q.cn+'</p><div class="display" style="font-size:26px">'+q.topic+'</div><p class="wlabel">🍞 上层 · 主题句 Topic sentence</p><textarea class="winput" id="wTop" placeholder="Write your topic sentence."></textarea><p class="wlabel">🧀 中间夹心 · 细节 Details（2-3句）</p><textarea class="winput" id="wFill" placeholder="Write 2-3 sentences with details."></textarea><p class="wlabel">🍞 下层 · 结尾句 Ending sentence</p><textarea class="winput" id="wBottom" placeholder="Write your ending sentence."></textarea><div class="center"><button class="btn purple" id="checkBtn">检查 ✓</button></div>';}
"""
html = html.replace('  else if(q.type==="speak"){', new_heads + '  else if(q.type==="speak"){', 1)
_spk_old = "'<p class=\"qen\">Listen and repeat.</p><p class=\"qcn\">先听一遍，再点红色按钮跟着说</p>"
_spk_new = "(q.topic?'<p class=\"qen\">Listen and talk.</p><p class=\"qcn\">听问题，点红色按钮慢慢说出你的想法</p>':'<p class=\"qen\">Listen and repeat.</p><p class=\"qcn\">先听一遍，再点红色按钮跟着说。慢慢说，你可以的</p>')+'"
assert _spk_old in html, "speak head"
html = html.replace(_spk_old, _spk_new)
html = html.replace('wrap.className="opts"+(q.type==="pic-sent"?" wide":"")',
                    'wrap.className="opts"+((q.type==="pic-sent"||q.type==="hear-qa"||q.type==="vocab"||q.type==="passage")?" wide":"")')
# 写作判分逻辑（本地规则：关键词组+词数+结构要素；第一次不过给鼓励提示改一次）
write_js = """
  if(q.type==="write-sentence"||q.type==="write-sandwich"){
    var attempts=0;
    var wordCount=function(t){var m=t.toLowerCase().match(/[a-z']+/g);return m?m.length:0;};
    var hasKey=function(t,groups){var low=" "+t.toLowerCase()+" ";return groups.every(function(g){return g.some(function(k){return low.indexOf(k.toLowerCase())>=0;});});};
    document.getElementById("checkBtn").onclick=function(){
      if(answered)return;
      attempts++;
      var ok=false,hint="";
      if(q.type==="write-sentence"){
        var t=document.getElementById("wText").value;
        ok=hasKey(t,q.keys)&&wordCount(t)>=q.minWords;
        hint="做得好，慢慢来。检查一下：重点词都用上了吗？再改一次，你可以的。";
      }else{
        var top=document.getElementById("wTop").value,fill=document.getElementById("wFill").value,bot=document.getElementById("wBottom").value;
        ok=wordCount(top)>=3&&wordCount(fill)>=q.fillMin&&wordCount(bot)>=3&&hasKey(top+" "+fill+" "+bot,q.keys);
        hint="做得好，慢慢来。检查三明治三层都写了吗？再补一补，你可以的。";
      }
      if(ok||attempts>=2){
        card.querySelectorAll("textarea").forEach(function(e){e.disabled=true;});
        document.getElementById("checkBtn").disabled=true;
        mark(q,ok);
      }else{
        document.getElementById("fb").textContent="💪 "+hint;
      }
    };
  }
"""
html = html.replace('  if(q.type==="speak"){\n    var spk2', write_js + '  if(q.type==="speak"){\n    var spk2', 1)
# 报告：板块/文案/推荐
html = html.replace('var secs=["listen","phonics","read","sentence"];', 'var secs=["listen","vocab","read","write"];')
html = html.replace('var names={listen:"听力",phonics:"拼读",read:"阅读",sentence:"组句"};',
                    'var names={listen:"听力",vocab:"词汇语法",read:"阅读",write:"写作"};')
html = re.sub(r"var praiseMap=\{.*?\};", "var praiseMap=" + json.dumps(d["praise"], ensure_ascii=False) + ";", html, flags=re.S)
gap_parts = []
for sec, txt in d["gap"].items():
    pre, post = txt.split("{" + sec + "}")
    gap_parts.append(f'{sec}:"{pre}"+(results.{sec}?results.{sec}.right+"/"+results.{sec}.total:"")+"{post}"')
html = re.sub(r"var gapMap=\{.*?\};", "var gapMap={" + ",".join(gap_parts) + "};", html, flags=re.S)
html, n = re.subn(r"  if\(overall>=85.*?\n  \}\n  if\(timedOut", d["rec_js"] + "\n  if(timedOut", html, flags=re.S)
assert n == 1, "rec"
outdir = os.path.join(BASE, "grade" + G)
os.makedirs(os.path.join(outdir, "assets/audio"), exist_ok=True)
os.makedirs(os.path.join(outdir, "shots"), exist_ok=True)
shutil.copy(os.path.join(BASE, "grade1/assets/mascot.png"), os.path.join(outdir, "assets/mascot.png"))
open(os.path.join(outdir, "index.html"), "w", encoding="utf-8").write(html)
json.dump(d["clips"], open(os.path.join(outdir, "clips.json"), "w"), ensure_ascii=False, indent=1)
usage = {}
for i, q in enumerate(d["Q"], 1):
    if "audio" in q:
        usage[q["audio"]] = f"Q{i}" + ("听力" if q["sec"] == "listen" else ("口语话题" if q.get("topic") else "口语跟读"))
json.dump(usage, open(os.path.join(outdir, "usage.json"), "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(outdir, len(d["Q"]), "题", Counter(q["sec"] for q in d["Q"]), len(d["clips"]), "条音频", d["level"])
