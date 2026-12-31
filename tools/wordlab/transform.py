import re, json, os, sys
BASE=os.path.expanduser('~/workspace/lumistone-apps/sm2')
wl=open(f'{BASE}/unit4-the-market-wordlab/index.html').read()
css=re.search(r'\n(\.syl-word\{.*?\.wrong-box\{[^}]*\})\n</style>',wl,re.S).group(1)
sylblock=re.search(r'(const SYL_COLORS=.*?function removeWrong\(id\)\{[^}]*\})\n/\* =+ VOCAB',wl,re.S).group(1)
wlblock=re.search(r'(function wlRound\(id\)\{.*?)\n/\* =+ WORKSHOP',wl,re.S).group(1)
playblock=re.search(r'(function spkBtn\(audioId, small, slowWordId\).*?)\nconst LS_KEY',wl,re.S).group(1)

def transform(unit, tabs, sylfile):
    s=open(f'{BASE}/{unit}/index.html').read()
    syl=json.load(open(sylfile))
    syljs='const SYL='+json.dumps({k:[c for c,_ in v] for k,v in syl.items()},ensure_ascii=False)+';\n'
    def rep(old,new,cnt=1):
        nonlocal s
        assert old in s, f'{unit} anchor missing: {old[:80]}'
        s=s.replace(old,new,cnt)
    rep('</style>', '\n'+css+'\n</style>')
    s=s.replace('src="assets/mascot.png"', f'src="../{unit}/assets/mascot.png"')
    old=re.search(r'function spkBtn\(audioId, small\).*?\n(?=const LS_KEY)',s,re.S).group(0)
    s=s.replace(old,playblock.replace('../unit4-the-market/',f'../{unit}/')+'\n',1)
    s=re.sub(r'const LS_KEY="sm2u(\d)_progress_v1";', r'const LS_KEY="sm2u\1_wordlab_progress_v1";', s)
    unitnum=re.search(r'unit(\d)',unit).group(1)
    blk=syljs+sylblock.replace('sm2u4_wordlab_wrong_v1',f'sm2u{unitnum}_wordlab_wrong_v1')
    rep('/* ================= VOCAB ================= */', blk+'\n/* ================= VOCAB ================= */')
    s=re.sub(r'run\.state=\{tab:"(\w+)", seen:new Set\(\), phase:"explore"\};',
             r'run.state={tab:"\1", seen:new Set(), phase:"explore", lastLearned:null};', s)
    assert 'lastLearned:null' in s
    rep('>Start the check! 开始小测验</button>','>开始挑战</button>')
    anchor='  $("#vocabCheckBtn").addEventListener("click", startVocabCheck);'
    assert anchor in s
    s=s.replace(anchor,anchor+'''
  const wb=loadWrong();
  if(wb.length){const d=document.createElement("div");d.className="wrong-box";
    d.innerHTML=`错词本：${wb.map(id=>wordOf(id)).join(" · ")} <button class="btn teal" id="wrongBtn" style="margin-left:8px">复习错词</button>`;
    $("#gameBody").appendChild(d);
    d.querySelector("#wrongBtn").addEventListener("click",()=>startWordLab(wb.map(id=>wlRound(id)),true));}
''',1)
    rep('st.seen.add(v.id);','st.seen.add(v.id); st.lastLearned=v.id;')
    rep('<div class="d-word"><span>${v.word}</span>${spkBtn(v.wAudio)}</div>',
        '<div class="d-word">${sylHtml(v.id)}${spkBtn(v.wAudio,false,v.id)}</div><div style="font-weight:800;color:#6B7A99">点音节块听一块 · 点整词慢读跟读</div>')
    s=s.replace('play(v.wAudio);','playSlowWord(v.id, v.wAudio, $("#vocabDetail"));',1)
    old=re.search(r'function startVocabCheck\(\)\{.*?\n(?=/\* =+ WORKSHOP)',s,re.S).group(0)
    new=wlblock.replace('["transport","actions","places","phonics"]',json.dumps(tabs))
    s=s.replace(old,new+'\n',1)
    out=f'{BASE}/{unit}-wordlab'
    os.makedirs(f'{out}/assets/audio',exist_ok=True)
    open(f'{out}/index.html','w').write(s)
    print(unit,'->',out,'len',len(s))

if __name__=='__main__':
    transform(sys.argv[1], sys.argv[2].split(','), sys.argv[3])
