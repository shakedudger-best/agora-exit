import bpy,math,random,sys,os
from mathutils import Vector,Matrix
R=random.Random(7)
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear();BATCH.clear()
MATS={};BATCH={}
def nt(m):
    return m.node_tree
def mat(name,col=(.8,.8,.8),rough=.8,metal=0,stain=0,bump=0,bscale=60,emit=0,trans=0,spec=.5,stripes=None,brick=None,sss=0,coat=0,noise2=None):
    if name in MATS:return MATS[name]
    m=D.materials.new(name)
    try:m.use_nodes=True
    except Exception:pass
    n=nt(m).nodes;l=nt(m).links
    b=n.get('Principled BSDF') or next(x for x in n if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if trans:b.inputs['Transmission Weight'].default_value=trans
    if emit:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.012,.005,.003)
    if coat:b.inputs['Coat Weight'].default_value=coat
    geo=n.new('ShaderNodeNewGeometry')
    out=None
    if brick:
        t=n.new('ShaderNodeTexBrick');mp=n.new('ShaderNodeMapping');l.new(geo.outputs['Position'],mp.inputs[0]);mp.inputs['Rotation'].default_value=brick.get('rot',(0,0,0))
        l.new(mp.outputs[0],t.inputs[0]);t.inputs['Color1'].default_value=(*col,1);t.inputs['Color2'].default_value=(*brick['c2'],1);t.inputs['Mortar'].default_value=(*brick['m'],1)
        t.inputs['Scale'].default_value=1;t.inputs['Brick Width'].default_value=brick['w'];t.inputs['Row Height'].default_value=brick['h'];t.inputs['Mortar Size'].default_value=brick.get('ms',.006);t.offset=brick.get('off',.5)
        out=t.outputs[0]
        bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.01;bp.invert=True;l.new(t.outputs[1],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    if stain:
        ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.9;ns.inputs['Detail'].default_value=9;ns.inputs['Roughness'].default_value=.68
        mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.35);l.new(geo.outputs['Position'],mp.inputs[0]);l.new(mp.outputs[0],ns.inputs['Vector'])
        r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.62
        k=1-stain;r.color_ramp.elements[0].color=(k*.95,k*.9,k*.82,1);r.color_ramp.elements[1].color=(1,1,1,1);l.new(ns.outputs[0],r.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        if out:l.new(out,mx.inputs[6])
        else:mx.inputs[6].default_value=(*col,1)
        l.new(r.outputs[0],mx.inputs[7]);out=mx.outputs[2]
    if out:l.new(out,b.inputs['Base Color'])
    if bump and not brick:
        ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=bscale;ns.inputs['Detail'].default_value=6;l.new(geo.outputs['Position'],ns.inputs['Vector'])
        bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;l.new(ns.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    MATS[name]=m;return m
def bat(m):
    return BATCH.setdefault(m,([],[]))
def quad(m,a,b,c,d):
    v,f=bat(m);i=len(v);v+= [a,b,c,d];f.append((i,i+1,i+2,i+3))
F6=((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def hexa(m,p):
    v,f=bat(m);i=len(v);v+=p;f+=[tuple(i+k for k in q) for q in F6]
def boxw(m,a,b):
    (x0,y0,z0),(x1,y1,z1)=a,b;hexa(m,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)])
def tube(m,p,q,r,n=8,r2=None):
    p,q=Vector(p),Vector(q);d=(q-p).normalized();a=d.orthogonal().normalized();b=d.cross(a);r2=r if r2 is None else r2;v,f=bat(m);i=len(v)
    for k in range(n):
        t=2*math.pi*k/n;o=a*math.cos(t)+b*math.sin(t);v.append(tuple(p+o*r));v.append(tuple(q+o*r2))
    for k in range(n):
        j=(k+1)%n;f.append((i+2*k,i+2*j,i+2*j+1,i+2*k+1))
    f.append(tuple(i+2*k for k in reversed(range(n))));f.append(tuple(i+2*k+1 for k in range(n)))
def path(m,pts,r,n=6):
    for a,b in zip(pts,pts[1:]):tube(m,a,b,r,n)
def flush(smooth=()):
    for m,(v,f) in BATCH.items():
        if not v:continue
        me=D.meshes.new(m);me.from_pydata(v,[],f);me.update();o=D.objects.new(m,me);bpy.context.scene.collection.objects.link(o);me.materials.append(MATS[m])
        if m in smooth:
            for p in me.polygons:p.use_smooth=True
    BATCH.clear()
_F={}
def text(s,size,M,mt,font='heebo900.ttf',ext=.01,align='CENTER',rev=True):
    c=D.curves.new('t','FONT')
    if font not in _F or _F[font] not in D.fonts.values():_F[font]=D.fonts.load(os.path.abspath(font))
    c.font=_F[font];c.body=s[::-1] if rev else s;c.size=size;c.extrude=ext;c.align_x=align;c.align_y='CENTER';o=D.objects.new('t',c);bpy.context.scene.collection.objects.link(o);o.matrix_world=M;c.materials.append(MATS[mt]);return o
# ------- facade frame: u along street, w outward, z up
class Fr:
    def __init__(s,x,y,side):s.x,s.y,s.d=x,y,side
    def p(s,u,w,z):return (s.x+s.d*w,s.y+u,z)
    def box(s,m,u0,w0,z0,u1,w1,z1):
        a=s.p(u0,w0,z0);b=s.p(u1,w1,z1);boxw(m,tuple(map(min,a,b)),tuple(map(max,a,b)))
    def tube(s,m,a,b,r,n=8):tube(m,s.p(*a),s.p(*b),r,n)
    def M(s,u,w,z):  # text facing outward
        ex=Vector((0,s.d,0));ez=Vector((0,0,1));n=ex.cross(ez);return Matrix(((ex.x,ez.x,n.x,0),(ex.y,ez.y,n.y,0),(ex.z,ez.z,n.z,0),(0,0,0,1))).copy() if False else Matrix.Translation(s.p(u,w,z))@Matrix((ex,ez,n)).transposed().to_4x4()
def std():
    mat('asph',(.055,.056,.06),.92,stain=.35,bump=.5,bscale=55)
    mat('pave',(.42,.38,.33),.9,stain=.4,brick=dict(c2=(.36,.32,.28),m=(.17,.15,.13),w=.4,h=.2))
    mat('curbw',(.8,.8,.77),.7,stain=.35,bump=.2);mat('curbb',(.03,.13,.5),.6,stain=.35,bump=.2);mat('curbg',(.5,.49,.46),.85,stain=.4,bump=.3)
    mat('white',(.82,.81,.78),.6,stain=.15);mat('alu',(.75,.76,.77),.35,.6);mat('black',(.02,.02,.022),.5);mat('grey',(.32,.33,.34),.6);mat('rust',(.25,.12,.06),.85,.2,stain=.4,bump=.4)
    mat('glass',(.03,.045,.055),.06,0,spec=1);mat('shopg',(.05,.065,.07),.05,spec=1);mat('lit',(1,.62,.28),.5,emit=2.2);mat('dark',(.018,.018,.02),.9)
    mat('tris',(.72,.69,.62),.55,stain=.2);mat('curt',(.6,.56,.5),.9);mat('tank',(.85,.85,.82),.45,stain=.25);mat('panel',(.012,.02,.045),.12,.2,spec=1)
    mat('bark',(.18,.13,.09),.95,stain=.4,bump=1,bscale=25);mat('leaf1',(.07,.16,.035),.55);mat('leaf2',(.11,.22,.05),.55);mat('leaf3',(.045,.11,.03),.6);mat('palm1',(.13,.2,.05),.55);mat('palm2',(.3,.24,.1),.8)
    mat('dirt',(.42,.29,.17),1,stain=.5,bump=1,bscale=14);mat('grass',(.13,.24,.05),.95,stain=.4,bump=1,bscale=40);mat('sand',(.62,.48,.3),1,stain=.3,bump=.7,bscale=20)
    mat('blue',(.01,.07,.33),.4);mat('red',(.5,.03,.03),.5);mat('yellow',(.8,.5,.02),.45);mat('green',(.02,.2,.07),.5);mat('orange',(.75,.22,.02),.5);mat('pink',(.7,.08,.3),.6);mat('cyan',(.03,.35,.45),.5)
    mat('rubber',(.015,.015,.016),.85);mat('chrome',(.7,.7,.72),.15,1);mat('lamp',(1,.93,.75),.5,emit=0.01);mat('water',(.02,.3,.4),.03,spec=1);mat('sea',(.01,.12,.2),.12,bump=.6,bscale=1.2,spec=1)
def leafblob(c,r,n,ms=('leaf1','leaf2','leaf3'),s=.16,flat=.8):
    for _ in range(n):
        d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)));d.normalize();p=Vector(c)+Vector((d.x,d.y,d.z*flat))*r*(R.random()**.35)
        a=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();b=a.orthogonal().normalized();k=s*(.6+R.random()*.8)
        quad(R.choice(ms),*(tuple(p+a*i*k+b*j*k*.5) for i,j in((-1,0),(0,-1),(1,0),(0,1))))
def tree(x,y,h=6,r=2,n=9000,ms=('leaf1','leaf2','leaf3')):
    z=h-r;pts=[(x,y,0)]
    for i in range(1,5):pts.append((x+R.uniform(-.12,.12)*i,y+R.uniform(-.12,.12)*i,z*i/4*.8))
    for a,b,k in zip(pts,pts[1:],range(4)):tube('bark',a,b,.19-.03*k,10,.16-.03*k)
    for _ in range(9):
        c=(x+R.uniform(-1,1)*r*.65,y+R.uniform(-1,1)*r*.65,z+R.uniform(-.35,.5)*r);path('bark',[pts[-1],c],.045);leafblob(c,r*.62,n//9,ms)
def palm(x,y,h=8,lean=.4,fr=26):
    pr=(x,y,0);N=14
    for i in range(1,N+1):
        t=i/N;q=(x+lean*t*t,y,h*t);tube('bark',pr,q,.2-.05*t,10,.215-.05*t);pr=q
    top=Vector(pr)
    for i in range(fr):
        a=2*math.pi*i/fr+R.uniform(-.1,.1);el=R.uniform(-.5,1.1);L=R.uniform(2.2,2.9);d=Vector((math.cos(a),math.sin(a),0));old=el<-.25;m='palm2' if old and R.random()<.7 else 'palm1';p=top.copy();v=Vector((d.x*math.cos(el),d.y*math.cos(el),math.sin(el)));sd=Vector((-d.y,d.x,0))
        S=14
        for k in range(S):
            q=p+v*L/S;tube(m,p,q,.022*(1-k/S)+.005,4)
            for s in(-1,1):
                for e in(0,.5):
                    b=p.lerp(q,e);le=.62*math.sin(math.pi*min(1,(k+e+1.5)/(S+1.5)))+.08;tip=b+sd*s*le*.8+v*le*.55+Vector((0,0,-.22*le));w=v*.028;quad(m,tuple(b-w),tuple(b+w),tuple(tip+w*.2),tuple(tip-w*.2))
            p=q;v=(v+Vector((0,0,-.13-.03*k/3))).normalized()
def cypress(x,y,h=8,r=.8,n=9000):
    tube('bark',(x,y,0),(x,y,h*.5),.12)
    for _ in range(n):
        t=R.random();rr=r*(math.sin(math.pi*min(1,t*.86+.14))**.7)*(1-t*.55);a=R.random()*6.283;q=rr*R.random()**.3;p=Vector((x+math.cos(a)*q,y+math.sin(a)*q,.35+t*(h-.35)));u=Vector((R.gauss(0,.4),R.gauss(0,.4),1)).normalized();s=u.orthogonal().normalized();k=.13
        quad(R.choice(('leaf3','leaf3','leaf1')),*(tuple(p+u*i*k+s*j*k*.4) for i,j in((-1,0),(0,-1),(1,0),(0,1))))
# ---------- building
def tris(f,u0,u1,z0,z1,w,op):
    z=z1;lo=z0+(z1-z0)*op
    while z>lo:
        f.box('tris',u0,w,max(lo,z-.052),u1,w+.022,z-.006);z-=.058
    f.box('dark',u0,w-.02,lo,u1,w-.012,z1)
def win(f,u,z,wd,h,nt_,w=0,shut=None):
    f.box('alu',u-.05,w-.02,z-.05,u+wd+.05,w+.03,z+h+.05);lit=nt_ and R.random()<.55
    f.box('lit' if lit else 'glass',u,w+.0,z,u+wd,w+.036,z+h);f.box('alu',u+wd/2-.025,w,z,u+wd/2+.025,w+.055,z+h)
    if not lit and R.random()<.5:f.box('curt',u+.03,w+.036,z+.05,u+wd*.45,w+.038,z+h-.05)
    op=R.choice((0,.25,.5,.7,1,1)) if shut is None else shut
    if op<1:tris(f,u,u+wd,z,z+h,w+.055,op)
    f.box('white',u-.12,w,z-.1,u+wd+.12,w+.1,z-.05)
def ac(f,u,z,w=0):
    f.box('white',u,w+.08,z,u+.82,w+.4,z+.58);f.tube('grey',(u+.32,w+.401,z+.29),(u+.32,w+.41,z+.29),.23,18);f.tube('white',(u+.32,w+.41,z+.29),(u+.32,w+.414,z+.29),.07,12)
    for k in range(5):f.box('white',u+.1,w+.41,z+.1+k*.09,u+.55,w+.416,z+.108+k*.09)
    f.box('rust',u+.08,w,z-.05,u+.12,w+.38,z);f.box('rust',u+.7,w,z-.05,u+.74,w+.38,z);path('white',[f.p(u+.86,w+.2,z+.2),f.p(u+.95,w+.05,z+.1),f.p(u+.95,w+.05,z-.9)],.022)
def dud(f,u,w,z):
    f.tube('tank',(u,w,z+1.25),(u+1.35,w,z+1.25),.29,18)
    for a in(.15,1.2):f.box('grey',u+a,w-.2,z,u+a+.04,w-.16,z+1.1);f.box('grey',u+a,w+.2,z,u+a+.04,w+.24,z+1.1)
    a=f.p(u,w+.35,z+.95);b=f.p(u+1.35,w+.35,z+.95);c=f.p(u+1.35,w+1.75,z+.12);d=f.p(u,w+1.75,z+.12);quad('panel',a,b,c,d);path('alu',[a,b,c,d,a],.025);path('white',[f.p(u+1.4,w,z+1.2),f.p(u+1.45,w+.3,z+.9),f.p(u+1.45,w+1.7,z+.1)],.02)
CL=('red','white','blue','yellow','cyan','white','pink','green')
def laundry(f,u0,u1,w,z):
    f.tube('grey',(u0,w,z),(u1,w,z),.006,4);u=u0+.08
    while u<u1-.35:
        k=R.uniform(.25,.5);h=R.uniform(.35,.75);m=R.choice(CL);quad(m,f.p(u,w,z),f.p(u+k,w+.01,z),f.p(u+k*.97,w+.05,z-h),f.p(u+.03,w+.03,z-h*R.uniform(.9,1)));u+=k+.06
def building(f,L,fl,col,nt_=False,depth=10,shops=None,pil=False,fh=3,bal=.5,name='b',old=1,gh=3.4,style='shikun'):
    pm=name;mat(pm,col,.92,stain=.3*old,bump=.5,bscale=70);H=gh+fl*fh
    f.box(pm,0,-depth,gh,L,0,H);f.box('white',-.12,-depth-.1,H,L+.12,.12,H+.16);f.box(pm,0,-.18,H+.16,L,0,H+.85);f.box(pm,0,-depth,H+.16,.18,0,H+.85);f.box(pm,L-.18,-depth,H+.16,L,0,H+.85)
    n=max(1,round(L/3.6));bw=L/n;ty=[]
    for i in range(n):ty.append(('b','w')[R.random()>bal])
    if 'b' not in ty:ty[n//2]='b'
    for fi in range(fl):
        z=gh+fi*fh;f.box('white' if old<.6 else pm,0,0,z-.12,L,.05,z+.05)
        for i in range(n):
            u=i*bw
            if ty[i]=='b':
                a,b=u+.35,u+bw-.35;q=R.random()
                f.box(pm,a,0,z-.14,b,1.25,z)
                if q<.35: # closed balcony
                    f.box(pm,a,1.13,z,b,1.25,z+.95);f.box(pm,a,0,z,a+.1,1.25,z+fh-.25);f.box(pm,b-.1,0,z,b,1.25,z+fh-.25);f.box('white',a,0,z+fh-.3,b,1.27,z+fh-.16);f.box('lit' if nt_ and R.random()<.6 else 'glass',a+.1,1.16,z+.95,b-.1,1.18,z+fh-.3)
                    m=(a+b)/2
                    for x0,x1 in((a+.1,m-.03),(m+.03,b-.1)):tris(f,x0,x1,z+.97,z+fh-.32,1.2,R.choice((0,.2,.45,.7)))
                else:
                    f.box('dark',a+.2,-.02,z+.02,b-.2,.01,z+2.35);f.box('lit' if nt_ and R.random()<.6 else 'glass',a+.25,.01,z+.05,b-.25,.03,z+2.3);f.box('alu',(a+b)/2-.03,.03,z,(a+b)/2+.03,.06,z+2.3)
                    if R.random()<.6:tris(f,a+.25,b-.25,z+.05,z+2.3,.05,R.choice((.4,.6,.8)))
                    if R.random()<.55 or old<.6:
                        f.box(pm,a,1.13,z,b,1.25,z+1.02);f.box(pm,a,0,z,a+.1,1.25,z+1.02);f.box(pm,b-.1,0,z,b,1.25,z+1.02);f.box('white',a-.03,1.09,z+1.02,b+.03,1.29,z+1.08)
                    else:
                        f.box('grey',a,1.18,z+1,b,1.23,z+1.05);x=a
                        while x<b:f.box('grey',x,1.19,z,x+.02,1.21,z+1);x+=.12
                    if R.random()<.5:laundry(f,a+.1,b-.1,1.36,z+.98)
                    if R.random()<.35:leafblob(f.p(a+.5,1.0,z+1.25),.32,160,s=.07)
                    if R.random()<.3:ac(f,b-1.2,z+1.4,.0)
            else:
                k=R.random()
                if k<.6:win(f,u+.5,z+.95,1.35,1.25,nt_);  (ac(f,u+2.15,z+.35) if R.random()<.7 else None)
                else:win(f,u+.35,z+.95,1.2,1.25,nt_);win(f,u+2.05,z+1.35,.65,.8,nt_)
        if R.random()<.8:pass
    for u in(.12,L-.2):f.tube('white',(u,.06,.3),(u,.06,H),.045)
    # roof
    u=.8
    while u<L-1.6:dud(f,u,-3.2+R.uniform(-.5,.8),H+.2);u+=R.uniform(1.9,2.6)
    f.tube('grey',(L*.7,-1,H),(L*.7,-1,H+3.6),.02)
    for k in range(5):f.tube('grey',(L*.7-.6+.08*k,-1,H+3.4-.3*k),(L*.7+.6-.08*k,-1,H+3.4-.3*k),.009,4)
    f.box(pm,L*.35,-6,H,L*.35+3,-3.8,H+2.5)
    # ground
    if pil:
        f.box('dark',0,-depth,0,L,-6,gh)
        for i in range(n+1):f.box(pm,min(i*bw,L-.35),-.4,0,min(i*bw,L-.35)+.35,-.05,gh)
        e=(n//2)*bw+.6;f.box(pm,e-.4,-6,0,e+3,-2.4,gh);f.box('lit' if nt_ else 'shopg',e+.3,-2.42,0,e+1.8,-2.38,2.4);f.box('alu',e+1.02,-2.38,0,e+1.08,-2.34,2.4);f.box('alu',e+2,-2.4,1.0,e+2.8,-2.2,2.0)
        for k in range(2):
            for j in range(4):f.box('grey',e+2.03+j*.19,-2.2,1.03+k*.5,e+2.19+j*.19,-2.19,1.45+k*.5)
    else:
        f.box(pm,0,-depth,0,L,-.1,gh);sh=shops or [];w=L/max(1,len(sh))
        for i,(nm,sg,tx,aw) in enumerate(sh):
            a,b=i*w+.15,(i+1)*w-.15;f.box('dark',a,-.12,0,b,-.08,2.65);f.box('lit' if nt_ else 'shopg',a+.06,-.08,.35,b-1.1,-.06,2.6);f.box('lit' if nt_ else 'shopg',b-1.0,-.08,.04,b-.06,-.06,2.6);f.box('alu',b-1.1,-.08,0,b-1.0,-.02,2.6);f.box('alu',a,-.1,.28,b-1.05,-.02,.36);f.box('alu',a,-.1,2.58,b,-.02,2.66)
            f.box('alu',a-.03,0,2.66,b+.03,.2,3.32);f.box(sg,a,.2,2.69,b,.215,3.29);text(nm,.62 if len(nm)<9 else .5,f.M((a+b)/2,.225,2.98),tx)
            if aw:
                k=a;j=0
                while k<b-.01:
                    e=min(b,k+.3);m=aw if j%2==0 else 'white';quad(m,f.p(k,.18,2.68),f.p(e,.18,2.68),f.p(e,1.55,2.22),f.p(k,1.55,2.22));quad(m,f.p(k,1.55,2.22),f.p(e,1.55,2.22),f.p(e,1.56,2.0),f.p(k,1.56,2.0));k=e;j+=1
def street(L=70,x0=-3.4,x1=3.3,sw=3.2,blue=True):
    boxw('asph',(x0,-12,-.3),(x1,L,0))
    for s,x in((-1,x0),(1,x1)):
        y=-12;k=0
        while y<L:
            a,b=sorted((x,x+s*.16));m=('curbb' if k%2 else 'curbw') if blue else 'curbg';boxw(m,(a,y+.01,-.2),(b,y+.99,.14));y+=1;k+=1
        a,b=sorted((x+s*.16,x+s*(sw+.16)));boxw('pave',(a,-12,-.3),(b,L,.13))
    y=-8
    while y<L:boxw('white',(-.06,y,.001),(.06,y+2.2,.006));y+=5
def pole(x,y,h=8.5,side=1):
    tube('grey',(x,y,0),(x,y,h),.07,10,.05);path('grey',[(x,y,h),(x+side*.8,y,h+.25),(x+side*1.7,y,h+.2)],.035);boxw('grey',(x+side*1.5-.25,y-.1,h+.1),(x+side*1.5+.35,y+.1,h+.24));boxw('lamp',(x+side*1.5-.2,y-.08,h+.085),(x+side*1.5+.3,y+.08,h+.1))
def wires(pts,sag=.5,r=.011):
    for a,b in pts:
        P=[]
        for k in range(13):
            t=k/12;P.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-sag*4*t*(1-t)))
        path('black',P,r,4)
def bin_(x,y):
    boxw('green',(x-.55,y-.38,.25),(x+.55,y+.38,1.15));hexa('green',[(x-.6,y-.43,1.15),(x+.6,y-.43,1.15),(x+.6,y+.43,1.15),(x-.6,y+.43,1.15),(x-.55,y-.3,1.32),(x+.55,y-.3,1.32),(x+.55,y+.4,1.3),(x-.55,y+.4,1.3)])
    for a in(-.45,.45):
        for b in(-.3,.3):tube('rubber',(x+a-.03,y+b,.23),(x+a+.03,y+b,.23),.1,12)
def signpost(x,y,he,ar=None,en=None,h=2.7):
    tube('grey',(x,y,0),(x,y,h+.35),.03);w=max(len(he)*.13,len(en or '')*.075,.6)+.18;f=1;boxw('white',(x-w/2,y-.03,h-.32),(x+w/2,y-.012,h+.3));boxw('blue',(x-w/2+.018,y-.036,h-.302),(x+w/2-.018,y-.03,h+.282))
    B=Matrix.Rotation(math.pi/2,4,'X')
    text(he,.24,Matrix.Translation((x,y-.04,h+(.12 if en else 0)))@B,'white',ext=.002)
    if en:text(en,.13,Matrix.Translation((x,y-.04,h-.17))@B,'white',font='heebolat.ttf',ext=.002,rev=False)
def car(x,y,rot=0,col='carw',kind='sedan',plate=True,wh='alu'):
    prof={'sedan':[(-2.15,.35),(-2.2,.75),(-2.1,.95),(-1.45,1.0),(-.85,1.42),(.55,1.45),(1.2,1.02),(2.0,.88),(2.2,.62),(2.15,.33)],'jeep':[(-1.95,.55),(-1.98,1.05),(-1.93,1.12),(-1.88,1.78),(.35,1.8),(.72,1.14),(1.85,1.08),(1.92,.8),(1.9,.5)],'sport':[(-2.2,.3),(-2.25,.72),(-2.0,.86),(-1.3,.9),(-.5,1.16),(.3,1.17),(1.15,.82),(2.1,.6),(2.3,.42),(2.25,.26)],'hatch':[(-1.9,.35),(-1.95,.9),(-1.75,1.25),(-1.35,1.5),(.4,1.52),(1.1,1.05),(1.8,.92),(1.98,.65),(1.95,.33)]}[kind]
    W=.86;me=D.meshes.new('car');v=[];fc=[];n=len(prof)
    for s in(-1,1):
        for px,pz in prof:
            t=max(0,(pz-.95)/.5);v.append((px,s*W*(1-.2*t),pz))
    fc=[tuple(range(n)),tuple(n+i for i in reversed(range(n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me.from_pydata(v,[],fc);me.update();o=D.objects.new('car',me);me.materials.append(MATS[col]);b=o.modifiers.new('b','BEVEL');b.width=.09;b.segments=4;b.limit_method='ANGLE';b.angle_limit=.35
    for p in me.polygons:p.use_smooth=True
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z');o.matrix_world=M;bpy.context.scene.collection.objects.link(o)
    def P(p):return tuple(M@Vector(p))
    def hx(m,a):hexa(m,[P(q) for q in a])
    jp=kind=='jeep';sp=kind=='sport';g=[(px,pz) for px,pz in prof if pz>(.84 if sp else .99)];xs=[p[0] for p in g];a,bb=min(xs),max(xs)
    for s in(-1,1):
        yb,yt=s*(W-.005),s*(W*.83);T=1.38;Z=1.0
        if jp:T=1.7;Z=1.16
        if sp:T=1.1;Z=.9
        for q in([(a+(.5 if sp else .22),Z),(-.12,Z),(-.12,T),({'sedan':-.78,'hatch':-1.3,'jeep':-1.72,'sport':-.5}[kind],T)],[(-.04,Z),({'sedan':bb-.18,'hatch':bb-.18,'jeep':.6,'sport':.85}[kind],Z),({'jeep':.27,'sport':.3}.get(kind,.45),T),(-.04,T)]):
            pts=[]
            for px,pz in q:
                k=(pz-.95)/.5;k=min(k,1.7);yy=s*(W*(1-.2*max(0,k))+.012);pts.append(P((px,yy,pz)))
            quad('glass',*(pts if s<0 else pts[::-1]))
        Rw=.43 if jp else .35 if sp else .32
        for wx in{'sedan':(-1.3,1.35),'hatch':(-1.15,1.2),'jeep':(-1.2,1.22),'sport':(-1.35,1.4)}[kind]:
            tube('rubber',P((wx,s*(W-.17),Rw)),P((wx,s*(W+.015),Rw)),Rw,28);tube(wh,P((wx,s*W,Rw)),P((wx,s*(W+.025),Rw)),Rw*.64,20);tube('dark',P((wx,s*(W-.3),Rw+.04)),P((wx,s*(W+.006),Rw+.04)),Rw+.07,28);[tube('dark',P((wx,s*(W+.02),Rw)),P((wx+Rw*.5*math.cos(a*1.257),s*(W+.029),Rw+Rw*.5*math.sin(a*1.257))),.02,5) for a in range(5)]
        tube('black',P((-.0,s*(W+.0),.85)),P((.02,s*(W+.0),.85)),.0,4)
        boxs=[(.75,1.0),(1.0,1.18)]
        mz=-.12 if sp else .16 if jp else 0;mx=-.05 if sp else -.25 if jp else 0;hx(col,[(q0+mx,s*(W+q1-.04),q2+mz) for q0,q1,q2 in((.82,.02,.98),(1.0,.02,.98),(1.0,.2,.98),(.82,.2,.98),(.85,.02,1.14),(.98,.02,1.14),(.98,.19,1.14),(.85,.19,1.14))])
    xb=min(p[0] for p in prof);xf=max(p[0] for p in prof)
    if jp:wr=[(-1.93,1.2),(-1.885,1.7)];wf=[(.68,1.2),(.38,1.74)]
    elif sp:wr=[(-1.25,.92),(-.55,1.15)];wf=[(1.05,.86),(.35,1.15)]
    elif kind=='sedan':wr=[(-1.38,1.05),(-.9,1.39)];wf=[(1.12,1.07),(.62,1.41)]
    else:wr=[(-1.72,1.05+.18),(-1.42,1.46)];wf=[(1.02,1.1),(.47,1.48)]
    for (p,q),off in((wr,-.02),(wf,.02)):
        ya=W*.84;yb=W*.74;quad('glass',P((p[0]+off,-ya,p[1]+.015)),P((p[0]+off,ya,p[1]+.015)),P((q[0]+off,yb,q[1]+.015)),P((q[0]+off,-yb,q[1]+.015)))
    for s in(-1,1):
        boxq=lambda m,x0,y0,z0,x1,y1,z1:hx(m,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)])
        boxq('red',xb-.015,s*.78-.1,.68,xb+.1,s*.78+.1,.86);boxq('white',xf-.12,s*.68-.16,.64,xf+.012,s*.68+.16,.78)
    boxq=lambda m,x0,y0,z0,x1,y1,z1:hx(m,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)])
    boxq('yellow',xb-.03,-.26,.5,xb+.02,.26,.62);boxq('yellow',xf-.02,-.26,.42,xf+.03,.26,.54);boxq('black',xb-.02,-.8,.3,xb+.1,.8,.42);boxq('black',xf-.1,-.8,.28,xf+.02,.8,.4)
def world(t):
    sc=bpy.context.scene;w=D.worlds.new('w');sc.world=w
    try:w.use_nodes=True
    except Exception:pass
    n=w.node_tree.nodes;l=w.node_tree.links;bg=next(x for x in n if x.type=='BACKGROUND')
    if t=='n':
        tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],s.inputs[0]);l.new(s.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(.10,.085,.10,1);e[1].color=(.004,.008,.028,1);e[1].position=.55;l.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.75;return
    sky=n.new('ShaderNodeTexSky');sky.sky_type='MULTIPLE_SCATTERING';sky.sun_elevation=math.radians(42 if t=='d' else 7);sky.sun_rotation=math.radians(118 if t=='d' else 96);sky.sun_size=math.radians(.9);sky.sun_intensity=.55 if t=='d' else .8
    for k,v in(('air_density',1),('aerosol_density',1.6),('dust_density',1.6)):
        if hasattr(sky,k):setattr(sky,k,v)
    l.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.13 if t=='d' else .3
def cam(loc,look,fov=62):
    c=D.cameras.new('c');o=D.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle=math.radians(fov);bpy.context.scene.camera=o;return o
def render(path,w,h,spp=40,alpha=False,exp=0):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=3;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=alpha;s.view_settings.view_transform='AgX';s.view_settings.exposure=exp
    try:s.view_settings.look='AgX - Punchy'
    except Exception:pass
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.filepath=os.path.abspath(path);s.render.threads_mode='AUTO';bpy.ops.render.render(write_still=True)
def roof(f,u0,u1,w0,w1,z,h,ov=.5,m='tile'):
    a,b,c,d=(u0-ov,w0-ov),(u1+ov,w0-ov),(u1+ov,w1+ov),(u0-ov,w1+ov);k=(w1-w0)/2+ov;L=(u1-u0)+2*ov;r=min(k,L/2-.4);r1=f.p(u0-ov+r,(w0+w1)/2,z+h);r2=f.p(u1+ov-r,(w0+w1)/2,z+h);A,B_,C_,D_=[f.p(q[0],q[1],z) for q in(a,b,c,d)]
    def rib(p0,p1,q0,q1):
        n=int((Vector(p1)-Vector(p0)).length/.22);P0,P1,Q0,Q1=map(Vector,(p0,p1,q0,q1))
        quad(m,p0,p1,q1,q0)
        for i in range(n+1):
            t=i/n;tube(m,P0.lerp(P1,t),Q0.lerp(Q1,t),.075,6)
    rib(A,B_,r1,r2);rib(D_,C_,r1,r2);rib(A,D_,r1,r1);rib(B_,C_,r2,r2);tube(m,r1,r2,.13,8)
    for p,q in((A,r1),(D_,r1),(B_,r2),(C_,r2)):tube(m,p,q,.11,8)
def hedge(x0,x1,y0,y1,h,n,ms=('leaf1','leaf2','leaf3'),fl=None):
    boxw('leaf3',(x0+.12,y0+.1,0),(x1-.12,y1-.1,h-.12))
    for _ in range(n):
        p=Vector((R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(.05,h)));s=R.randrange(3)
        if s==0:p.x=R.choice((x0,x1))
        elif s==1:p.z=h
        p+=Vector([R.gauss(0,.05) for _ in range(3)]);a=Vector([R.gauss(0,1) for _ in range(3)]).normalized();b=a.orthogonal().normalized();k=.09
        quad(fl if fl and R.random()<.4 else R.choice(ms),*(tuple(p+a*i*k+b*j*k*.6) for i,j in((-1,0),(0,-1),(1,0),(0,1))))
def ground(m,z=-.06,x0=-300,x1=300,y0=-30,y1=400):quad(m,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z))
def hills(m,y,h,n=40,seed=1,x0=-160,x1=160,dep=60):
    q=random.Random(seed);ph=[(q.uniform(.01,.05),q.random()*6,q.uniform(.4,1)) for _ in range(5)];H=lambda x:h*(.55+sum(a*math.sin(f*x+p) for f,p,a in ph)/6)
    for i in range(n):
        a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n
        for k in range(8):
            t0,t1=k/8,(k+1)/8;s=lambda t:math.sin(t*math.pi/2);quad(m,(a,y+dep*t0,H(a)*s(t0)),(b,y+dep*t0,H(b)*s(t0)),(b,y+dep*t1,H(b)*s(t1)),(a,y+dep*t1,H(a)*s(t1)))
def rough(m,x0,x1,y0,y1,st=.5,am=.05,z=0,seed=3):
    q=random.Random(seed);nx,ny=int((x1-x0)/st),int((y1-y0)/st);v,f=bat(m);i0=len(v)
    for j in range(ny+1):
        for i in range(nx+1):v.append((x0+i*st,y0+j*st,z+q.uniform(-am,am)))
    for j in range(ny):
        for i in range(nx):a=i0+j*(nx+1)+i;f.append((a,a+1,a+nx+2,a+nx+1))
def tent(x,y,w,l,h,rot=0):
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z');P=lambda a,b,c:tuple(M@Vector((a,b,c)));N=10
    for s in(-1,1):
        for j in range(N):
            for i in range(6):
                g=lambda a,b:(s*w/2*(1-a/6),-l/2+l*b/N,h*(a/6)-.13*math.sin(math.pi*a/6)*(1+.5*math.sin(b*1.9))-.0);quad('canvas',P(*g(i,j)),P(*g(i,j+1)),P(*g(i+1,j+1)),P(*g(i+1,j)))
    for e in(-1,1):
        yy=e*l/2
        if e>0:quad('canvas',P(-w/2,yy,0),P(w/2,yy,0),P(.0,yy,h),P(-.01,yy,h))
        else:
            quad('canvas',P(-w/2,yy,0),P(-.75,yy-.05,0),P(-.06,yy,h*.94),P(-.06,yy,h));quad('canvas',P(w/2,yy,0),P(.65,yy-.12,0),P(.06,yy,h*.94),P(.06,yy,h));quad('dark',P(-.9,yy+.4,0),P(.9,yy+.4,0),P(.06,yy+.3,h*.93),P(-.06,yy+.3,h*.93))
        tube('wood',P(0,yy,0),P(0,yy,h+.12),.045)
        path('wood',[P(0,yy,h),P(0,yy+e*1.9,0)],.01,4)
    for s in(-1,1):
        for j in range(5):b=-l/2+l*j/4;path('wood',[P(s*w/2*.55,b,h*.45),P(s*(w/2+.9),b,0)],.008,4)
def shack(f,L,Dp,h,m='tin',nt_=False,door='green'):
    def corr(u0,u1,w,z0,z1):
        n=int((u1-u0)/.05);
        for i in range(n):
            a,b=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;wa,wb=w+.018*math.sin(i*1.05),w+.018*math.sin((i+1)*1.05);quad(R.choice((m,m,m,m,'rust')) if (i//12)%5==2 else m,f.p(a,wa,z0),f.p(b,wb,z0),f.p(b,wb,z1),f.p(a,wa,z1))
    corr(0,L,0,0,h);f.box(m,0,-Dp,0,.03,0,h);f.box(m,L-.03,-Dp,0,L,0,h)
    n=int(L/.09)
    for i in range(n+4):u=-.25+i*.09*(L+.5)/(L+.4);f.tube(m,(u,.45,h-.02),(u,-Dp-.3,h+.55),.036,5)
    quad(m,f.p(-.3,.45,h-.02),f.p(L+.3,.45,h-.02),f.p(L+.3,-Dp-.3,h+.55),f.p(-.3,-Dp-.3,h+.55))
    f.box(door,L*.42,.02,0,L*.42+.85,.06,1.95);f.box('wood',L*.42-.07,.0,0,L*.42,.08,2.02);f.box('wood',L*.42+.85,0,0,L*.42+.92,.08,2.02);f.box('lit' if nt_ else 'glass',L*.12,.02,1.05,L*.12+.8,.05,1.75);f.box('wood',L*.12-.05,.03,1.37,L*.12+.85,.07,1.43);f.box('wood',L*.12+.37,.03,1.0,L*.12+.43,.07,1.8)
    for k in range(6):f.tube('dark',(R.uniform(.2,L),-R.uniform(.2,Dp-.3),h+.25),(R.uniform(.2,L),-R.uniform(.2,Dp-.3),h+.32),.12,7) if k<2 else None
def extra():
    mat('canvas',(.55,.47,.33),.95,stain=.4,bump=.35,bscale=9);mat('wood',(.24,.16,.09),.9,stain=.45,bump=.6,bscale=30);mat('tin',(.42,.44,.45),.42,.75,stain=.45);mat('tile',(.42,.12,.05),.8,stain=.35,bump=.2);mat('stone',(.62,.52,.38),.95,stain=.4,bump=.7,bscale=9,brick=dict(c2=(.55,.45,.32),m=(.3,.24,.17),w=.62,h=.3,rot=(math.pi/2,0,math.pi/2)));mat('planks',(.42,.29,.17),.85,stain=.35,brick=dict(c2=(.36,.24,.14),m=(.08,.05,.03),w=4,h=.18,rot=(math.pi/2,0,math.pi/2)))
    mat('bougain',(.62,.03,.22),.6);mat('lemon',(.85,.62,.02),.45);mat('gtow',(.10,.17,.22),.06,.35,spec=1);mat('hillm',(.33,.27,.15),1,stain=.55);mat('hillg',(.12,.2,.05),1,stain=.55);mat('pav2',(.55,.5,.43),.9,stain=.3,brick=dict(c2=(.5,.45,.38),m=(.25,.22,.18),w=.6,h=.4))
