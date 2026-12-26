from veh import *
import lib
def flag(m,p,w,h,ax=(1,0,0)):
    a=Vector(ax);p=Vector(p);N=8
    for i in range(N):
        t0,t1=i/N,(i+1)/N;f=lambda t:Vector((0,.05*math.sin(t*7),0));quad(m,tuple(p+a*w*t0+f(t0)),tuple(p+a*w*t1+f(t1)),tuple(p+a*w*t1*(1)+f(t1)-Vector((0,0,h))),tuple(p+a*w*t0+f(t0)-Vector((0,0,h))))
def garland(cs,y,z=5.6,tri=True):
    P=[]
    for k in range(31):
        t=k/30;P.append(Vector((-7+13*t,y,z+.9*(1-t)*0-1.1*4*t*(1-t))))
    path('black',[tuple(p) for p in P],.012,4)
    for i,p in enumerate(P[1:-1]):
        d=Vector((.17,0,0));m=cs[i%len(cs)]
        v,f=bat(m);n=len(v);v+=[tuple(p-d),tuple(p+d),tuple(p+Vector((0,.06,-.46)))];f.append((n,n+1,n+2))
def go(h):
    for m,c in(('fl1',(.95,.9,.86)),('fl2',(.9,.45,.6)),('gold',(.75,.5,.1)),('purple',(.25,.04,.4)),('bw',(.02,.12,.55))):mat(m,c,.35 if m=='gold' else .7,1 if m=='gold' else 0)
    mat('fire',(1,.28,.03),.5,emit=14);mat('fire2',(1,.6,.12),.5,emit=22)
    if h==0:garland(('red','gold','white'),9);garland(('gold','white','red'),15)
    if h==1:vehicle(1,1.2,9,2.4);vehicle(1,-1.2,11,.6);vehicle(3,.2,13,1.9);vehicle(2,2.2,8,2.8)
    if h==2:
        x,y=-5.9,12
        for a in(0,2.4):
            for b in(0,3):boxw('wood',(x+a,y+b,0),(x+a+.09,y+b+.09,2.5))
        for i in range(12):quad('white' if i%2 else 'red',(x,y+i*.25,.1),(x,y+i*.25+.25,.1),(x,y+i*.25+.25,2.4),(x,y+i*.25,2.4))
        for i in range(9):quad('white' if i%2 else 'green',(x+i*.27,y+3,.1),(x+i*.27+.27,y+3,.1),(x+i*.27+.27,y+3,2.4),(x+i*.27,y+3,2.4))
        for i in range(8):boxw('wood',(x-.2,y+i*.42,2.5),(x+2.7,y+i*.42+.05,2.55))
        for i in range(900):p=Vector((x+R.uniform(-.3,2.8),y+R.uniform(-.2,3.2),2.6+R.uniform(0,.2)));a=Vector((R.gauss(0,1),R.gauss(0,1),0)).normalized();b=a.orthogonal().normalized();quad(R.choice(('palm1','leaf2','palm1')),*(tuple(p+a*i_*.45+b*j*.03) for i_,j in((-1,0),(0,-1),(1,0),(0,1))))
        for i in range(8):tube(('red','gold','purple','orange')[i%4],(x+.3+i*.27,y+.5+(i*7%5)*.4,2.2),(x+.3+i*.27,y+.5+(i*7%5)*.4,2.35),.08,10)
        boxw('white',(x+.6,y+.9,.72),(x+1.9,y+2.3,.78))
    if h==3:
        x,y=.4,12.5
        tube('gold',(x,y,0),(x,y,2.6),.06,12);boxw('gold',(x-.5,y-.25,0),(x+.5,y+.25,.14))
        for k in range(1,5):
            r=.32*k;P=[(x+r*math.cos(math.pi+math.pi*i/20),y,2.5+r*math.sin(math.pi+math.pi*i/20)) for i in range(21)];path('gold',P,.045,8)
        for k in range(-4,5):
            z=2.5+(.18 if k==0 else 0);tube('gold',(x+.32*k,y,z),(x+.32*k,y,z+.1),.075,10,.09);tube('white',(x+.32*k,y,z+.1),(x+.32*k,y,z+.34),.035,8);tube('fire2',(x+.32*k,y,z+.35),(x+.32*k,y,z+.5),.035,8,.004)
        garland(('bw','white','gold'),17)
    if h==4:
        for x,y in((-4.6,9.4),(5.0,14.5)):tree(x,y,4.6,1.6,9000,('fl1','fl1','fl2'))
    if h==5:
        garland(('pink','yellow','cyan','purple','green'),9);garland(('cyan','pink','green','yellow'),14)
        for _ in range(900):p=Vector((R.uniform(-6,6),R.uniform(4,18),R.uniform(.02,4.5) if R.random()<.35 else .02));a=Vector([R.gauss(0,1) for _ in range(3)]).normalized()*.045;b=a.orthogonal().normalized()*.045;quad(R.choice(('pink','yellow','cyan','purple','green')),tuple(p-a-b),tuple(p+a-b),tuple(p+a+b),tuple(p-a+b))
    if h==6:
        for i in range(12):
            x,y=3.75,8+i*1.0;tube('rust',(x,y,.13),(x,y,.4),.16,12,.21);leafblob((x,y,.62),.3,260,('leaf2','leaf1',('red','yellow','pink','white')[i%4],('red','yellow','pink','white')[i%4]),s=.07)
        garland(('green','white','pink'),14)
    if h==7:
        garland(('bw','white'),8.5);garland(('white','bw'),12.5);garland(('bw','white'),18)
        for x,y in((3.7,9),(3.7,14),(-3.8,11),(-3.8,17),(3.7,20)):
            tube('alu',(x,y,0),(x,y,3.6),.025);W_=1.25;flag('white',(x,y,3.5),W_,.85);
            for z in(3.42,2.84):
                for i in range(1):flag('bw',(x,y-.012,z),W_,.12)
            c=Vector((x+W_/2,y-.03,3.07))
            for s in(1,-1):
                q=[tuple(c+Vector((math.sin(a)*.17,-.02+.02*0,s*math.cos(a)*.17))) for a in(0,2.094,4.189,0)];path('bw',q,.014,5)
    if h==8:
        x,y=.2,10.5
        for i in range(12):a=i*.524;tube('bark',(x+.75*math.cos(a),y+.75*math.sin(a),.05),(x+.08*math.cos(a),y+.08*math.sin(a),1.25),.06,7)
        for i in range(46):
            a,r_=R.uniform(0,6.28),R.uniform(0,.42);z=R.uniform(.1,.8);hh=R.uniform(.35,1.15)*(1.1-r_);p=(x+r_*math.cos(a),y+r_*math.sin(a),z);tube(R.choice(('fire','fire','fire2')),p,(p[0]*.7+x*.3+R.uniform(-.08,.08),p[1],z+hh),.10*(1.2-r_),7,.004)
        for i in range(60):p=Vector((x+R.gauss(0,.5),y+R.gauss(0,.4),R.uniform(1.4,3.6)));tube('fire2',tuple(p),tuple(p+Vector((0,0,.025))),.008,4)
    if h==9:
        for x,y in((3.95,8.6),(3.95,11.5),(-4,10),(-4,14)):
            tube('canvas',(x-.42,y,.42),(x+.42,y,.42),.4,20)
            for _ in range(160):a=R.uniform(0,6.28);b=R.uniform(0,.22);p=Vector((x+b*math.cos(a),y+b*math.sin(a),.8));q=p+Vector((math.cos(a)*b*1.2,math.sin(a)*b*1.2,R.uniform(.7,1.0)));tube('gold',tuple(p),tuple(q),.005,3);tube('yellow',tuple(q),tuple(q+Vector((0,0,.1))),.014,5,.004)
        garland(('white','green'),13)
    if h==10:
        garland(('red','pink','white'),9);garland(('pink','red'),14)
        for x,y,z,s in((-1.6,11,3.2,.45),(-.6,12,3.9,.35),(-2.6,13,4.1,.4),(4.2,10.5,2.9,.35),(4.7,11.5,3.5,.3)):
            v,f=bat('red');n=len(v);N=28
            for d in(-.05,.05):
                for i in range(N):t=6.283*i/N;v.append((x+s*.8*math.sin(t)**3,y+d,z+s*(.65*math.cos(t)-.25*math.cos(2*t)-.1*math.cos(3*t)-.05*math.cos(4*t))))
            f.append(tuple(range(n,n+N)));f.append(tuple(reversed(range(n+N,n+2*N))));f+=[(n+i,n+(i+1)%N,n+N+(i+1)%N,n+N+i) for i in range(N)];path('grey',[(x,y,z-s*.9),(x+.1,y,.2)],.006,4)
for h in range(11):
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();R.seed(9);std();extra();cars_std();world('d');go(h);flush(('gold',));cam(*CAM,64)
    me=D.meshes.new('g');me.from_pydata([(-30,-30,0),(30,-30,0),(30,60,0),(-30,60,0)],[],[(0,1,2,3)]);o=D.objects.new('g',me);o.is_shadow_catcher=True;bpy.context.scene.collection.objects.link(o);render(f'/tmp/v/h{h}.png',640,924,20,True)
print('HOLDONE')
