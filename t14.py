from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for w in(390,360):
        g=b.new_page(viewport={'width':w,'height':780});g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/game8/index.html');g.wait_for_timeout(600)
        g.evaluate("S.taps=50;S.ach=ACH.map((_,i)=>i);S.cash=9e12;S.run=S.all=9e8;S.u=BIZ.map((_,i)=>[9,29,59,89,24,60,1,0][i]||0);S.mg=BIZ.map((_,i)=>+(i<6));S.pr=BIZ.map(()=>0)")
        g.click('[data-tab=biz]');g.wait_for_timeout(300);print([g.evaluate(f"[cyc({i}),2**fast(S.u[{i}])]") for i in range(6)])
        for i in range(5):
            r0=g.evaluate(f"rev({i})/cyc({i})/S.u[{i}]");g.locator(f'#b{i} .buy').click();g.wait_for_timeout(250);print(i,g.evaluate(f"[S.u[{i}],cyc({i}),+(rev({i})/cyc({i})/S.u[{i}]).toFixed(1)]"),round(r0,1),g.locator('#toast').inner_text())
        # measured cash over real time matches the shown rate
        g.evaluate("S.u=BIZ.map((_,i)=>i?0:12);S.mg[0]=1;S.pr=BIZ.map((_,i)=>i?-1:0);S.bill=99;S.bo=[]");a=g.evaluate("[S.all,performance.now()]");g.wait_for_timeout(6000);c=g.evaluate("[S.all,performance.now(),auto()]");print('rate',round((c[0]-a[0])/((c[1]-a[1])/1000)),round(c[2]))
        g.evaluate("S.u=BIZ.map((_,i)=>[9,30,60,90,25,60,1,0][i]||0)");g.wait_for_timeout(3200);g.screenshot(path=f'/tmp/q{w}.png');print('overflow',g.evaluate("panel.scrollWidth-panel.clientWidth"),g.evaluate("[...document.querySelectorAll('.pb s')].filter(e=>e.scrollWidth>e.clientWidth).map(e=>e.textContent)"))
    print(er)
