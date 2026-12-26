from lib import *
import time
def cars_std():
    mat('carw',(.78,.79,.78),.25,0,coat=1);mat('cars',(.35,.37,.39),.3,.5,coat=1);mat('carb',(.02,.05,.16),.25,0,coat=1);mat('carr',(.4,.02,.02),.25,0,coat=1)
def base(t,blue=True):
    std();cars_std();world(t);street(blue=blue)
def lamps(t,ps):
    if t!='n':return
    MATS['lamp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=30
    for x,y,z in ps:
        L=D.lights.new('l','SPOT');L.energy=1500;L.color=(1,.72,.42);L.spot_size=2.4;L.spot_blend=.7;L.shadow_soft_size=.25;o=D.objects.new('l',L);o.location=(x,y,z);bpy.context.scene.collection.objects.link(o)
def ta(t):
    n=t=='n';base(t)
    f=Fr(-6.9,5.5,1);building(f,15,3,(.8,.77,.69),n,shops=[('פלאפל','green','white','green'),('קיוסק','yellow','black',None),('חומוס','blue','white','blue'),('ברברשופ','black','white',None)],name='p1',old=.7,bal=.6)
    building(Fr(-6.9,22,1),13,4,(.72,.64,.5),n,pil=True,name='p2');building(Fr(-6.9,36.5,1),16,5,(.76,.73,.66),n,shops=[('מאפייה','orange','white','orange'),('שווארמה','red','white',None),('לק ג׳ל','pink','white','pink')],name='p3')
    building(Fr(6.9,9,-1),12,4,(.78,.72,.6),n,pil=True,name='p4');building(Fr(6.9,23,-1),18,3,(.8,.78,.72),n,shops=[('בורקס','red','white','red'),('ביטוח','blue','white',None)],name='p5');building(Fr(-9,60,1),20,14,(.6,.65,.68),n,name='p6',old=.4)
    for x,y,h,r in((-4.6,13.2,6.3,2),(-4.6,27,7,2.4),(4.9,16,6.5,2.1),(4.9,30,7,2.4),(-4.6,42,7,2.4)):tree(x,y,h,r)
    for y,c,k in((13,'carw','hatch'),(20.8,'cars','sedan'),(25.4,'carw','sedan'),(34,'carb','hatch')):car(-2.35,y,math.pi/2,c,k)
    for y,c,k in((17.5,'carw','sedan'),(23,'carr','hatch'),(28,'carw','hatch')):car(2.3,y,-math.pi/2+math.pi,c,k)
    pole(5.9,11,8.4,-1);pole(5.9,32,8.4,-1);pole(-5.8,24,8.4);wires([((5.9,11,8),(-5.8,24,8)),((5.9,11,7.7),(5.9,32,7.7)),((5.9,11,8),(5.9,-6,8.2)),((-6.8,8,9.5),(5.9,11,7.9))])
    bin_(5.9,12.6);signpost(3.9,10.2,'תל אביב-יפו',en='Tel Aviv-Yafo');lamps(t,[(4.4,11,8.3),(4.4,32,8.3),(-4.3,24,8.3)])

def sky_far():ground('sand')
def ma0(t):
    std();extra();cars_std();world(t);n=t=='n';ground('dirt',-.4);rough('dirt',-30,30,-6,50,.45,.045);hills('hillm',55,13,seed=2)
    tent(-1.7,11.5,4.4,5.2,2.6,.45);tent(3.9,17,4,5,2.4,-.25);q=random.Random(4)
    for i in range(16):tent(q.uniform(-24,24),20+i*2.1,4,5,2.3,q.uniform(-.4,.4))
    for x in(.2,4.2):tube('wood',(x,7.6,0),(x+.05,7.6,2.2),.045)
    laundry(Fr(0,0,1),0,0,0,0) if 0 else None
    f=Fr(7.6,0,1);tube('grey',(.2,7.6,2.1),(4.2,7.6,2.05),.006,4);u=.4;k=0
    while u<3.9:
        w,h=R.uniform(.35,.7),R.uniform(.5,1);m=R.choice(('white','white','blue','red','canvas'));quad(m,(u,7.6,2.09),(u+w,7.6,2.08),(u+w-.02,7.66,2.08-h),(u+.03,7.64,2.09-h));u+=w+.08
    tube('rust',(5.4,8.6,0),(5.4,8.6,.95),.3,20);tube('dark',(5.4,8.6,.95),(5.4,8.6,.955),.27,20);tube('tin',(-.6,6.8,0),(-.6,6.8,.3),.18,16,.23);tube('grey',(6.3,7.6,0),(6.3,7.6,1.1),.03);path('grey',[(6.3,7.6,1.05),(6.3,7.35,1.05),(6.3,7.33,.95)],.02);boxw('wood',(2.2,9,0),(3.1,9.6,.55))
    if n:
        for p in((-3.2,8.5,1.4),(4.5,13.5,1.3),(2.6,9.2,.9)):
            L=D.lights.new('l','POINT');L.energy=45;L.color=(1,.6,.25);L.shadow_soft_size=.06;o=D.objects.new('l',L);o.location=p;bpy.context.scene.collection.objects.link(o)
def ma1(t):
    std();extra();cars_std();world(t);n=t=='n';ground('dirt',-.4);rough('dirt',-30,30,-6,60,.45,.04);hills('hillm',62,12,seed=5)
    shack(Fr(-1.5,7.2,1),6.5,4,2.35,nt_=n);shack(Fr(-2.0,15.4,1),6,4,2.3,nt_=n,door='blue');shack(Fr(-2.4,22,1),7,4,2.3,nt_=n);shack(Fr(7.2,9,-1),6,4,2.3,nt_=n,door='wood');shack(Fr(7.4,17.5,-1),7,4,2.35,nt_=n)
    for i in range(5):shack(Fr(-2.6-(i%2)*.4,31+i*8,1),6.5,4,2.3,nt_=n);shack(Fr(7.5,27+i*8,-1),6,4,2.3,nt_=n)
    for y in(12.9,20.6):tube('wood',(-1.6,y,0),(-1.6,y,2.3),.05);tube('wood',(6.2,y+.4,0),(6.2,y+.4,2.3),.05);tube('grey',(-1.6,y,2.25),(6.2,y+.4,2.25),.006,4)
    u=-1.2
    while u<5.6:
        w,h=R.uniform(.35,.7),R.uniform(.5,1);quad(R.choice(('white','white','blue','red','yellow')),(u,13.02,2.22),(u+w,13.02,2.22),(u+w,13.08,2.2-h),(u+.02,13.06,2.2-h));u+=w+.12
    for x,y in((-1.7,8.3),(6.1,12)):tube('rust',(x,y,0),(x,y,.9),.3,20)
    boxw('wood',(-1.9,10.6,0),(-1.3,11.6,.45));tube('tin',(-1.2,7.2,0),(-1.2,7.2,.28),.18,16,.24);pole(6.6,16,6.5,-1);wires([((6.6,16,6.3),(-2.5,17,2.8)),((6.6,16,6.3),(7,40,6.3))]);lamps(t,[(5.1,16,6.4)])
    if n:
        L=D.lights.new('l','POINT');L.energy=60;L.color=(1,.6,.25);o=D.objects.new('l',L);o.location=(-1.6,8.6,2);bpy.context.scene.collection.objects.link(o)
def hut(t):
    std();extra();cars_std();world(t);n=t=='n';ground('hillg',-.4);rough('grass',-30,30,-6,60,.4,.05);rough('dirt',1.4,4.6,-6,60,.4,.03,.05);hills('hillg',62,14,seed=8)
    f=Fr(-2.2,8.4,1);L=8;f.box('planks',0,-6,.3,L,0,3.2);f.box('stone',-.05,-6.05,0,L+.05,.05,.32);roof(f,0,L,-6,0,3.2,2.1);f.box('wood',3.4,.0,.3,4.4,.05,2.45);f.box('blue',3.47,.04,.34,4.33,.08,2.4);win(f,1.1,1.2,1.3,1.1,n,0,.6);win(f,5.6,1.2,1.3,1.1,n,0,.3);f.box('planks',2.4,0,.1,5.4,1.6,.3)
    for u in(2.45,5.35):f.box('white',u-.05,1.5,.3,u+.05,1.6,2.7)
    f.box('tile',2.2,-.05,2.68,5.6,1.8,2.78)
    y=-1
    while y<30:
        boxw('white',(.62,y,0),(.68,y+.09,.95));y+=.17
    for z in(.3,.75):boxw('white',(.68,-1,z),(.71,30,z+.07))
    tree(-.6,6.4,3.6,1.25,7000);[tube('lemon',(x,y_,z),(x,y_,z+.09),.045,8) for x,y_,z in((-.6+R.gauss(0,.65),6.4+R.gauss(0,.65),R.uniform(1.7,3.4)) for _ in range(46))]
    for x,yy,h in((6.6,11,9),(6.9,15,10),(6.7,19,9.5),(7,24,10),(-8,20,10),(-3,19.5,9)):cypress(x,yy,h,.75)
    hedge(5.4,6.2,4,10,.9,7000,fl='bougain');shut_=0
    f2=Fr(-2.4,26,1);f2.box('planks',0,-6,.3,8,0,3.2);roof(f2,0,8,-6,0,3.2,2.1);pole(5.2,17,7,-1);wires([((5.2,17,6.8),(-2.5,12,5)),((5.2,17,6.8),(5.2,60,6.8))]);lamps(t,[(3.7,17,6.9)])
def bs(t):
    n=t=='n';base(t);extra();ground('sand',-.08)
    building(Fr(-7.4,5,1),22,4,(.66,.56,.4),n,pil=True,name='b1',old=1.2,bal=.55);building(Fr(-7.4,32,1),20,4,(.7,.6,.45),n,pil=True,name='b2',old=1.2);building(Fr(7.6,14,-1),18,3,(.68,.6,.47),n,shops=[('פלאפל','green','white','green'),('קיוסק ופיס','yellow','black',None),('ברברשופ','black','white',None)],name='b3',old=1.1);building(Fr(7.6,36,-1),20,4,(.64,.55,.42),n,pil=True,name='b4',old=1.2);building(Fr(-10,58,1),20,8,(.68,.6,.48),n,name='b5')
    for x,y,h in((-5.2,10,8.5),(-5.2,20,9),(5.0,17.5,8),(-5.2,31,9),(5,29,9)):palm(x,y,h)
    for y,c,k in((13,'carw','sedan'),(23,'cars','hatch'),(29,'carw','hatch')):car(-2.35,y,math.pi/2,c,k)
    for y,c,k in((18,'carw','hatch'),(25,'carb','sedan')):car(2.3,y,math.pi/2,c,k)
    pole(5.9,12,8.4,-1);pole(-5.9,26,8.4);wires([((5.9,12,8),(-5.9,26,8)),((5.9,12,8),(5.9,-6,8.1))]);bin_(5.9,13.4);signpost(3.9,10.2,'באר שבע',en="Be'er Sheva");lamps(t,[(4.4,12,8.3),(-4.4,26,8.3)])
def by(t):
    n=t=='n';base(t);extra();ground('sand',-.08,y1=52);quad('sea',(-900,52,-.5),(900,52,-.5),(900,2500,-.5),(-900,2500,-.5));boxw('pav2',(-60,44,-.2),(60,50,.16))
    building(Fr(-7,5.5,1),17,9,(.78,.75,.68),n,shops=[('בורקס ומיץ','red','white','red'),('לק ג׳ל','pink','white','pink'),('קיוסק','blue','white','blue')],name='c1',bal=.7);building(Fr(-7,25,1),15,10,(.7,.67,.6),n,pil=True,name='c2',bal=.7);building(Fr(7.4,20,-1),16,7,(.76,.7,.58),n,pil=True,name='c3',bal=.65)
    for x,y,h in((-5,12.5,8),(5,14,8.5),(-5,24,9),(5,25,9),(-5,38,9),(5,38,9),(-9,46,8),(9,46,8),(2,46.5,8),(-2.4,46.5,8.5)):palm(x,y,h)
    x=-30
    while x<30:boxw('white',(x,49.6,.16),(x+.06,49.66,1.15));x+=.5
    boxw('white',(-30,49.58,1.12),(30,49.68,1.2))
    for y,c,k in((14,'carw','hatch'),(20.5,'carr','hatch'),(26,'carw','sedan')):car(-2.35,y,math.pi/2,c,k)
    for y,c,k in((18,'cars','sedan'),(24.5,'carw','hatch')):car(2.3,y,math.pi/2,c,k)
    pole(5.9,11,8.4,-1);pole(-5.9,30,8.4);wires([((5.9,11,8),(-5.9,30,8))]);bin_(5.9,12.5);signpost(3.9,10.2,'בת ים',en='Bat Yam');lamps(t,[(4.4,11,8.3),(-4.4,30,8.3)])
def tower(x0,y0,w,d,fl,n,m='gtow',fh=3.6,bal=True):
    boxw(m,(x0,y0,0),(x0+w,y0+d,fl*fh))
    for i in range(fl+1):
        z=i*fh;boxw('white',(x0-.35,y0-.35,z-.14),(x0+w+.35,y0+d+.35,z+.14))
    k=int(w/1.8)
    for i in range(k+1):boxw('alu',(x0+w*i/k-.04,y0-.06,0),(x0+w*i/k+.04,y0,fl*fh))
    k=int(d/1.8)
    for i in range(k+1):
        for xx in((x0-.06,x0),(x0+w,x0+w+.06)):boxw('alu',(xx[0],y0+d*i/k-.04,0),(xx[1],y0+d*i/k+.04,fl*fh))
    if n:
        for i in range(fl):
            for j in range(int(w/1.8)):
                if R.random()<.38:boxw('lit',(x0+j*1.8+.1,y0-.03,i*fh+.3),(x0+j*1.8+1.6,y0-.01,i*fh+3.2))
            for j in range(int(d/1.8)):
                if R.random()<.38:
                    for xx in(x0-.03,x0+w+.01):boxw('lit',(xx,y0+j*1.8+.1,i*fh+.3),(xx+.02,y0+j*1.8+1.6,i*fh+3.2))
def tw(t):
    n=t=='n';base(t);extra();ground('pav2',-.08)
    tower(-23,9,15.5,16,38,n);tower(-24,34,14,14,26,n,'glass');tower(9,26,13,14,30,n);tower(-6,64,18,14,42,n,'glass');tower(12,58,15,15,24,n);building(Fr(-7.6,52,1),12,4,(.78,.75,.68),n,name='t1',old=.6);building(Fr(7.6,10,-1),14,4,(.8,.78,.72),n,shops=[('סטארט-אפ','black','white',None),('ביטוח','blue','white','blue')],name='t2',old=.4)
    boxw('white',(-7.6,9.5,3.6),(-5.2,24,3.9))
    for y in range(10,25,3):boxw('white',(-5.6,y,0),(-5.3,y+.3,3.6))
    if n:boxw('lit',(-7.55,10,.2),(-7.5,24,3.4))
    for x,y,h,r in((-4.7,12,6,1.7),(-4.7,18,6,1.7),(-4.7,24,6.2,1.8),(5,15,6,1.7),(5,22,6,1.8),(5,31,6.5,2),(-4.7,33,6.5,2),(-4.7,43,6.5,2)):tree(x,y,h,r,6000)
    for y,c,k in((11,'cars','sedan'),(20,'carw','jeep'),(28,'carb','sedan')):car(-2.35,y,math.pi/2,c,k)
    for y,c,k in((18,'carb','jeep'),(25,'carw','sedan')):car(2.3,y,math.pi/2,c,k)
    pole(5.9,12,9,-1);pole(-5.9,27,9);signpost(3.9,10.2,'תל אביב-יפו',en='Tel Aviv-Yafo');lamps(t,[(4.4,12,8.9),(-4.4,27,8.9)])
def villa(f,n):
    mat('vw',(.82,.78,.68),.9,stain=.15,bump=.4,bscale=60);f.box('vw',0,-9,0,10,0,6.4);roof(f,0,10,-9,0,6.4,2.4,.7);f.box('vw',10,-8,0,16,-1.5,3.4);roof(f,10,16.4,-8,-1.5,3.4,1.7,.6)
    for u in(1.2,4.4,7.6):win(f,u,4.1,1.3,1.4,n,0,1);f.box('white',u-.2,0,3.35,u+1.5,.9,3.5);path('black',[f.p(u-.2,.88,4.3),f.p(u+1.5,.88,4.3)],.02);[f.tube('black',(u-.2+k*.17,.88,3.5),(u-.2+k*.17,.88,4.3),.01,4) for k in range(11)]
    for u in(1.0,7.0):f.box('lit' if n else 'glass',u,0,.1,u+2,.04,2.5);f.box('white',u-.12,0,2.5,u+2.12,.1,2.62);f.box('alu',u+.97,.03,.1,u+1.03,.07,2.5)
    f.box('stone',3.7,0,0,6.3,1.4,3.1);f.box('wood',4.3,1.38,0,5.7,1.45,2.5);f.box('lit' if n else 'glass',11.2,-1.5,.3,14.8,-1.46,2.6)
def sav(t):
    n=t=='n';base(t,False);extra();ground('grass',-.05);villa(Fr(-10.4,14,1),n)
    f=Fr(-6.9,3,1);
    for a,b in((0,8.6),(12.6,40)):f.box('stone',a,-.3,0,b,0,1.25);f.box('white',a,-.36,1.25,b,.06,1.33)
    for u in(8.6,12.2):f.box('stone',u,-.45,0,u+.5,.1,2.1);f.box('lit' if n else 'white',u+.12,-.3,2.1,u+.38,-.04,2.4)
    u=9.15
    while u<12.15:f.tube('black',(u,-.15,.08),(u,-.15,1.9),.018,5);u+=.13
    for z in(.2,1.0,1.8):f.box('black',9.1,-.18,z,12.2,-.12,z+.05)
    hedge(-8.2,-7.3,3,11.4,1.5,9000);hedge(-8.2,-7.3,15.4,40,1.45,16000,fl='bougain');hedge(6.7,7.6,2,40,2.3,24000)
    for x,y,h in((-8.8,12.6,9),(-9,32,10),(-9,35,11),(8.8,14,10),(8.9,20,11),(8.8,26,10.5)):cypress(x,y,h,.85)
    for x,y,h,r in((5,17,6,2),(5,27,7,2.4),(-5,31,7,2.5),(-15,30,9,3.5),(12,34,9,3.5)):tree(x,y,h,r)
    g=Fr(12.5,18,-1);mat('vw',(.82,.78,.68),.9);g.box('vw',0,-9,0,12,0,6.2);roof(g,0,12,-9,0,6.2,2.4,.7);car(-2.35,22,math.pi/2,'carb','jeep');car(2.3,20,math.pi/2,'cars','sedan');pole(5.9,13,7,-1);signpost(3.9,10.2,'סביון',en='Savyon');lamps(t,[(4.4,13,6.9)])
def ces(t):
    n=t=='n';base(t,False);extra();mat('vw2',(.85,.84,.81),.7,stain=.1);ground('sand',-.08,y1=60);rough('grass',-26,-6.9,2,40,.5,.02,.04);quad('sea',(-900,58,-.5),(900,58,-.5),(900,2500,-.5),(-900,2500,-.5))
    f=Fr(-11,14,1);f.box('vw2',0,-9,0,15,0,.25);f.box('lit' if n else 'glass',.6,-8,.25,14.4,-1.2,3.2);f.box('vw2',-.8,-9,3.2,15.8,1.6,3.6);f.box('planks',9.8,-1.15,.25,14.4,-1.0,3.2);f.box('vw2',3,-9,3.6,14,-.5,6.9);f.box('lit' if n else 'glass',4,-.52,4.1,10,-.46,6.5);f.box('stone',11,-.5,3.6,14,-.3,6.9);f.box('vw2',2.2,-9.4,6.9,14.8,1,7.2)
    for u in(2.4,4.6,6.8,9.4):f.box('alu',u,-1.2,.25,u+.06,-1.14,3.2)
    for u in(5.5,7,8.5):f.box('alu',u,-.48,4.1,u+.05,-.42,6.5)
    for u in(0,14.6):f.box('vw2',u,1,.25,u+.3,1.3,3.2)
    f.box('pav2',0,1.6,-.02,15,5,.16);f.box('water',2,2.2,.1,13,4.4,.175)
    if n:
        L=D.lights.new('l','AREA');L.energy=120;L.color=(.4,.9,1);L.size=3;o=D.objects.new('l',L);o.location=f.p(7,3.3,.6);bpy.context.scene.collection.objects.link(o)
    g=Fr(-6.7,2,1);g.box('vw2',0,-.2,0,40,0,.45)
    x=-40
    while x<34:
        for a,b in((0,1.1),(4.1,5.2)):boxw('stone',(x+a,46,0),(x+b,48.2,5.2)) if a==0 else None
        N=10
        for k in range(N):
            t0,t1=math.pi*k/N,math.pi*(k+1)/N;cx=x+2.6;r=1.5;hexa('stone',[(cx-r*math.cos(t0),46,3.2+r*math.sin(t0)),(cx-r*math.cos(t1),46,3.2+r*math.sin(t1)),(cx-r*math.cos(t1),48.2,3.2+r*math.sin(t1)),(cx-r*math.cos(t0),48.2,3.2+r*math.sin(t0)),(cx-r*math.cos(t0),46,5.2),(cx-r*math.cos(t1),46,5.2),(cx-r*math.cos(t1),48.2,5.2),(cx-r*math.cos(t0),48.2,5.2)])
        boxw('stone',(x,45.8,5.2),(x+4.1,48.4,6));x+=4.1
    for x,y,h in((-8.2,12.4,8),(-8,31,9),(5,14,8.5),(5,23,9),(-5,33,9),(5,33,9),(-14,28,10),(-20,30,9)):palm(x,y,h)
    hedge(6.9,7.8,2,36,1.7,18000,fl='bougain');car(-2.35,21,math.pi/2,'carb','sport');pole(5.9,13,7,-1);signpost(3.9,10.2,'קיסריה',en='Qesarya');lamps(t,[(4.4,13,6.9)])
CAM=((4.55,0,1.65),(.9,9,.98))
S={'0':ma0,'1':ma1,'2':hut,'3':bs,'4':by,'5':ta,'6':tw,'7':sav,'8':ces}
if __name__=='__main__':
    k,t,w,h,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);T=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);R.seed(int(k)*13+5)
    S[k](t);flush();cam(*CAM,64);render(sys.argv[6],w,h,spp,exp={'d':0,'g':.2,'n':.6}[t]);print('TIME',time.time()-T)
