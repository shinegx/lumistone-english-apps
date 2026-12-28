# -*- coding: utf-8 -*-
"""390px真点击全流程（按正确答案点，验证判分满分）+脚本关闭+录音+无麦克风+单文件file://。用法 test_pw.py 2|3"""
import subprocess,time,os,re,sys,json
from playwright.sync_api import sync_playwright
G=sys.argv[1]; CN={"2":"二年级","3":"三年级"}[G]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
srv=subprocess.Popen(["python3","-m","http.server","8899"],cwd=os.path.dirname(BASE),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
URL=f"http://localhost:8899/grade{G}/"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--autoplay-policy=no-user-gesture-required","--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
    ctx0=b.new_context(viewport={"width":390,"height":844},java_script_enabled=False)
    pg0=ctx0.new_page();pg0.goto(URL);pg0.screenshot(path=BASE+"/shots/home_noscript.png",full_page=True)
    print("noscript home cards:",pg0.locator(".mode").count())
    ctx=b.new_context(viewport={"width":390,"height":844},permissions=["microphone"])
    pg=ctx.new_page();errors=[]
    pg.on("pageerror",lambda e:errors.append(str(e)))
    pg.goto(URL);pg.screenshot(path=BASE+"/shots/home.png",full_page=True)
    Q=pg.evaluate("()=>Q")
    # emoji放大核对页：收集全部图片选项
    pics=[]
    for q in Q:
        if q.get("pic"): pics.append(q["pic"])
        for o in q.get("opts",[]):
            if len(o)>1: pics.append(o[1])
    pics=list(dict.fromkeys(pics))
    pg.evaluate("""(pics)=>{document.body.innerHTML='<div style="font-size:90px;background:#fff;line-height:1.6">'+pics.join(' ')+'</div>'}""",pics)
    pg.screenshot(path=BASE+"/shots/emoji_big.png",full_page=True)
    print("emoji pics:",pics)
    pg.goto(URL);pg.click("#startAll")
    shot_done=set()
    for step,q in enumerate(Q):
        pg.wait_for_timeout(350)
        key=q["sec"]+"_"+q["type"]
        if key not in shot_done:
            pg.screenshot(path=f"{BASE}/shots/q{step+1}_{q['sec']}_{q['type']}.png");shot_done.add(key)
        opts=pg.locator(".opt")
        if opts.count():
            locked=None
            if q.get("audio"):
                locked=not opts.first.is_enabled()
                for _ in range(40):
                    if opts.first.is_enabled(): break
                    pg.wait_for_timeout(100)
            print(step+1,q["sec"],q["type"],"locked-during-audio:",locked,"enabled:",opts.first.is_enabled())
            pg.locator(f'.opt[data-val="{q["answer"]}"]').click()
        elif pg.locator(".chip").count():
            for c in q["answer"]:
                pg.locator(".chip",has_text=re.compile("^"+re.escape(c)+"$")).first.click();pg.wait_for_timeout(120)
            print(step+1,"built:",pg.locator("#built").inner_text())
        elif pg.locator("#recBtn").count():
            pg.click("#spk");pg.wait_for_timeout(400)
            pg.click("#recBtn");pg.wait_for_timeout(1200);pg.click("#recBtn");pg.wait_for_timeout(600)
            print(step+1,"rec out:",pg.locator("#recOut").inner_text()[:50].replace("\n"," "))
            if pg.locator("#submitRec").count(): pg.click("#submitRec")
        fb=pg.locator("#fb").inner_text()
        if q["type"]!="speak": print(step+1,"feedback:",fb)
        pg.wait_for_timeout(200);pg.click("#nextBtn")
    pg.wait_for_timeout(600)
    pg.screenshot(path=BASE+"/shots/report.png",full_page=True)
    print("REPORT:",pg.locator("#reportBody").inner_text().replace("\n"," | ")[:600])
    ctx2=b.new_context(viewport={"width":390,"height":844})
    pg2=ctx2.new_page()
    pg2.add_init_script("navigator.mediaDevices.getUserMedia=()=>Promise.reject(new Error('denied'))")
    pg2.goto(URL)
    pg2.locator("[data-start=speak]").click();pg2.wait_for_timeout(400)
    pg2.click("#recBtn");pg2.wait_for_timeout(800)
    print("no-mic hint:",pg2.locator("#recHint").inner_text())
    pg2.screenshot(path=BASE+"/shots/speak_nomic.png")
    # 单文件 file://
    single=os.path.expanduser(f"~/workspace/your_files/LumiStone_{CN}入学测试_样品.html")
    pg3=ctx.new_page();pg3.goto("file://"+single);pg3.wait_for_timeout(500)
    print("single cards:",pg3.locator(".mode").count(),"audio embedded:",pg3.evaluate("()=>Object.keys(window.AUDIO_DATA||{}).length"))
    pg3.click("#startAll");pg3.wait_for_timeout(2500)
    print("single q1 opts enabled:",pg3.locator(".opt").first.is_enabled())
    pg3.screenshot(path=BASE+"/shots/single_q1.png")
    ear=os.path.expanduser(f"~/workspace/your_files/LumiStone_{CN}入学测试_音频耳检清单.html")
    pg3.goto("file://"+ear);pg3.wait_for_timeout(400)
    print("earcheck players:",pg3.locator("audio").count())
    print("pageerrors:",errors)
    b.close()
finally:
    srv.terminate()
