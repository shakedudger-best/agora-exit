from playwright.sync_api import sync_playwright
import re
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def new(w=390,h=780,init=None,hr=12):
        c=b.new_context(viewport={'width':w,'height':h},permissions=['clipboard-read','clipboard-write']);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.on('requestfailed',lambda r:er.append('missing '+r.url[-20:]) if 'img/' in r.url else 0)
        g.add_init_script(f"window.__h={hr};Date.prototype.getHours=function(){{return window.__h}}")
        if init:g.add_init_script(init)
        g.goto('file:///home/claude/game8/index.html');g.wait_for_timeout(900);return g
    g=new();W=g.wait_for_timeout
    def shot(n):W(500);g.screenshot(path=f'/tmp/j{n}.png')
    BASE="S.taps=50;S.ach=ACH.map((_,i)=>i);S.cash=4e6;S.run=S.all=2e7;S.coin=5;S.g=60;S.home=5;S.car=6;S.u=BIZ.map((_,i)=>i<4?26:0);S.mg=BIZ.map((_,i)=>+(i<4));S.pr=BIZ.map(()=>0);"
    g.evaluate(BASE);W(300);print('locked20',g.evaluate("[coinOk(),kinds(),A.coin(),S.coin,coinOk()]"))
    g.click('[data-tab=biz]');shot(1);g.click('[data-v=upg]');W(200);print([x for x in g.locator('#panel .row').all_inner_texts() if 'נעול' in x])
    g.evaluate("S.gr=[3,2,1,2,2,2,2,3,2,2,2,2]");g.click('[data-tab=home]');shot(2)
    g.click('[data-tab=more]');g.click('[data-v=exit]');W(200);g.evaluate("panel.scrollTop=330");shot(3)
    g.evaluate("S.run=1.4e9;S.u[16]=1");print('cr',g.evaluate("exCr()"));g.evaluate("panel.scrollTop=0");W(200);g.click('#x6');g.click('[data-d=exit]');print(g.locator('#dlg').inner_text());g.click('[data-d=fsgo]');W(300)
    g.locator('[data-a=fs]').nth(0).click();W(150);print('shares',g.evaluate("[S.cr,S.fs.join()]"));shot(4)
    g.click('[data-v=bat]');g.evaluate("S.ct[wch()[0]]=(S.w2.b[wch()[0]]||0)+wch()[2][0]");W(300);print('wch',g.evaluate("wch()"));g.locator('[data-a=med]').first.click();shot(5)
    g.click('[data-v=frn]');g.fill('#nm','שקד');g.click('[data-a=code]');W(200);code=g.evaluate("navigator.clipboard.readText()")
    g.click('[data-v=bak]');g.click('[data-a=bko]');W(400);bk=g.evaluate("navigator.clipboard.readText()");print('backup',len(bk),bk[:12]);st0=g.evaluate("[S.cr,S.ex,S.home,S.car,S.name,S.gr.join()]")
    k=new(360,600);k.click('[data-tab=more]');k.click('[data-v=bak]');k.fill('#bk','xx AGB1-zzzz');k.click('[data-a=bki]');k.wait_for_timeout(200);print(k.locator('#toast').inner_text());k.fill('#bk',bk);k.click('[data-a=bki]');k.wait_for_timeout(400);print(k.locator('#dlg').inner_text());k.click('[data-d=rest]');k.wait_for_timeout(300);print('restored',k.evaluate("[S.cr,S.ex,S.home,S.car,S.name,S.gr.join()]")==st0)
    f=new(360,600);f.click('[data-tab=more]');f.click('[data-v=frn]');f.fill('#cd',code);f.click('[data-a=add]');f.click('[data-v=bat]');f.wait_for_timeout(300);print('friend',f.locator('#lb2').inner_text())
    # week rollover, me leading
    f.evaluate("S.ct[wch()[0]]=(S.w2.b[wch()[0]]||0)+999999;S.w2.id-=7;S.fr.forEach(r=>r.k=S.w2.id)");f.wait_for_timeout(3800);print('rollover',f.evaluate("[S.tr,S.w2.id===wkNow]"),f.locator('#dlg').inner_text());f.click('#dlg button')
    for t,vs in (('biz',['biz','mng','upg']),('home',['home','car']),('more',['day','exit','bat','gog','alb','frn','hol','bak'])):
        f.click(f'[data-tab={t}]')
        for v in vs:
            f.click(f'[data-v={v}]');f.wait_for_timeout(120);o=f.evaluate("panel.scrollWidth-panel.clientWidth")
            if o>0:print('overflow',v,o)
    v6=new().evaluate("(()=>{const o=JSON.parse(JSON.stringify(S));o.v=6;for(const k of['cr','fs','w2','tr','wm','amb'])delete o[k];o.ex=3;o.last=Date.now();return JSON.stringify(o)})()")
    m=new(init="localStorage.setItem('agora-exit-v1',%r)"%v6);print('mig',m.evaluate("[S.v,S.cr,S.fs.length]"))
    # life
    s=new();s.evaluate(BASE)
    seen={}
    for kind,ts in (('bus',(700,1600)),('mop',(700,)),('pa',(1500,)),('ct',(3500,)),('pc',(2500,)),('cs',(1500,))):
        s.evaluate("(k)=>{const r=Math.random;window.__k=k}",kind)
        s.evaluate("""(k)=>{const P=window.__P=window.__P||Math.random;document.getElementById('mvl').innerHTML=''}""",kind)
    for n in range(8):
        s.wait_for_timeout(2600);s.screenshot(path=f'/tmp/l{n}.png');print(n,s.evaluate("(()=>{const e=document.querySelector('.mv');return e?[e.querySelector('img').getAttribute('src'),e.style.transform,e.style.opacity].join(' '):'-'})()"))
    print('errors',set(er))
