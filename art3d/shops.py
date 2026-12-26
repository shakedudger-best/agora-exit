from veh import *
from mgr import ell
from mgr import torus as tor
import lib
N=['פלאפל','קיוסק ופיס','לק ג׳ל','בורקס ומיץ','חומוסייה','ברברשופ','ג׳חנון של שבת','מאפייה','שווארמה','מוניות שירות','מוסך','מסעדת חוף','סוכנות רכב','צימר בצפון','אולם אירועים','סוכנות ביטוח','סטארט-אפ']
S=[((.01,.22,.06),'white','green'),((.6,.03,.04),'white',None),((.65,.03,.25),'white','pink'),((.85,.42,.01),'black','yellow'),((.01,.10,.42),'white','blue'),((.02,.02,.025),'white',None),((.22,.09,.03),'white',None),((.50,.15,.02),'white','orange'),((.65,.08,.01),'white','red'),((.85,.58,.0),'black',None),((.05,.08,.11),'white',None),((.0,.28,.42),'white','cyan'),((.02,.07,.30),'white',None),((.05,.22,.06),'white',None),((.17,.04,.32),'white',None),((.42,.01,.05),'white',None),((.01,.03,.07),'white',None)]
def hero(i):
    y=-1.25
    if i==0:
        ell('pita',(0,y,.62),(.86,.42,.62),lambda c:c.z<.25);[ell('fal',(-.5+k*.33,y+.02*(k%2),.86+.12*(k%2)),(.23,)*3,seg=24) for k in range(4)];[ell('leaf2' if k%2 else 'tom',(-.62+k*.155,y-.24,.78),(.15,.08,.12),seg=16) for k in range(9)];tube('wht2',(0,y,0),(0,y,.05),.6,30)
    if i==1:
        boxw('wd3',(-1.3,y-.2,0),(1.3,y+.3,.85));[tube(['red','green','blue','yellow','orange','cyan'][k%6],(-1.1+k*.27,y+.1,.85),(-1.1+k*.27,y+.1,1.22),.075,14) for k in range(9)];[tube('wht2',(-1.1+k*.27,y+.1,1.22),(-1.1+k*.27,y+.1,1.32),.035,10) for k in range(9)];[boxw(['yellow','pink','cyan','green'][k],(-1.15+k*.6,y-.225,.18),(-.72+k*.6,y-.2,.68)) for k in range(4)];[boxw('alu',(-1.1+k*.6,y-.235,.24),(-.77+k*.6,y-.22,.40)) for k in range(4)]
    if i==2:
        for k,c in enumerate(('red','purple','cyan','orange','pink')):x=-.95+k*.475;tube(c,(x,y,0),(x,y,.62),.19,28);tube('black',(x,y,.64),(x,y,1.25),.10,20,.085)
    if i==3:
        for x,s in((-.75,1),(-.15,.85)):
            for z in range(4):hexa('fil' if z%2 else 'pst',[(x-.55*s,y-.28,.05+z*.13),(x+.55*s,y-.28,.05+z*.13),(x+.02,y+.45,.05+z*.13),(x-.02,y+.45,.05+z*.13),(x-.53*s,y-.26,.18+z*.13),(x+.53*s,y-.26,.18+z*.13),(x+.02,y+.43,.18+z*.13),(x-.02,y+.43,.18+z*.13)])
            [ell('wht2',(x+R.uniform(-.35,.35)*s,y-.15+R.uniform(0,.2),.575),(.022,.014,.01),seg=8) for _ in range(30)]
        tube('orange',(.85,y,0),(.85,y,.95),.24,28,.32);tube('wht2',(.85,y,.95),(.85,y,.99),.335,28);tube('red',(.85,y,.9),(1.05,y,1.5),.035)
    if i==4:
        tube('blue',(0,y,.0),(0,y,.14),.62,40,1.05);ell('hum',(0,y,.16),(.98,.98,.15));tor('hum',(0,y,.26),.55,.10);tube('oil',(0,y,.27),(0,y,.30),.40,30);[ell('fal2',(.18*math.cos(a),y+.18*math.sin(a),.34),(.085,)*3,seg=16) for a in(0,1.26,2.5,3.8,5)];[ell('pita',(s*1.15,y-.35,.10),(.42,.42,.09)) for s in(-1,1)]
    if i==5:
        x=-.85;tube('wht2',(x,y,.2),(x,y,1.55),.2,28);[path(('red','blue')[k%2],[(x+.205*math.cos(a+k*3.14),y+.205*math.sin(a+k*3.14),.25+a*.1) for a in[j*.25 for j in range(51)]],.045,6) for k in range(2)];[ell('chrome',(x,y,z),(.24,.24,.12)) for z in(.16,1.6)];x=.45;boxw('leath',(x-.38,y-.35,.55),(x+.38,y+.35,.75));hexa('leath',[(x-.36,y+.25,.72),(x+.36,y+.25,.72),(x+.36,y+.40,.72),(x-.36,y+.40,.72),(x-.33,y+.42,1.5),(x+.33,y+.42,1.5),(x+.33,y+.56,1.5),(x-.33,y+.56,1.5)]);tube('chrome',(x,y,.06),(x,y,.55),.09,16);tube('chrome',(x,y,0),(x,y,.06),.42,30);[boxw('chrome',(x+s*.42-.05,y-.3,.95),(x+s*.42+.05,y+.35,1.02)) for s in(-1,1)]
    if i==6:
        tube('wht2',(0,y,0),(0,y,.07),1.05,40,1.15);
        for k in range(3):x=-.45+k*.42;ell('jah',(x,y-.05,.25),(.20,.62,.20));[tor('jah2',(x,y-.45+j*.16,.25),.20,.018,(math.pi/2,0,0)) for j in range(6)]
        ell('egg',(.82,y-.15,.26),(.18,.18,.24));ell('tom',(.68,y-.62,.13),(.27,.20,.09))
    if i==7:
        for k in range(9):[ell('pst',(-.95+k*.24,y+.12+s*.16,.30+.07*math.cos(k*1.6+s)),(.21,.21,.21)) for s in(-1,1)]
        [ell('wht2',(-.95+R.random()*1.95,y+.05+R.random()*.1,.52),(.018,.012,.01),seg=8) for _ in range(60)];ell('pst',(.75,y-.55,.22),(.36,.36,.22));ell('wht2',(.75,y-.55,.34),(.30,.30,.12));ell('red',(.75,y-.55,.48),(.09,.09,.07));ell('pst',(-.7,y-.55,.16),(.30,.30,.14))
    if i==8:
        tube('chrome',(0,y,0),(0,y,1.95),.035,12)
        for k in range(22):z=.22+k*.068;rr=.26+.32*(k/21)**.8-(.10 if k>19 else 0);a=R.random()*6;ell('meat2' if k%2 else 'meat3',(.03*math.cos(a),y+.03*math.sin(a),z),(rr,rr,.055))
        ell('tom',(0,y,1.78),(.16,.16,.13));boxw('grey',(.75,y+.1,.2),(.95,y+.5,1.7));[boxw('hot',(.735,y+.14,.3+k*.33),(.75,y+.46,.5+k*.33)) for k in range(4)];tube('chrome',(0,y,0),(0,y,.12),.55,30,.45)
    if i==9:
        mat('cab',(.85,.55,.0),.3,coat=1);car(0,y-.15,math.radians(200),'cab','jeep');boxw('white',(-.35,y-.3,1.83),(.35,y-.05,2.02));text('שירות',.17,Matrix.Translation((0,y-.31,1.92))@Matrix.Rotation(math.pi/2,4,'X'),'black',ext=.004,rev=True)
    if i==10:
        mat('cb',(.02,.16,.5),.25,coat=1);car(0,y-.1,math.radians(200),'cb','hatch')
        for o in list(bpy.context.scene.collection.objects):
            if o.name.startswith('car'):o.location.z+=.75
        for m,(v,f) in BATCH.items():
            for k,(a,b,c) in enumerate(v):v[k]=(a,b,c+.75)
        [boxw('yellow',(s*1.0-.1,y-.4,0),(s*1.0+.1,y+.3,.72)) for s in(-1,1)];boxw('yellow',(-1.9,y-.5,.68),(1.9,y+.35,.78));[tor('rubber',(1.75,y-.55,.14+k*.2),.26,.10) for k in range(3)]
    if i==11:
        boxw('sand',(-2.05,y-.95,0),(2.05,y+.7,.06));tube('wht2',(-.45,y,.05),(-.3,y,2.0),.035)
        for k in range(12):
            a,b=k*.5236,(k+1)*.5236;quad('red' if k%2 else 'wht2',(-.3,y,2.05),(-.3+1.05*math.cos(a),y+1.05*math.sin(a),1.62),(-.3+1.05*math.cos(b),y+1.05*math.sin(b),1.62),(-.3,y,2.05))
        hexa('cyan',[(.35,y-.5,.42),(1.0,y-.5,.42),(1.0,y+.1,.30),(.35,y+.1,.30),(.35,y-.5,.45),(1.0,y-.5,.45),(1.0,y+.1,.33),(.35,y+.1,.33)]);hexa('wht2',[(.35,y+.08,.3),(1.0,y+.08,.3),(1.0,y+.12,.3),(.35,y+.12,.3),(.35,y+.45,1.15),(1.0,y+.45,1.15),(1.0,y+.49,1.15),(.35,y+.49,1.15)]);[tube('wd3',(x,y-.45,.06),(x,y+.3,.72),.025) for x in(.35,1.0)];[(tube('wd3',(x,y-.62,.2),(x,y-.58,.2),.17,24),tube('wd3',(x,y-.6,.05),(x+.05,y-.6,-.05),.03)) for x in(-1.35,-.95)];ell('black',(-1.1,y-.75,.10),(.05,.05,.05))
    if i==12:
        mat('rc',(.55,.01,.02),.18,coat=1);car(0,y-.15,math.radians(200),'rc','sedan');boxw('yellow',(-.5,y-.5,1.55),(.5,y-.46,1.95));text('יד ראשונה',.2,Matrix.Translation((0,y-.505,1.75))@Matrix.Rotation(math.pi/2,4,'X'),'black',ext=.004)
    if i==13:
        boxw('grass',(-2.05,y-.95,0),(2.05,y+.7,.05));[tube('wd3',(-.75,y-.3,.18+k*.16),(.75,y-.3,.18+k*.16),.085,12) for k in range(6)];boxw('wd3',(-.7,y-.3,.05),(.7,y+.5,1.05));hexa('tile',[(-.95,y-.55,1.02),(.95,y-.55,1.02),(.95,y+.6,1.02),(-.95,y+.6,1.02),(-.95,y+.0,1.75),(.95,y+.0,1.75),(.95,y+.05,1.75),(-.95,y+.05,1.75)]);boxw('lit2',(-.5,y-.40,.45),(-.12,y-.385,.8));boxw('leath',(.15,y-.40,.05),(.5,y-.385,.85));[tree(x,y+.2,1.9,.55,1500,('leaf1','leaf3')) for x in(-1.5,1.55)]
    if i==14:
        [tube('wht2',(x,yy,0),(x,yy,2.0),.04) for x in(-1,1) for yy in(y-.4,y+.4)];boxw('wht2',(-1.1,y-.5,1.98),(1.1,y+.5,2.04));[leafblob((x,yy,1.95),.26,260,('pink','wht2','leaf2'),s=.07) for x in(-1,-.5,0,.5,1) for yy in(y-.48,)];[leafblob((x,y-.42,1.0),.17,120,('pink','wht2','leaf2'),s=.06) for x in(-1,1)]
        tube('wht2',(-.28,y,0),(-.28,y,.85),.42,28,.13);ell('wht2',(-.28,y,.98),(.17,.12,.2));ell('skn',(-.28,y,1.30),(.14,.14,.16));ell('wd3',(-.28,y+.05,1.36),(.16,.15,.15));tube('black',(.28,y,0),(.28,y,.75),.15,16,.18);ell('black',(.28,y,.95),(.23,.15,.3));ell('skn',(.28,y,1.38),(.14,.14,.16));ell('black',(.28,y+.03,1.45),(.15,.15,.12))
    if i==15:
        for k in range(8):
            a,b=k*.785,(k+1)*.785
            for t in range(6):
                r0,r1=t/6,(t+1)/6;P=lambda q,rr:(1.15*rr*math.cos(q),y+1.15*rr*math.sin(q),1.75-.62*rr**2.1);quad('red' if k%2 else 'wht2',P(a,r0),P(b,r0),P(b,r1),P(a,r1))
        tube('chrome',(0,y,.3),(0,y,1.95),.03);path('wd3',[(0,y,.32),(0,y,.2),(.08,y,.1),(.2,y,.1),(.26,y,.2)],.05,10);boxw('blue',(-.95,y-.3,0),(-.35,y+.1,.42));boxw('wht2',(-.93,y-.305,.08),(-.37,y-.29,.34))
    if i==16:
        boxw('alu',(-.95,y-.55,.0),(.95,y+.35,.07));boxw('black',(-.8,y-.35,.07),(.8,y+.2,.075));hexa('black',[(-.95,y+.33,.05),(.95,y+.33,.05),(.95,y+.39,.05),(-.95,y+.39,.05),(-.95,y+.62,1.3),(.95,y+.62,1.3),(.95,y+.68,1.3),(-.95,y+.68,1.3)]);hexa('scr2',[(-.88,y+.325,.12),(.88,y+.325,.12),(.88,y+.33,.12),(-.88,y+.33,.12),(-.88,y+.60,1.24),(.88,y+.60,1.24),(.88,y+.61,1.24),(-.88,y+.61,1.24)]);path('led2',[(x,y+.31+z*.24,z) for x,z in((-.7,.35),(-.35,.6),(-.1,.5),(.25,.85),(.65,1.1))],.03,6);x=1.35;tube('wht2',(x,y,.45),(x,y,1.35),.22,24,.2);ell('red',(x,y,1.35),(.2,.2,.42),lambda c:c.z>0);[hexa('red',[(x+.2*math.cos(a),y+.2*math.sin(a),.45),(x+.5*math.cos(a),y+.5*math.sin(a),.25),(x+.5*math.cos(a)+.03,y+.5*math.sin(a)+.03,.25),(x+.2*math.cos(a)+.03,y+.2*math.sin(a)+.03,.45),(x+.2*math.cos(a),y+.2*math.sin(a),.8),(x+.22*math.cos(a),y+.22*math.sin(a),.8),(x+.22*math.cos(a)+.03,y+.22*math.sin(a)+.03,.8),(x+.2*math.cos(a)+.03,y+.2*math.sin(a)+.03,.8)]) for a in(-1.57,.5,2.6)];tube('fire3',(x,y,.45),(x,y,.05),.13,14,.02)
if __name__=='__main__':
    for i in(range(17) if len(sys.argv)<2 else map(int,sys.argv[1].split(','))):
        bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();R.seed(i);std();extra();cars_std();world('d')
        for m,c,ro,k in(('pita',(.72,.48,.24),.8,{}),('fal',(.20,.085,.02),.9,dict(bump=1,bscale=22)),('fal2',(.62,.42,.18),.6,{}),('tom',(.6,.05,.02),.35,{}),('wht2',(.86,.86,.84),.4,{}),('wd3',(.36,.19,.08),.6,dict(stain=.3)),('pst',(.62,.32,.08),.45,dict(stain=.3)),('fil',(.85,.75,.50),.7,{}),('hum',(.78,.62,.38),.5,{}),('oil',(.55,.33,.02),.08,dict(coat=1)),('leath',(.35,.03,.03),.35,dict(coat=.4)),('jah',(.42,.20,.06),.5,{}),('jah2',(.24,.10,.03),.5,{}),('egg',(.48,.26,.12),.45,{}),('meat2',(.26,.10,.04),.5,dict(bump=.8,bscale=14)),('meat3',(.40,.17,.06),.5,dict(bump=.8,bscale=14)),('skn',(.66,.37,.22),.5,{}),('purple',(.22,.04,.45),.3,{}),('chrome',(.7,.7,.72),.15,{}),('scr2',(.02,.05,.10),.2,{}),('sg',S[i][0],.4,{})):mat(m,c,ro,**k)
        mat('hot',(1,.18,.02),.5,emit=6);mat('lit2',(1,.7,.3),.5,emit=2);mat('led2',(.1,1,.5),.5,emit=3);mat('fire3',(1,.35,.04),.5,emit=8)
        f=Fr(0,-2.3,1);ground('pave',0,-6,6,-8,.2);mat('wl',[(.74,.68,.56),(.66,.58,.46),(.80,.77,.70)][i%3],.92,stain=.35,bump=.5)
        boxw('wl',(-3.2,.0,0),(3.2,.5,5));boxw('dark',(-2.0,-.02,0),(2.0,.02,2.6));boxw('shopg',(-1.95,-.04,.45),(.75,-.02,2.55));boxw('shopg',(.85,-.04,.05),(1.95,-.02,2.55));boxw('alu',(.75,-.07,0),(.85,0,2.6));boxw('alu',(-2.0,-.07,.38),(.8,0,.45));boxw('alu',(-2.1,-.22,2.6),(2.1,0,3.35));boxw('sg',(-2.06,-.24,2.64),(2.06,-.22,3.31));nm=N[i];text(nm,.66 if len(nm)<8 else .53 if len(nm)<11 else .46,Matrix.Translation((0,-.255,2.98))@Matrix.Rotation(math.pi/2,4,'X'),S[i][1])
        aw=S[i][2]
        if aw and i not in(11,):
            for k in range(14):x=-2.06+k*.2943;m=aw if k%2==0 else 'white';quad(m,(x,-.2,2.6),(x+.2943,-.2,2.6),(x+.2943,-1.0,2.25),(x,-1.0,2.25));quad(m,(x,-1.0,2.25),(x+.2943,-1.0,2.25),(x+.2943,-1.0,2.08),(x,-1.0,2.08))
        hero(i)
        if i in(0,3,4,6,7):
            for m,(v,fc_) in BATCH.items():
                if m in('pave','wl','dark','shopg','alu','sg') or (S[i][2] and m in('white',S[i][2]) and i!=4):continue
                for k,(a_,b_,c_) in enumerate(v):
                    if b_<-.9 and c_<1.95 and not(b_>-1.01 and c_>2):v[k]=(a_,b_,c_+.62)
            for o in list(bpy.context.scene.collection.objects):
                if o.name.startswith('e'):o.location.z+=.62
            boxw('wd3',(-1.35,-2.2,0),(1.35,-.35,.61));boxw('white',(-1.4,-2.25,.55),(1.4,-.3,.62))
        flush(('fal','chrome','wht2'));cam((.55,-8.2,1.95),(0,0,1.62),25);render(f'/tmp/sh/b{i}.png',400,364,26)
