# -*- coding: utf-8 -*-
"""390px真点击全流程+入口+超时+脚本关闭+录音+单文件。用法 test456.py 4|5|6"""
import subprocess,time,os,sys
from playwright.sync_api import sync_playwright
G=sys.argv[1]; CN={"4":"四年级","5":"五年级","6":"六年级"}[G]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
WRITE={
"4":[("Yesterday I played in the park with my friends.",),
     ("Shall we have a picnic this Saturday?",),
     ("An elephant is bigger than a dog.",),
     ("My favourite animal is a rabbit.","It is small and white. It likes carrots.","I love my rabbit."),
     ("My weekend is happy.","I will ride my bike. I want to play with friends.","I like my weekend.")],
"5":[("Yesterday we went to the museum.",),
     ("An elephant is bigger than a dog.",),
     ("I will travel to Beijing next year.",),
     ("My favourite animal is a rabbit.","It is small and white. It likes carrots and grass. It can jump fast.","I love my rabbit very much."),
     ("I have a happy weekend plan.","I will ride my bike with Dad. We are going to visit my grandma.","It will be a great weekend.")],
"6":[("I have visited the Science Museum.",),
     ("You should exercise every day.",),
     ("I think reading is good because it helps us learn.",),
     ("A healthy day starts with breakfast.","I eat fruit and vegetables. I exercise and drink water.","Healthy habits make me strong."),
     ("My dream job is a doctor.","I want to help sick people. I will study science hard.","I will work hard for my dream.")],
}
srv=subprocess.Popen(["python3","-m","http.server","8899"],cwd=os.path.dirname(BASE),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
URL=f"http://localhost:8899/grade{G}/"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--autoplay-policy=no-user-gesture-required","--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
    ctx0=b.new_context(viewport={"width":390,"height":844},java_script_enabled=False)
    pg0=ctx0.new_page();pg0.goto(URL);pg0.screenshot(path=BASE+"/shots/home_noscript.png",full_page=True)
    print("noscript cards:",pg0.locator(".mode").count(),"topBtn:",pg0.locator("#startTop").count())
    ctx=b.new_context(viewport={"width":390,"height":844},permissions=["microphone"])
    pg=ctx.new_page();errors=[]
    pg.on("pageerror",lambda e:errors.append(str(e)))
    pg.goto(URL);pg.screenshot(path=BASE+"/shots/home.png",full_page=True)
    # 三种入口
    for name,sel in [("top","#startTop"),("card",".mode >> nth=2"),("bottom","#startAll")]:
        pg.goto(URL);pg.click(sel);pg.wait_for_timeout(300)
        print("entry",name,"timer:",pg.locator("#timer").inner_text(),"sec:",pg.locator("#secName").inner_text()[:30])
    pg.goto(URL);pg.click("#startTop")
    Q=pg.evaluate("()=>Q"); wi=0; transitions=0; shot=set()
    for step,q in enumerate(Q):
        pg.wait_for_timeout(250)
        if q["sec"] not in shot:
            pg.screenshot(path=f"{BASE}/shots/q{step+1}_{q['sec']}.png");shot.add(q["sec"])
        if pg.locator(".opt").count():
            locked=None
            if q.get("audio"):
                locked=not pg.locator(".opt").first.is_enabled()
                for _ in range(120):
                    if pg.locator(".opt").first.is_enabled(): break
                    pg.wait_for_timeout(100)
            pg.locator(f'.opt[data-val="{q["answer"]}"]').click()
            print(step+1,q["sec"],q["type"],"locked:",locked,"fb:",pg.locator("#fb").inner_text())
        elif q["type"]=="write-sentence":
            pg.fill("#wText",WRITE[G][wi][0]);wi+=1;pg.click("#checkBtn");pg.wait_for_timeout(200)
            print(step+1,"write-sentence fb:",pg.locator("#fb").inner_text())
        elif q["type"]=="write-sandwich":
            top,fill,bot=WRITE[G][wi];wi+=1
            pg.fill("#wTop",top);pg.fill("#wFill",fill);pg.fill("#wBottom",bot)
            pg.click("#checkBtn");pg.wait_for_timeout(200)
            print(step+1,"write-sandwich fb:",pg.locator("#fb").inner_text())
        elif pg.locator("#recBtn").count():
            pg.click("#spk");pg.wait_for_timeout(400)
            pg.click("#recBtn");pg.wait_for_timeout(1100);pg.click("#recBtn");pg.wait_for_timeout(500)
            print(step+1,"speak rec:",pg.locator("#recOut").inner_text()[:40].replace("\n"," "))
            if pg.locator("#submitRec").count(): pg.click("#submitRec")
        pg.wait_for_timeout(150);print(step+1,"nextbtn",pg.evaluate("()=>document.getElementById('nextBtn').style.display+'|'+document.getElementById('nextBtn').textContent+'|'+document.getElementById('secName').textContent"));pg.click("#nextBtn");pg.wait_for_timeout(250)
        if pg.locator("#contBtn").count():
            transitions+=1;pg.screenshot(path=BASE+"/shots/transition.png");pg.click("#contBtn")
    pg.wait_for_timeout(600)
    pg.screenshot(path=BASE+"/shots/report.png",full_page=True)
    print("transitions:",transitions)
    print("REPORT:",pg.locator("#reportBody").inner_text().replace("\n"," | ")[:700])
    # 5分钟提醒+超时自动交卷
    pg.goto(URL);pg.click("#startTop");pg.wait_for_timeout(300)
    pg.evaluate("()=>{deadline=Date.now()+4*60*1000+59000;}")
    pg.wait_for_timeout(700)
    print("warn timer:",pg.locator("#timer").inner_text(),"toast:",pg.locator("#timeToast").inner_text())
    pg.evaluate("()=>{deadline=Date.now()-1000;}")
    pg.wait_for_timeout(800)
    pg.screenshot(path=BASE+"/shots/report_timeout.png",full_page=True)
    print("TIMEOUT REPORT:",pg.locator("#reportBody").inner_text().replace("\n"," | ")[:400])
    # 无麦克风
    ctx2=b.new_context(viewport={"width":390,"height":844})
    pg2=ctx2.new_page()
    pg2.add_init_script("navigator.mediaDevices.getUserMedia=()=>Promise.reject(new Error('denied'))")
    pg2.goto(URL);pg2.click("#startTop");pg2.wait_for_timeout(300)
    pg2.evaluate("()=>{idx=queue.length-1;render();}")
    pg2.click("#recBtn");pg2.wait_for_timeout(700)
    print("no-mic hint:",pg2.locator("#recHint").inner_text())
    pg2.screenshot(path=BASE+"/shots/speak_nomic.png")
    # 单文件
    single=os.path.expanduser(f"~/workspace/your_files/LumiStone_{CN}入学测试_样品.html")
    pg3=ctx.new_page();pg3.goto("file://"+single);pg3.wait_for_timeout(500)
    print("single cards:",pg3.locator(".mode").count(),"audio embedded:",pg3.evaluate("()=>Object.keys(window.AUDIO_DATA||{}).length"))
    pg3.click("#startTop");pg3.wait_for_timeout(300)
    print("single timer:",pg3.locator("#timer").inner_text())
    ear=os.path.expanduser(f"~/workspace/your_files/LumiStone_{CN}入学测试_音频耳检清单.html")
    pg3.goto("file://"+ear);pg3.wait_for_timeout(400)
    print("earcheck players:",pg3.locator("audio").count())
    print("pageerrors:",errors)
    b.close()
finally:
    srv.terminate()
