# -*- coding: utf-8 -*-
import subprocess,time,os,re
from playwright.sync_api import sync_playwright
BASE=os.path.expanduser("~/workspace/lumistone-apps/placement/grade1")
srv=subprocess.Popen(["python3","-m","http.server","8899"],cwd=os.path.dirname(BASE),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
URL="http://localhost:8899/grade1/"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--autoplay-policy=no-user-gesture-required","--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
    # 脚本关闭首页
    ctx0=b.new_context(viewport={"width":390,"height":844},java_script_enabled=False)
    pg0=ctx0.new_page();pg0.goto(URL);pg0.screenshot(path=BASE+"/shots/home_noscript.png",full_page=True)
    print("noscript home cards:",pg0.locator(".mode").count())
    ctx=b.new_context(viewport={"width":390,"height":844},permissions=["microphone"])
    pg=ctx.new_page();errors=[]
    pg.on("pageerror",lambda e:errors.append(str(e)))
    pg.goto(URL);pg.screenshot(path=BASE+"/shots/home.png",full_page=True)
    # emoji放大核对页
    pg.evaluate("""()=>{document.body.innerHTML='<div style="font-size:110px;background:#fff">'+
      ['🐱','🐶','🐷','🍎','🍌','🥚','🍇','📖','✏️','🎒','🐦','🐟','🚗','🥛','☀️'].join(' ')+'</div>'}""")
    pg.screenshot(path=BASE+"/shots/emoji_big.png",full_page=True)
    pg.goto(URL)
    pg.click("#startAll")
    for step in range(24):
        pg.wait_for_timeout(350)
        if step==0: pg.screenshot(path=BASE+"/shots/q1_listen.png")
        if step==6: pg.screenshot(path=BASE+"/shots/q7_phonics.png")
        if step==11: pg.screenshot(path=BASE+"/shots/q12_read.png")
        if step==17: pg.screenshot(path=BASE+"/shots/q18_order.png")
        if step==20: pg.screenshot(path=BASE+"/shots/q21_picsent.png")
        opts=pg.locator(".opt")
        if opts.count():
            # 等音频播完解锁（最长3s）
            for _ in range(30):
                if opts.first.is_enabled(): break
                pg.wait_for_timeout(100)
            print(step+1,"opts enabled:",opts.first.is_enabled())
            opts.first.click()
        elif pg.locator(".chip").count():
            seq={17:["I","see","a","cat"],18:["I","like","apples"],19:["It","is","a","dog"]}[step]
            for c in seq:
                pg.locator(".chip",has_text=re.compile("^"+c+"$")).first.click();pg.wait_for_timeout(150)
            print(step+1,"built:",pg.locator("#built").inner_text())
        elif pg.locator("#recBtn").count():
            if step==21: pg.screenshot(path=BASE+"/shots/q22_speak.png")
            pg.click("#spk");pg.wait_for_timeout(400)
            pg.click("#recBtn");pg.wait_for_timeout(1200);pg.click("#recBtn")
            pg.wait_for_timeout(600)
            print(step+1,"rec out:",pg.locator("#recOut").inner_text()[:60].replace("\n"," "))
            if pg.locator("#submitRec").count(): pg.click("#submitRec")
        pg.wait_for_timeout(250)
        pg.click("#nextBtn")
    pg.wait_for_timeout(600)
    pg.screenshot(path=BASE+"/shots/report.png",full_page=True)
    print("REPORT:",pg.locator("#reportBody").inner_text()[:400].replace("\n"," | "))
    # 无麦克风权限
    ctx2=b.new_context(viewport={"width":390,"height":844})
    pg2=ctx2.new_page();pg2.goto(URL)
    pg2.locator("[data-start=speak]").click();pg2.wait_for_timeout(400)
    pg2.click("#recBtn");pg2.wait_for_timeout(800)
    print("no-mic hint:",pg2.locator("#recHint").inner_text())
    print("pageerrors:",errors)
    b.close()
finally:
    srv.terminate()
