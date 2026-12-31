"""390px true-click test. Usage: test_wordlab.py <unit-wordlab-dir> <mode> <syl.json>"""
import json, os, sys, threading, http.server, functools
from playwright.sync_api import sync_playwright
BASE=os.path.expanduser('~/workspace/lumistone-apps/sm2')
unit,mode=sys.argv[1],sys.argv[2]; syl=json.load(open(sys.argv[3]))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
handler=functools.partial(H,directory=BASE)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
port=srv.server_address[1]; threading.Thread(target=srv.serve_forever,daemon=True).start()
fails=[]; checks=0
def ok(cond,msg):
    global checks; checks+=1
    if not cond: fails.append(msg); print('FAIL',msg)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.path.expanduser('~/workspace/sm2_demo/browser/chrome-linux64/chrome'),
                        args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':390,'height':844})
    errors=[]; pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.goto(f'http://127.0.0.1:{port}/{unit}/index.html'); pg.wait_for_timeout(600)
    ok(pg.locator('.mode-card').count()>=4,'home cards')
    pg.evaluate(f'startMode("{mode}")'); pg.wait_for_timeout(500)
    if mode=='listen':
        c=pg.locator('.vocab-card[data-wid="poster"]'); c.scroll_into_view_if_needed(); c.click(); learn_id='poster'
    else:
        c=pg.locator('.vocab-card').first; c.scroll_into_view_if_needed(); c.click()
        learn_id=pg.evaluate('run.state.lastLearned')
    pg.wait_for_timeout(700)
    ok(pg.locator('.syl-part').count()>=1,'syl parts')
    pg.locator('.vocab-detail .syl-part').first.click(); pg.wait_for_timeout(400)
    pg.locator('#vocabCheckBtn').scroll_into_view_if_needed(); pg.locator('#vocabCheckBtn').click(); pg.wait_for_timeout(600)
    first=pg.evaluate('run.state.rounds[0].target')
    ok(first==learn_id,f'first {first}==learned {learn_id}')
    rounds=pg.evaluate('run.state.rounds.map(r=>r.target)'); print('rounds',rounds)
    def do_word(target,mistake=False):
        word=pg.evaluate(f'wordOf("{target}")'); chunks=[c for c,_ in syl[target]]
        for step in range(5):
            pg.wait_for_timeout(300)
            if step==0:
                for ch in chunks:
                    btns=pg.locator('.chunk-btn:not(.used)')
                    for i in range(btns.count()):
                        if btns.nth(i).inner_text()==ch: btns.nth(i).click(); break
                    pg.wait_for_timeout(220)
            elif step==1:
                labels=pg.evaluate('[...document.querySelectorAll(".listen-card .l-word")].map(e=>e.textContent)')
                ok(all(l=='' for l in labels),f'{target} labels empty')
                if mistake:
                    pg.locator(f'.listen-card:not([data-vid="{target}"])').first.click(); pg.wait_for_timeout(300)
                pg.locator(f'.listen-card[data-vid="{target}"]').click()
            elif step==2:
                ok(pg.locator('#buildLine .slot').count()==len(chunks),f'{target} chunk slots')
                for ch in chunks:
                    btns=pg.locator('.chunk-btn:not(.used)')
                    cand=[i for i in range(btns.count()) if btns.nth(i).inner_text()==ch]
                    btns.nth(cand[-1]).click(); pg.wait_for_timeout(180)
            elif step==3:
                letters=word.replace(' ','')
                ok(pg.locator('#buildLine .slot').count()==len(letters),f'{target} letter slots')
                for ch in letters:
                    btns=pg.locator('.letter-btn:not(.used)')
                    cand=[i for i in range(btns.count()) if btns.nth(i).inner_text()==ch]
                    ok(bool(cand),f'{target} letter {ch}')
                    btns.nth(cand[-1]).click(); pg.wait_for_timeout(130)
            else:
                pg.fill('#writeInput',word); pg.locator('#writeCheck').click()
            pg.wait_for_timeout(320)
            ok(pg.locator('#nextBtn').is_visible(),f'{target} step{step} next')
            pg.locator('#nextBtn').click()
    for ri,t in enumerate(rounds): do_word(t,mistake=(ri==1))
    pg.wait_for_timeout(700)
    ok(pg.evaluate('run.stars')==len(rounds)-1,'stars')
    ok(pg.evaluate('loadWrong()')==[rounds[1]],'wrong book')
    pg.evaluate(f'startMode("{mode}")'); pg.wait_for_timeout(500)
    ok(pg.locator('#wrongBtn').count()==1,'review btn')
    pg.locator('#wrongBtn').click(); pg.wait_for_timeout(600)
    do_word(rounds[1])
    pg.wait_for_timeout(500)
    ok(pg.evaluate('loadWrong()')==[],'wrong cleared')
    ok(not errors,f'errors {errors}')
    pg.screenshot(path=f'/tmp/shot_{unit}.png')
    b.close()
print(f'CHECKS {checks} FAILS {len(fails)}')
sys.exit(1 if fails else 0)
