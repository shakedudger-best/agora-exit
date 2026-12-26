from scenes import *
def torus(m,c,ax,Rr,r,n=28,k=8):
    ax=Vector(ax).normalized();a=ax.orthogonal().normalized();b=ax.cross(a);v,f=bat(m);i0=len(v);c=Vector(c)
    for i in range(n):
        t=6.2832*i/n;d=a*math.cos(t)+b*math.sin(t)
        for j in range(k):
            p=6.2832*j/k;v.append(tuple(c+d*(Rr+r*math.cos(p))+ax*r*math.sin(p)))
    for i in range(n):
        for j in range(k):f.append((i0+i*k+j,i0+((i+1)%n)*k+j,i0+((i+1)%n)*k+(j+1)%k,i0+i*k+(j+1)%k))
def wheel(P,x,r,t=.022,sp=16,m='rubber'):
    torus(m,P(x,0,r),AX,r-t,t);torus('chrome',P(x,0,r),AX,r-t*2.4,t*.5,24,6);tube('chrome',P(x,-.04,r),P(x,.04,r),.018)
    for i in range(sp):a=6.283*i/sp;tube('chrome',P(x,.015*(-1)**i,r),P(x+(r-t*2)*math.cos(a),0,r+(r-t*2)*math.sin(a)),.0022,4)
def blk(P,m,x0,y0,z0,x1,y1,z1):hexa(m,[P(*q) for q in((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))])
def vehicle(k,x,y,rot):
    global AX
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z');AX=M.to_3x3()@Vector((0,1,0));P=lambda a,b,c:tuple(M@Vector((a,b,c)));T=lambda m,a,b,r,n=10:tube(m,P(*a),P(*b),r,n)
    if k in(1,4):
        s=.72 if k==1 else 1;r=.21 if k==1 else .3;b=.36*s if k==1 else .54;fm='red' if k==1 else 'black';q=.03 if k==1 else .035
        for xx in(-b,b):wheel(P,xx,r,.026 if k==1 else .038,16)
        bb=(-.04,0,r*.95);st_=(-.16*s,0,r+.33*s);hd=(b-.13*s,0,r+.36*s)
        for p,e in(((-b,.0,r),bb),((-b,0,r),st_),(bb,st_),(bb,hd),(st_,hd),(hd,(b,.05,r)),(hd,(b,-.05,r))):T(fm,p,e,q*.6)
        T('chrome',st_,(-.2*s,0,r+.47*s),.014);blk(P,'black',-.33*s,-.06,r+.47*s,-.06*s,.06,r+.52*s);T('chrome',hd,(b-.17*s,0,r+.6*s),.014);T('chrome',(b-.17*s,-.25*s,r+.62*s),(b-.17*s,.25*s,r+.62*s),.013)
        for y_ in(-1,1):T('black',(b-.17*s,y_*.25*s,r+.62*s),(b-.17*s,y_*.16*s,r+.62*s),.02);T('chrome',(-.04,y_*.06,r*.95),(-.04+y_*.1*s,y_*.07,r*.95-y_*.09*s),.012);blk(P,'yellow' if k==1 else 'black',-.09+y_*.1*s,min(y_*.07,y_*.15),r*.95-y_*.09*s-.012,.01+y_*.1*s,max(y_*.07,y_*.15),r*.95-y_*.09*s+.012)
        tube('chrome',P(-.04,.055,r*.95),P(-.04,.06,r*.95),.07*s,20);T('black',(-.04,.058,r*.95+.065*s),(-b,.045,r+.03),.005,4);T('black',(-.04,.058,r*.95-.065*s),(-b,.045,r-.03),.005,4)
        if k==1:
            for y_ in(-1,1):T('chrome',(-b,0,r),(-b-.02,y_*.2,.08),.01);tube('white',P(-b-.02,y_*.2-.015,.07),P(-b-.02,y_*.2+.015,.07),.07,18)
            T('black',(b-.19*s,.27*s,r+.64*s),(b-.19*s,.27*s,r+.66*s),.03)
            for c in('pink','cyan','yellow','red'):
                for y_ in(-1,1):T(c,(b-.17*s,y_*.25*s,r+.62*s),(b-.24*s+R.uniform(-.05,.05),y_*.3*s,r+.45*s),.004,4)
        else:
            blk(P,'orange',-.78,-.22,.72,-.36,.22,1.14);blk(P,'white',-.785,-.225,.88,-.355,.225,.93);T('grey',(-.6,0,.72),(-b,0,r),.014);blk(P,'grey',-.02,-.05,.5,.26,.05,.6)
    if k==2:
        n=14;pts=[]
        for i in range(n+1):
            a=-.4+.8*i/n;z=.115+max(0,abs(a)-.28)**1.3*.9;w=.1*math.sqrt(max(.05,1-(abs(a)/.42)**8));pts.append((a,w,z))
        for p,q in zip(pts,pts[1:]):hexa('red',[P(p[0],-p[1],p[2]-.014),P(q[0],-q[1],q[2]-.014),P(q[0],q[1],q[2]-.014),P(p[0],p[1],p[2]-.014),P(p[0],-p[1],p[2]),P(q[0],-q[1],q[2]),P(q[0],q[1],q[2]),P(p[0],p[1],p[2])]);quad('black',P(p[0],-p[1],p[2]+.001),P(q[0],-q[1],q[2]+.001),P(q[0],q[1],q[2]+.001),P(p[0],p[1],p[2]+.001))
        for a in(-.24,.24):
            T('chrome',(a,-.08,.055),(a,.08,.055),.014)
            for y_ in(-1,1):tube('yellow',P(a,y_*.07,.045),P(a,y_*.115,.045),.045,18)
    if k==3:
        for a in(-.42,.42):wheel(P,a,.115,.035,0);tube('grey',P(a,-.03,.115),P(a,.03,.115),.06,16)
        blk(P,'black',-.36,-.085,.12,.3,.085,.17);blk(P,'green',-.36,-.088,.125,.3,.088,.14);T('black',(.42,0,.12),(.3,0,1.12),.028);T('black',(.3,-.24,1.13),(.3,.24,1.13),.016);[T('rubber',(.3,y_*.24,1.13),(.3,y_*.13,1.13),.022) for y_ in(-1,1)];blk(P,'lit',.33,-.03,1.0,.36,.03,1.05);T('black',(.36,0,.16),(.25,0,.15),.04)
    if k==5:
        for a in(-.6,.62):torus('rubber',P(a,0,.25),AX,.19,.06);tube('alu',P(a,-.035,.25),P(a,.035,.25),.13,18)
        body=[((-.85,.62),(-.78,.46),(-.25,.36),(-.2,.72),(-.7,.76)),((.38,.95),(.34,.42),(.5,.36),(.62,.6),(.5,1.0))]
        for b_ in body:
            for y_ in(-1,1):
                c=[P(a,y_*(.15 if b_ is body[0] else .2),z) for a,z in b_];v,f=bat('carr');i=len(v);v+=c;f.append(tuple(range(i,i+5)) if y_<0 else tuple(reversed(range(i,i+5))))
            for (a,z),(a2,z2) in zip(b_,b_[1:]+b_[:1]):w=.15 if b_ is body[0] else .2;quad('carr',P(a,-w,z),P(a2,-w,z2),P(a2,w,z2),P(a,w,z))
        blk(P,'grey',-.25,-.15,.3,.4,.15,.38);blk(P,'black',-.78,-.15,.76,-.12,.15,.86);T('black',(.62,0,.25),(.42,0,1.05),.03);T('black',(.42,-.33,1.08),(.42,.33,1.08),.018);tube('lit',P(.5,0,.95),P(.56,0,.94),.08,18)
        for y_ in(-1,1):T('chrome',(.42,y_*.22,1.08),(.4,y_*.3,1.3),.006);tube('black',P(.38,y_*.3,1.32),P(.41,y_*.3,1.32),.055,14)
        blk(P,'white',-1.05,-.2,.88,-.66,.2,1.24);T('grey',(-.6,-.19,.3),(-1.0,-.19,.36),.04)
    if k>=6:
        mat('old',(.23,.27,.12),.55,stain=.5,bump=.15);mat('fam',(.8,.8,.79),.25,coat=1);mat('lease',(.33,.35,.37),.3,.5,coat=1);mat('jp',(.07,.10,.045),.45,stain=.1);mat('ev',(.82,.85,.88),.18,coat=1);mat('sp',(.55,.01,.015),.16,coat=1)
        c,kd=[('old','sedan'),('fam','hatch'),('lease','sedan'),('jp','jeep'),('ev','sedan'),('sp','sport')][k-6];car(x,y,rot,c,kd,wh='yellow' if k==11 else 'alu')
        if k==6:blk(P,'wood',-.75,-.55,1.52,.45,.55,1.82);[T('black',(a,-.68,1.5),(a,.68,1.5),.018) for a in(-.6,.3)];blk(P,'rust',-1.0,-.875,.5,-.35,-.866,.85);T('canvas' if 'canvas' in MATS else 'grey',(-.7,-.56,1.83),(.4,.56,1.83),.012)
        if k==10:blk(P,'cyan',-1.0,-.872,.44,1.0,-.866,.49)
        if k==11:blk(P,'black',-2.28,-.8,1.0,-2.0,.8,1.03);[blk(P,'black',-2.18,s*.6-.02,.8,-2.1,s*.6+.02,1.0) for s in(-1,1)]
        if k==9:tube('rubber',P(-2.02,0,1.0),P(-2.2,0,1.0),.4,24);blk(P,'black',-1.7,-.7,1.86,.3,.7,1.9);[blk(P,'lit',.28,a-.09,1.88,.36,a+.09,2.0) for a in(-.5,-.17,.17,.5)]
if __name__=='__main__':
    mode=sys.argv[1]
    for k in (range(1,12) if len(sys.argv)<3 else [int(sys.argv[2])]):
        bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();import lib;lib._F.clear();R.seed(3);std();extra();cars_std();world('d')
        if mode=='s':
            x,y,r=(2.75,{2:5.2}.get(k,6.2),math.radians(158)) if k<6 else (2.05,10.6,math.pi/2);vehicle(k,x,y,r);flush(('rubber','chrome'));cam(*CAM,64)
        else:
            vehicle(k,0,0,0);flush(('rubber','chrome'));z,d={1:(.38,2.3),2:(.12,1.9),3:(.6,2.7),4:(.6,3.2),5:(.65,3.5)}.get(k,(.75,7.6));cam((d*.45,-d*.93,z+d*.17),(0,0,z),30)
        me=D.meshes.new('g');me.from_pydata([(-30,-30,0),(30,-30,0),(30,60,0),(-30,60,0)],[],[(0,1,2,3)]);o=D.objects.new('g',me);o.is_shadow_catcher=True;bpy.context.scene.collection.objects.link(o)
        if mode=='s':render(f'/tmp/v/s{k}.png',720,1040,32,True)
        else:render(f'/tmp/v/c{k}.png',480,280,32,True)
