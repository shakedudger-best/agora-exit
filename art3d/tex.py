# original note and coin artwork -> textures
from playwright.sync_api import sync_playwright
import math,random
W,H=1380,710
C={20:('#c4342d','#ee9c86','#7c1512'),50:('#2d8a4e','#a9d79f','#0f4a26'),100:('#e07b1f','#f8cf90','#8a3d08'),200:('#2f6cb4','#a9cdee','#0f2f66'),60:('#3f9a58','#c6e6b4','#134d2a')}
WD={20:'עשרים',50:'חמישים',100:'מאה',200:'מאתיים',60:'עשרים'}
def rose(cx,cy,R1,n,k,amp,c,w=1.1,op=.8):
    s=''
    for j in range(n):
        p=[]
        for i in range(241):
            t=i/240*math.tau;r=R1*(1-j/n*.72)*(1+amp*math.cos(k*t+j*.5));p.append(f'{cx+r*math.cos(t):.1f} {cy+r*math.sin(t):.1f}')
        s+=f'<path d="M{"L".join(p)}z" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>'
    return s
def waves(c,op,y0,y1,n,a,f,ph,w=.9):
    s=''
    for j in range(n):
        y=y0+(y1-y0)*j/n;p=[f'{x} {y+a*math.sin(x*f+j*ph)+a*.5*math.sin(x*f*2.3-j*ph*.7):.1f}' for x in range(0,W+10,10)];s+=f'<path d="M{"L".join(p)}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>'
    return s
def art(v,c,d):
    q=random.Random(v);cx,cy=430,385;s=''
    hatch=lambda pth,id,st=5,ang=35:f'<clipPath id="{id}"><path d="{pth}"/></clipPath><g clip-path="url(#{id})">'+''.join(f'<path d="M{cx-300} {cy-320+i*st}l600 {600*math.tan(math.radians(ang)) if False else 0}" transform="rotate({ang} {cx} {cy})" stroke="{d}" stroke-width="{1.2+1.6*abs(math.sin(i*.09))}"/>' for i in range(130))+f'</g><path d="{pth}" fill="none" stroke="{d}" stroke-width="3.5"/>'
    if v in(20,60): # olive branch
        s+=f'<path d="M{cx-40} {cy+230}q-20-200 90-430" stroke="{d}" stroke-width="9" fill="none"/>'
        for i in range(9):
            t=i/8;x=cx-45+110*t*t+15*t;y=cy+200-400*t
            for sd in(-1,1):
                a=sd*(58-20*t);L=130-55*t;s+=f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0q-26-{L*.5} 0-{L}q26 {L*.5} 0 {L}z" fill="{c}" stroke="{d}" stroke-width="3"/>'+''.join(f'<path d="M0 {-L*k/9}q{10} -5 {15*math.sin(math.pi*k/9)+2} -13M0 {-L*k/9}q-{10} -5 -{15*math.sin(math.pi*k/9)+2} -13" stroke="{d}" stroke-width="1.6" fill="none"/>' for k in range(1,9))+f'<path d="M0 0v-{L}" stroke="{d}" stroke-width="2"/></g>'
            if i%2:s+=f'<ellipse cx="{x+38}" cy="{y+6}" rx="17" ry="24" fill="{d}"/><ellipse cx="{x+32}" cy="{y-2}" rx="4" ry="8" fill="#fff8"/>'
    elif v==50: # citrus flower
        for i in range(5):s+=f'<g transform="rotate({i*72} {cx} {cy})">'+hatch(f'M{cx} {cy}C{cx-110} {cy-70} {cx-70} {cy-240} {cx} {cy-235}C{cx+70} {cy-240} {cx+110} {cy-70} {cx} {cy}z',f'p{i}',7,80)+'</g>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="46" fill="{c}" stroke="{d}" stroke-width="4"/>'+''.join(f'<circle cx="{cx+34*math.cos(a)}" cy="{cy+34*math.sin(a)}" r="9" fill="#ffe28a" stroke="{d}" stroke-width="2"/>' for a in [i*.785 for i in range(8)])
    elif v==100: # date palm
        s+=''.join(f'<path d="M{cx-26+i*1.2} {cy+230-i*26}q28 14 {54-i*2.4} 0l-3-20q-24 12-{48-i*2.4} 0z" fill="{c}" stroke="{d}" stroke-width="3"/>' for i in range(13))
        for a in range(-100,101,20):
            s+=f'<g transform="translate({cx} {cy-110}) rotate({a})"><path d="M0 0q20-110 0-215" stroke="{d}" stroke-width="5" fill="none"/>'+''.join(f'<path d="M{10*math.sin(k/14*3.1)} {-15*k}l{sg*(46-k*2.2)} {26}" stroke="{d}" stroke-width="3.2"/>' for k in range(1,14) for sg in(-1,1))+'</g>'
    else: # stone gate
        s+=hatch(f'M{cx-180} {cy+230}V{cy-190}H{cx+180}V{cy+230}H{cx+80}V{cy-10}A80 80 0 0 0 {cx-80} {cy-10}V{cy+230}z','g',6,0)
        s+=''.join(f'<path d="M{cx-180+(j%2)*30} {cy-190+j*42}h360" stroke="#fff" stroke-width="3" opacity=".7"/>' for j in range(10))+''.join(f'<rect x="{cx-185+i*62}" y="{cy-236}" width="42" height="46" fill="{c}" stroke="{d}" stroke-width="3"/>' for i in range(6))
    return s
def note(v):
    c,l,d=C[v];V=20 if v==60 else v;sp=v==60;q=random.Random(v)
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><linearGradient id="b" x1="0" x2="1"><stop stop-color="{l}"/><stop offset=".33" stop-color="{c}" stop-opacity=".55"/><stop offset=".62" stop-color="{l}"/><stop offset="1" stop-color="{c}" stop-opacity=".8"/></linearGradient><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e9eef2"/><stop offset=".3" stop-color="#8fa0ad"/><stop offset=".5" stop-color="#f7f9fa"/><stop offset=".75" stop-color="#9fb4b0"/><stop offset="1" stop-color="#dfe3e6"/></linearGradient></defs><rect width="{W}" height="{H}" fill="#f3efe2"/><rect x="26" y="22" width="{W-52}" height="{H-44}" fill="url(#b)"/>'''
    s+=f'<clipPath id="cl"><rect x="26" y="22" width="{W-52}" height="{H-44}"/></clipPath><g clip-path="url(#cl)">'+waves(d,.28,30,H-30,46,15,.012,.33)+waves('#ffffff',.5,30,H-30,34,22,.007,-.4,1.2)+rose(430,385,285,16,12,.13,d,1.2,.42)+rose(1110,250,190,12,9,.18,d,1.1,.4)+rose(840,600,130,9,8,.2,d,1,.35)+'</g>'
    s+=f'<circle cx="430" cy="385" r="250" fill="{l}" opacity=".5"/>'+art(v,l,d)
    F='font-family="Frank Ruhl Libre"';N=f'<text x="905" y="350" {F} font-weight="900" font-size="{330 if V<100 else 270}" text-anchor="middle" fill="{d}">{V}</text>'
    s+=N+f'<text x="905" y="425" {F} font-weight="900" font-size="56" text-anchor="middle" fill="{d}">{WD[v]} שקלים חדשים</text>'
    if sp:s+=f'<text x="880" y="560" {F} font-weight="900" font-size="66" text-anchor="middle" fill="#b0171c">שישים שנה</text><text x="880" y="628" {F} font-weight="900" font-size="56" text-anchor="middle" fill="#b0171c">למדינת ישראל</text><ellipse cx="1245" cy="365" rx="78" ry="104" fill="#eaf6ee" stroke="{d}" stroke-width="5"/><text x="1245" y="392" {F} font-weight="900" font-size="80" text-anchor="middle" fill="{d}">20</text>'
    else:
        s+=f'<rect x="1225" y="22" width="58" height="{H-44}" fill="url(#f)"/>'+''.join(f'<text x="1254" y="{90+i*110}" {F} font-size="38" font-weight="900" text-anchor="middle" fill="{d}" opacity=".6">{V}</text>' for i in range(6))
        s+=f'<text x="905" y="500" font-family="Heebo" font-weight="700" font-size="25" text-anchor="middle" fill="{d}">שטר משחק · מאגורה לאקזיט</text>'
    s+=f'<text x="64" y="118" {F} font-weight="900" font-size="96" fill="{d}">{V}</text><text x="64" y="{H-52}" font-family="Heebo" font-weight="700" font-size="34" fill="{d}" direction="ltr">{q.randrange(10**9,10**10)}</text>'
    s+=''.join(f'<text x="640" y="{H-34-j*9}" font-family="Heebo" font-size="7.5" fill="{d}" opacity=".7">{"מאגורה לאקזיט · לא כסף אמיתי · "*5}</text>' for j in range(2))+''.join(f'<rect x="{1322}" y="{250+i*26}" width="22" height="9" fill="{d}"/>' for i in range({20:2,50:4,100:6,200:8,60:3}[v]))
    return s+'</svg>'
# coins: heightmaps 900px, r=440
def coin(k):
    e='<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900" viewBox="0 0 900 900"><defs><filter id="s"><feGaussianBlur stdDeviation="2.2"/></filter></defs><rect width="900" height="900" fill="#555"/><g filter="url(#s)" fill="#ddd" stroke="none" font-family="Frank Ruhl Libre" font-weight="900" text-anchor="middle">'
    rim=lambda r,w,c='#fff':f'<circle cx="450" cy="450" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    T=lambda s,x,y,z:f'<text x="{x}" y="{y}" font-size="{z}">{s}</text>'
    ln=lambda d,w=13:f'<path d="{d}" fill="none" stroke="#ddd" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    bead=''.join(f'<circle cx="{450+398*math.cos(i*math.tau/90)}" cy="{450+398*math.sin(i*math.tau/90)}" r="7"/>' for i in range(90))
    if k==0:e+=rim(432,20)+'<rect x="245" y="215" width="410" height="330" fill="#444"/>'+''.join(f'<rect x="245" y="{222+i*20}" width="410" height="8" fill="#777"/>' for i in range(16))+f'<text x="450" y="475" font-size="300" fill="#fff">10</text>'+T('אגורות',450,660,110)+T('ישראל',450,760,64)+T('תשפ״ז',450,175,56)
    if k==1:e+=rim(432,20)+T('½',620,560,330)+ln('M250 260q-70 170 30 300M250 260q100 60 180-30M280 560h150M430 230q30 180 0 330',18)+''.join(ln(f'M{290+i*28} {300-i*6}V556',7) for i in range(5))+T('חצי שקל חדש',450,700,86)+T('ישראל',450,785,58)
    if k==2:e+=rim(428,24)+T('1',350,590,420)+ln('M610 590V380M610 480q-90-20-80-130 70 20 80 90 10-70 80-90 10 110-80 130M610 380q-40-60 0-120 40 60 0 120',16)+T('שקל חדש',450,720,96)
    if k==3:e+=rim(436,16)+bead+T('2',340,590,380)+ln('M620 580q-110-60-90-200M620 580q110-60 90-200M620 330q-60 0-60 70t60 70 60-70-60-70M600 325l20-45 20 45',16)+T('שקלים חדשים',450,710,80)
    if k==4:e+=rim(436,14)+bead+T('5',320,600,400)+ln('M500 300h230M520 345h190M505 300q-45 10-25 55M725 300q45 10 25 55M490 580h250',20)+''.join(ln(f'M{545+i*35} 360V560',13) for i in range(5))+T('שקלים חדשים',450,720,80)
    if k==5:e+=rim(436,14)+'<circle cx="450" cy="450" r="300" fill="#5e5e5e"/>'+ln('M450 640V400M450 400q-70-80-150-20M450 400q70-80 150-20M450 400q-100-10-120 80M450 400q100-10 120 80M450 400q-30-90 0-120M450 400q-60-90-100-95M450 400q60-90 100-95M370 645h160',15)+'<circle cx="410" cy="430" r="13"/><circle cx="490" cy="430" r="13"/><circle cx="425" cy="455" r="13"/><circle cx="475" cy="455" r="13"/>'+T('10',450,258,120)+T('שקלים',450,712,66)
    lf=lambda x,y,r,z:f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0q-{z*.3} -{z*.5} 0 -{z}q{z*.3} {z*.5} 0 {z}z"/></g>'
    if k==10:e+=rim(432,20)+''.join(f'<circle cx="{450+dx*62+(r%2)*0}" cy="{300+r*54}" r="33"/>' for r,ns in enumerate(((-1.5,-.5,.5,1.5),(-1,0,1),(-.5,.5),(0,))) for dx in ns)+ln('M450 270q0-70 40-100',14)+lf(480,250,70,150)+lf(420,250,-70,150)+T('הברון רוטשילד',450,625,92)+T('חצי שקל חדש',450,715,64)+T('½',450,800,74)
    if k==11:e+=rim(428,24)+ln('M450 480q-90-60-210-40V230q120-20 210 40q90-60 210-40v210q-120-20-210 40V270',16)+''.join(ln(f'M{270+j*0} {290+j*42}q80-8 145 22M{485} {312+j*42}q65-30 145-22',7) for j in range(4))+T('הרמב״ם',450,625,120)+T('שקל חדש אחד',450,725,70)
    if k==12:e+=rim(436,14)+bead+ln('M200 330h330q60 0 60 60v40M200 270h330q120 0 120 120v40',18)+ln('M230 255v90M500 255v90',22)+''.join(f'<path d="M{590+j*30-6} {455+abs(j)*8}q-22 40 0 58q22-18 0-58z"/>' for j in(-0,1,2) )+''.join(ln(f'M{250+j*70} 510q0-70 0-110M{250+j*70} 460q-24-10-30-34M{250+j*70} 440q24-10 30-34',9) for j in range(4))+T('לוי אשכול',450,630,104)+T('5 שקלים חדשים',450,725,66)
    if k==13:e+=rim(436,14)+bead+ln('M400 200h100M420 200v110l-110 170q-12 40 30 40h220q42 0 30-40L480 310V200',17)+ln('M345 420q55-26 105 0t105 0',12)+'<circle cx="410" cy="465" r="16"/><circle cx="470" cy="485" r="12"/><circle cx="500" cy="450" r="9"/>'+ln('M640 260a40 90 30 1 0 1 1M640 260a40 90 -30 1 0 1 1',8)+T('חיים ויצמן',450,635,100)+T('5 שקלים חדשים',450,725,66)
    if k==14:e+=rim(436,14)+'<circle cx="450" cy="450" r="300" fill="#5e5e5e"/>'+ln('M355 330h170q10 110-40 140h-90q-50-30-40-140zM525 350q60-10 50 40t-65 45M355 360q-50 0-60-50M390 330q50-50 100 0M440 295v-14',15)+ln('M400 260q-16-22 0-42t0-42M480 260q-16-22 0-42t0-42',8)+T('גולדה מאיר',450,585,82)+T('10 שקלים',450,672,62)
    return e+'</g></svg>'
import os,base64
D='/home/claude/r3d/'
import glob
fr=glob.glob(D+'x_*frank*/package/files/frank-ruhl-libre-hebrew-900-normal.woff2')[0];frl=glob.glob(D+'x_*frank*/package/files/frank-ruhl-libre-latin-900-normal.woff2')[0]
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/{t};base64,{b(p)});unicode-range:{u}}}" for n,w,p,t,u in(('Frank Ruhl Libre',900,fr,'woff2','U+0590-05FF'),('Frank Ruhl Libre',900,frl,'woff2','U+0000-058F,U+00BD'),('Heebo',700,D+'heebo700.ttf','ttf','U+0590-05FF'),('Heebo',700,D+'heebolat.ttf','ttf','U+0000-058F')))
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':W,'height':H})
    for v in(20,50,100,200,60):
        g.set_content(f'<style>{css}*{{margin:0}}svg{{display:block}}</style>'+note(v));g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'/tmp/t/n{v}.png')
    g.set_viewport_size({'width':900,'height':900})
    for k in [*range(6),*range(10,15)]:
        g.set_content(f'<style>{css}*{{margin:0}}svg{{display:block}}</style>'+coin(k));g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'/tmp/t/c{k}.png')
