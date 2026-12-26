from veh import *
from mgr import ell,torus
import lib,mgr
mgr.MATS=MATS
def cr(p,n=9):
    P=[Vector(p[0])]+[Vector(q) for q in p]+[Vector(p[-1])];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):t=k/n;o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-1])]
def base():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();R.seed(4);std();extra();cars_std()
    mat('plA',(.80,.74,.62),.9,stain=.18,bump=.3);mat('plB',(.62,.74,.70),.9,stain=.12,bump=.3);mat('plC',(.86,.82,.74),.9,stain=.08,bump=.25);mat('plD',(.74,.79,.83),.85,stain=.05);mat('plE',(.87,.79,.67),.85,stain=.05);mat('plF',(.90,.89,.87),.8)
    mat('conc',(.38,.36,.33),.85,stain=.5,bump=.5,bscale=20);mat('parq',(.45,.27,.13),.35,stain=.2,brick=dict(c2=(.36,.21,.10),m=(.12,.07,.03),w=1.1,h=.14,ms=.004));mat('marb',(.78,.75,.70),.12,stain=.25);mat('marb2',(.88,.87,.85),.08,stain=.12)
    mat('wd',(.30,.16,.07),.5,stain=.3);mat('wd2',(.46,.28,.13),.5,stain=.2);mat('gold',(.8,.52,.14),.25,1);mat('gem',(.02,.28,.33),.12,trans=.0,coat=1);mat('leath',(.22,.09,.045),.4,bump=.25,bscale=60);mat('fab',(.13,.30,.33),.95,bump=.3,bscale=90);mat('ora',(.55,.26,.09),.9,bump=.3,bscale=90);mat('clay',(.62,.33,.17),.9,bump=.5,bscale=12);mat('emb',(1,.22,.03),.6,emit=9);mat('scr',(.05,.35,.10),.3,emit=1.1);mat('scrb',(.10,.28,.55),.3,emit=1.0);mat('wht',(.86,.86,.84),.35);mat('meat',(.24,.09,.04),.55);mat('cof',(.03,.012,.006),.2)
    def tileimg(n,fn,sc):
        m=mat(n,(.5,.5,.5),.32);nn=m.node_tree.nodes;l=m.node_tree.links;b=next(x for x in nn if x.type=='BSDF_PRINCIPLED');g=nn.new('ShaderNodeNewGeometry');mp=nn.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,)*3;t=nn.new('ShaderNodeTexImage');t.image=D.images.load(fn);l.new(g.outputs['Position'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs[0]);l.new(t.outputs[0],b.inputs['Base Color'])
    tileimg('terr','/tmp/rm/terr.png',1/.8);tileimg('paint','/tmp/rm/paint.png',1/.8)
W=[('canvas','dirt'),('tin','conc'),('planks','wd2'),('plA','terr'),('plB','terr'),('plC','paint'),('plD','parq'),('plE','marb'),('plF','marb2')]
def lights():
    w=D.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
    for loc,e,sz,c,t in(((-1.8,-3.6,2.5),95,2.4,(1,.94,.85),(0,1,.9)),((2.4,-3.2,2.4),45,2,(1,.97,.92),(0,1,.9)),((0,.4,2.65),38,1.4,(1,.92,.8),(0,.4,0)),((0,2.6,1.9),70,1.2,(1,.97,.9),(0,0,.4))):
        L=D.lights.new('a','AREA');L.energy=e;L.size=sz;L.color=c;o=D.objects.new('a',L);o.location=loc;o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
def rcam():
    c=D.cameras.new('c');o=D.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=(0,-5.9,1.75);o.rotation_euler=(Vector((0,1,1.18))-Vector(o.location)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(50);bpy.context.scene.camera=o
def shell(h):
    w,f=W[h];X=3.3;Y=2;Z=2.85;a,b,z0,z1=-.95,.95,1.12,2.2
    if h>=6:z0,z1,a,b=.95,2.35,-1.25,1.25
    if h==8:z0,z1,a,b=.55,2.5,-1.7,1.7
    boxw(f,(-X,-3.5,-.1),(X,Y,0))
    if w=='tin':
        def corr(x0,x1,za,zb):
            n=int((x1-x0)/.04)
            for i in range(n):
                p,q=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;quad('tin',(p,Y+.02*math.sin(i*1.1),za),(q,Y+.02*math.sin((i+1)*1.1),za),(q,Y+.02*math.sin((i+1)*1.1),zb),(p,Y+.02*math.sin(i*1.1),zb))
        corr(-X,a,0,Z);corr(b,X,0,Z);corr(a,b,0,z0);corr(a,b,z1,Z)
    elif w=='planks':
        mat('pl2',(.42,.29,.17),.85,stain=.35);z=0
        while z<Z:
            for p,q in((-X,X),) if z+.17<z0 or z>z1 else ((-X,a),(b,X)):boxw('pl2',(p,Y,z),(q,Y+.1,z+.165))
            z+=.18
    else:
        for p,q in(((-X,Y,0),(a,Y+.12,Z)),((b,Y,0),(X,Y+.12,Z)),((a,Y,0),(b,Y+.12,z0)),((a,Y,z1),(b,Y+.12,Z))):boxw(w,p,q)
    sw='pl2' if w=='planks' else w
    for s in(-1,1):boxw(sw,(min(s*X,s*(X+.1)),-3.5,0),(max(s*X,s*(X+.1)),Y,Z))
    boxw('plF' if h>2 else sw,(-X,-3.5,Z),(X,Y,Z+.1))
    fr='wood' if h<3 else 'wht' if h!=8 else 'k2' ;mat('k2',(.03,.03,.035),.4)
    if h:
        for p,q in(((a-.07,Y-.04,z0-.07),(b+.07,Y+.02,z0)),((a-.07,Y-.04,z1),(b+.07,Y+.02,z1+.07)),((a-.07,Y-.04,z0),(a,Y+.02,z1)),((b,Y-.04,z0),(b+.07,Y+.02,z1)),((-.025,Y+.03,z0),(.025,Y+.06,z1))):boxw(fr,p,q)
        if h>2:boxw('wht',(a-.15,Y-.16,z0-.1),(b+.15,Y,z0-.06))
        if h in(3,4,5):boxw('tris',(a-.05,Y-.12,z1+.07),(b+.05,Y,z1+.3));[boxw('tris',(a,Y+.04,z1-.05*(k+1)),(b,Y+.06,z1-.05*k-.008)) for k in range(5)]
    else:
        for x in(-2.1,2.1):tube('wood',(x,Y-.08,0),(x,Y-.08,Z),.05)
        tube('wood',(-X,Y-.08,Z-.12),(X,Y-.08,Z-.12),.045);quad('canvas',(a-.1,Y-.03,z1+.1),(b+.1,Y-.03,z1+.1),(b+.15,Y-.22,z1-.12),(a-.15,Y-.22,z1-.12))
    if h>2:boxw('wht',(-X,Y-.02,0),(X,Y,.1))
    if h==1:[tube('rust',(x,Y-.05,0),(x,Y-.05,Z),.03) for x in(-2.6,2.6)]
    if h in(5,7):  # curtains
        for s in(-1,1):
            for k in range(12):x=s*(b+.06+k*.045);tube('curt' if h==5 else 'red',(x,Y-.1-.03*(k%2),z0-.75 if h==7 else z0-.2),(x,Y-.1-.03*(k%2),z1+.15),.034,8)
        tube('gold',(a-.7,Y-.1,z1+.18),(b+.7,Y-.1,z1+.18),.02)
    if h>=6: # lamps, art
        ell('wht',(-1.05 if h!=8 else 0,-.2,2.55),(.28,.28,.16));tube('black',(-1.05 if h!=8 else 0,-.2,2.6),(-1.05 if h!=8 else 0,-.2,2.85),.01)
    if h==0:hexa('red',[(-1.7,-1.5,.005),(1.7,-1.5,.005),(1.7,.7,.005),(-1.7,.7,.005),(-1.7,-1.5,.02),(1.7,-1.5,.02),(1.7,.7,.02),(-1.7,.7,.02)])
    if h in(1,2,3,7):
        c={1:'blue',2:'red',3:'ora',7:'red'}[h];boxw(c,(-1.5,-1.4,.002),(1.5,.6,.022));boxw('gold' if h==7 else 'white',(-1.4,-1.3,.02),(1.4,.5,.024));boxw(c,(-1.32,-1.22,.022),(1.32,.42,.027))
def gear(i,l):
    if i==0:
        x,y=-2.05,-.75;boxw('blue',(x-.2,y-.15,0),(x+.2,y+.15,.12));[tube('black',(x+.12*math.cos(a),y+.12*math.sin(a),.14),(x-.12*math.cos(a),y-.12*math.sin(a),.14),.008) for a in(0,1.05,2.1)];tube('gold',(x,y,.15),(x,y,.36),.115,24,.075);tube('wood',(x+.07,y-.03,.33),(x+.36,y-.12,.42),.018)
        if l>1:
            boxw('wd',(x+.42,y-.2,.0),(x+1.0,y+.18,.09));[tube('wht',(x+.55+k*.16,y-.05+(k%2)*.1,.1),(x+.55+k*.16,y-.05+(k%2)*.1,.17),.04,16,.05) for k in range(3)];[tube('cof',(x+.55+k*.16,y-.05+(k%2)*.1,.168),(x+.55+k*.16,y-.05+(k%2)*.1,.172),.042,16) for k in range(3)]
        if l>2:tube('wht',(x+.2,y-.42,.02),(x+.2,y-.42,.04),.17,24);[ell('ora',(x+.2+.07*math.cos(a),y-.42+.07*math.sin(a),.07),(.045,.045,.03)) for a in(0,1.2,2.4,3.6,4.8)]
    if i in(1,11):boxw('wd2',(1.45,1.72,1.42),(3.05,2,1.47));[boxw('black',(x,1.8,1.27),(x+.03,2,1.42)) for x in(1.6,2.85)]
    if i==1:
        x=1.72;w=.23 if l<3 else .31;boxw({1:'red',2:'black',3:'black'}[l],(x-w,1.76,1.47),(x+w,1.93,1.47+.26));[tube('tris' if l<3 else 'alu',(x+s*w*.55,1.75,1.6),(x+s*w*.55,1.77,1.6),.085,24) for s in((-1,1) if l>1 else (-1,))];boxw('yellow' if l<2 else 'grey',(x-.02 if l<2 else x-.05,1.75,1.63),(x+w-.04 if l<2 else x+.05,1.765,1.69));tube('chrome',(x-w+.03,1.85,1.73),(x-w-.12,1.85,2.05),.006)
        if l>2:tube('red',(x,1.75,1.55),(x,1.768,1.55),.03,12)
    if i==2:
        if l==3:
            tube('wht',(0,.3,2.72),(0,.3,2.85),.03);ell('gold',(0,.3,2.68),(.13,.13,.07))
            for k in range(4):a=k*1.571+.5;c,s=math.cos(a),math.sin(a);hexa('wd2',[(.12*c-.07*s,.3+.12*s+.07*c,2.66),(.95*c-.1*s,.3+.95*s+.1*c,2.66),(.95*c+.1*s,.3+.95*s-.1*c,2.69),(.12*c+.07*s,.3+.12*s-.07*c,2.69),(.12*c-.07*s,.3+.12*s+.07*c,2.675),(.95*c-.1*s,.3+.95*s+.1*c,2.675),(.95*c+.1*s,.3+.95*s-.1*c,2.705),(.12*c+.07*s,.3+.12*s-.07*c,2.705)])
        else:
            x,y=1.5,.75;z=.32 if l==1 else 1.25;tube('wht',(x,y,0),(x,y,.04),.2,24)
            tube('wht',(x,y,.03),(x,y,z),.022);[torus('chrome',(x,y-.1,z),q,.007,(math.pi/2,0,0)) for q in(.25,.17,.08)];tube('wht',(x,y-.02,z),(x,y+.13,z),.075,16)
            for k in range(3):a=k*2.09;ell('blue',(x+.11*math.cos(a),y-.08,z+.11*math.sin(a)),(.10,.012,.055),rot=(0,-a,0))
    if i==3:
        x,y=.25,-.35;boxw('wd',(x-.45,y-.3,.42),(x+.45,y+.3,.46));[tube('wd',(x+a,y+b,0),(x+a,y+b,.42),.022) for a in(-.4,.4) for b in(-.25,.25)];m={1:'wd2',2:'wd',3:'cof'}[l]
        for s in(-1,1):
            c=x+s*.19;boxw(m,(c-.18,y-.26,.46),(c+.18,y+.26,.50));boxw('tris',(c-.155,y-.235,.50),(c+.155,y+.235,.502))
            for k in range(6):
                q=c-.13+k*.052
                for t,zz in((-1,'red'),(1,'cof')):v,f=bat(zz if k%2 else ('gold' if l==3 else 'wd2'));n=len(v);v+=[(q-.024,y+t*.23,.504),(q+.024,y+t*.23,.504),(q,y+t*.05,.504)];f.append((n,n+1,n+2) if t<0 else (n+1,n,n+2))
        for k in range(14 if l>1 else 9):tube('wht' if k%2 else 'black',(x-.32+(k%7)*.105,y+(-.2 if k<7 else .2),.505),(x-.32+(k%7)*.105,y+(-.2 if k<7 else .2),.525),.022,14)
    if i==4:
        for k in range(l):
            x,y=2.55-k*.62,-.15+k*.55-(.0 if k<2 else .35)
            if k==2:x,y=2.75,.95
            m='wht';ell(m,(x,y,.44),(.24,.24,.025));[tube(m,(x+a,y+b,0),(x+a*.85,y+b*.85,.44),.022,8) for a in(-.22,.22) for b in(-.2,.22)]
            for q in range(7):t=(q-3)*.062;tube(m,(x+t,y+.21,.45),(x+t*1.1,y+.30,.90-abs(t)*.2),.013,6)
            path(m,[(x+(q-4)*.058,y+.30-.004*(q-4)**2*.3,.90+.05*math.cos((q-4)*.35)) for q in range(9)],.026,8)
            for s in(-1,1):path(m,[(x+s*.23,y+.27,.72),(x+s*.27,y+.02,.68),(x+s*.25,y-.2,.62),(x+s*.23,y-.2,.44)],.02,8)
            flush((m,))
    if i==5:
        x,y=1.7,-1.15
        if l<3:
            hexa('black',[(x-.30,y-.17,.38),(x+.30,y-.17,.38),(x+.30,y+.17,.38),(x-.30,y+.17,.38),(x-.38,y-.22,.56),(x+.38,y-.22,.56),(x+.38,y+.22,.56),(x-.38,y+.22,.56)]);[tube('grey',(x+a,y+b,0),(x+a*.8,y+b*.8,.4),.014) for a in(-.33,.33) for b in(-.2,.2)];[ell('emb' if k%3 else 'black',(x-.3+R.random()*.6,y-.15+R.random()*.3,.55),(.045,.04,.03),seg=10) for k in range(38)];[tube('chrome',(x-.37,y-.2+k*.05,.6),(x+.37,y-.2+k*.05,.6),.005,5) for k in range(9)]
            for k in range(5):q=x-.25+k*.125;tube('chrome',(q,y-.3,.625),(q,y+.26,.625),.005,5);[ell('meat',(q,y-.15+j*.085,.63),(.038,.042,.034),seg=12) for j in range(5)]
            if l>1:hexa('tris',[(x-.62,y-.35,.30),(x-.42,y-.35,.30),(x-.42,y-.34,.60),(x-.62,y-.34,.60),(x-.62,y-.33,.30),(x-.42,y-.33,.30),(x-.42,y-.32,.60),(x-.62,y-.32,.60)]) if 0 else boxw('ora',(x+.46,y-.1,.0),(x+.72,y+.12,.36))
        else:
            ell('clay',(x,y+.1,.05),(.52,.46,.62));tube('dark',(x,y-.44,.22),(x,y-.2,.22),.21,24);ell('emb',(x,y-.32,.12),(.14,.06,.09));tube('clay',(x+.12,y+.2,.6),(x+.12,y+.2,.98),.08,14);[ell('tris',(x-.35+k*.18,y-.62,.03),(.11,.09,.025)) for k in range(2)]
    if i==6:
        x,y=-1.2,-.15;ell('gem',(x,y,.16),(.15,.15,.17));tube('gold',(x,y,.0),(x,y,.03),.14,24);tube('gem',(x,y,.28),(x,y,.40),.06,18,.045);torus('gold',(x,y,.40),.05,.014);tube('gold',(x,y,.4),(x,y,.86),.022,14);[ell('gold',(x,y,z),(.045,.045,.035)) for z in(.5,.62,.74)];tube('chrome',(x,y,.86),(x,y,.875),.11,24);tube('clay',(x,y,.88),(x,y,.95),.035,18,.06);[ell('emb',(x+.025*math.cos(a),y+.025*math.sin(a),.965),(.022,.022,.016),seg=10) for a in(0,2,4)]
        for s in((1,) if l<2 else (1,-1)):path('red',cr([(x+s*.04,y,.44),(x+s*.25,y-.12,.46),(x+s*.42,y-.3,.25),(x+s*.40,y-.5,.05),(x+s*.62,y-.62,.03),(x+s*.78,y-.5,.05)]),.016,8);tube('gold',(x+s*.78,y-.5,.05),(x+s*.95,y-.42,.12),.012)
        if l>2:[ell(c,(x+a,y+.42,.12),(.30,.24,.12)) for c,a in(('red',-.45),('ora',.25))]
    if i==7:
        x0,x1,y=-3.05,-1.75,1.5;boxw('wd',(x0,y,.08),(x1,1.98,.72));[boxw('wd2',(x0+.04+k*.64,y-.015,.13),(x0+.62+k*.64,y,.67)) for k in range(2)];[ell('gold',(x0+.58+k*.14,y-.03,.4),(.02,.02,.02),seg=10) for k in range(2)];boxw('wd2',(x0+.08,y+.04,.72),(x0+.68,1.94,.83));tube('black',(x0+.36,y+.24,.835),(x0+.36,y+.24,.85),.19,36);tube('red',(x0+.36,y+.24,.85),(x0+.36,y+.24,.854),.065,20);tube('chrome',(x0+.6,y+.38,.86),(x0+.44,y+.16,.865),.008)
        if l>1:[boxw(['red','blue','yellow','wht','green','pink','cyan'][k%7],(x0+.76+k*.045,y+.12,.72),(x0+.796+k*.045,y+.42,1.02-(k%3)*.01)) for k in range(10)]
        if l>2:[(tube('black',(x0+.25+k*.42,1.975,2.42+(k%2)*.04),(x0+.25+k*.42,1.99,2.42+(k%2)*.04),.15,32),tube(['red','yellow','blue'][k],(x0+.25+k*.42,1.968,2.42+(k%2)*.04),(x0+.25+k*.42,1.98,2.42+(k%2)*.04),.05,20)) for k in range(3)]
    if i==8:
        m=['nyl','fab','leath'][l-1];mat('nyl',(.55,.26,.09),.16,coat=1);x0,x1=-1.05,1.05;y=1.05
        for a,b in((( x0,y+.45,.30),(x1,y+.75,.88)),((x0+.05,y,.18),(x1-.05,y+.5,.46))):
            me=D.meshes.new('s');v=[];(p,q)=(a,b);v=[(p[0],p[1],p[2]),(q[0],p[1],p[2]),(q[0],q[1],p[2]),(p[0],q[1],p[2]),(p[0],p[1],q[2]),(q[0],p[1],q[2]),(q[0],q[1],q[2]),(p[0],q[1],q[2])];me.from_pydata(v,[],[tuple(f) for f in F6]);o=D.objects.new('s',me);me.materials.append(MATS[m]);bv=o.modifiers.new('b','BEVEL');bv.width=.09;bv.segments=5;bpy.context.scene.collection.objects.link(o);[setattr(p_,'use_smooth',True) for p_ in me.polygons]
        for s in(-1,1):ell(m,(s*1.1,y+.33,.42),(.14,.42,.22))
        for k in range(3 if l>1 else 2):n=3 if l>1 else 2;w=1.9/n;ell(m,(-.95+w*(k+.5),y+.2,.50),(w*.49,.26,.09))
        [tube('wd',(a,y+.08,0),(a,y+.08,.19),.03) for a in(-.95,.95)]
        
        if l==3:[ell('yellow',(s*.72,y+.30,.68),(.19,.10,.18),rot=(-.3,0,0)) for s in(-1,1)];boxw('red',(-.5,y-.02,.47),(-.1,y+.5,.585))
        else:ell('yellow' if l>1 else 'red',(-.7,y+.32,.66),(.18,.09,.17),rot=(-.3,0,0))
    if i==9:
        x=-2.4
        if l==1:boxw('wd',(x-.33,1.55,1.05) if 0 else (x-.33,1.6,1.3),(x+.33,1.98,1.80));boxw('scrb',(x-.25,1.585,1.36),(x+.12,1.60,1.74));[tube('chrome',(x+.22,1.58,1.68-k*.1),(x+.22,1.6,1.68-k*.1),.03,14) for k in range(2)];[tube('chrome',(x,1.8,1.8),(x+s*.25,1.8,2.15),.006) for s in(-1,1)];boxw('black',(x-.3,1.7,1.24),(x+.3,1.98,1.3))
        if l==2:boxw('black',(x-.5,1.92,1.3),(x+.5,1.98,1.88));boxw('scrb',(x-.47,1.912,1.33),(x+.47,1.92,1.85));boxw('red',(x-.47,1.908,1.36),(x+.47,1.912,1.44));boxw('black',(x-.25,1.7,1.16),(x+.25,1.9,1.21))
        if l==3:
            boxw('black',(x-.72,1.93,1.22),(x+.72,1.98,2.06));boxw('scr',(x-.69,1.922,1.25),(x+.69,1.93,2.03));boxw('wht',(x-.006,1.918,1.25),(x+.006,1.922,2.03));P=[(x+.12*math.cos(a*.314),1.917,1.64+.12*math.sin(a*.314)) for a in range(21)];path('wht',P,.004,5);[boxw('wht' if k%2 else 'red',(x-.5+k*.17,1.914,1.4+(k*37%5)*.1),(x-.47+k*.17,1.92,1.46+(k*37%5)*.1)) for k in range(6)];[tube('black',(x+s*.62,1.62,.72),(x+s*.62,1.62,1.1),.07,16) for s in()]
    if i==10:
        x=2.25
        if l==1:boxw('wht',(x-.38,1.72,2.02),(x+.38,2,2.52));[boxw('grey',(x-.33,1.712,2.08+k*.05),(x+.14,1.72,2.1+k*.05)) for k in range(8)];[tube('black',(x+.26,1.71,2.4-k*.14),(x+.26,1.72,2.4-k*.14),.04,14) for k in range(2)]
        else:
            boxw('wht',(x-.55,1.76,2.22),(x+.55,2,2.52));boxw('grey',(x-.5,1.75,2.235),(x+.5,1.80,2.27));mat('led',(.1,.9,1),.5,emit=6);boxw('led',(x+.34,1.752,2.36),(x+.46,1.76,2.42))
            if l==3:boxw('wht',(-1.3,1.9,2.58),(1.3,2,2.74));[boxw('grey',(-1.25+k*.1,1.892,2.6),(-1.19+k*.1,1.9,2.72)) for k in range(25)]
    if i==11:
        x=2.62
        if l==1:boxw('red',(x-.13,1.75,1.47),(x+.13,1.96,1.83));boxw('black',(x-.08,1.68,1.47),(x+.08,1.76,1.50));tube('wht',(x,1.72,1.5),(x,1.72,1.57),.03,14);boxw('black',(x-.05,1.69,1.68),(x+.05,1.76,1.73))
        else:
            boxw('chrome',(x-.27,1.72,1.47),(x+.27,1.97,1.52));boxw('chrome',(x-.27,1.84,1.52),(x+.27,1.97,1.92));boxw('chrome',(x-.27,1.70,1.78),(x+.27,1.97,1.92));tube('black',(x-.06,1.72,1.75),(x-.06,1.60,1.72),.018);tube('chrome',(x-.06,1.74,1.72),(x-.06,1.74,1.79),.045,16);tube('wht',(x-.06,1.74,1.53),(x-.06,1.74,1.6),.034,14);tube('black',(x+.15,1.695,1.86),(x+.15,1.70,1.86),.03,16);[tube('wht',(x-.18+k*.12,1.84,1.92),(x-.18+k*.12,1.84,1.98),.035,12) for k in range(4)]
            if l==3:boxw('gold',(x-.275,1.695,1.905),(x+.275,1.70,1.925));[tube('leaf2',(x+.40,1.85,1.6),(x+.40+.1*math.cos(a),1.85+.08*math.sin(a),1.85),.012) for a in range(6)];tube('clay',(x+.40,1.85,1.47),(x+.40,1.85,1.6),.05,14,.065)
def floorcatch():
    for v,f in(([(-3.3,-3.5,.03 if 0 else 0),(3.3,-3.5,0),(3.3,2,0),(-3.3,2,0)],1),([(-3.3,2,0),(3.3,2,0),(3.3,2,2.85),(-3.3,2,2.85)],1)):
        me=D.meshes.new('g');me.from_pydata(v,[],[(0,1,2,3)]);o=D.objects.new('g',me);o.is_shadow_catcher=True;bpy.context.scene.collection.objects.link(o)
SM=('gold','chrome','wht','gem','clay','red','black','grey')
if __name__=='__main__':
    a=sys.argv[1]
    if a=='r':
        for h in(range(9) if len(sys.argv)<3 else map(int,sys.argv[2].split(','))):base();shell(h);flush(('curt','red'));lights();rcam();render(f'/tmp/rm/r{h}.png',800,548,26,True)
    else:
        for i in(range(12) if len(sys.argv)<3 else map(int,sys.argv[2].split(','))):
            for l in(1,2,3):base();gear(i,l);flush(());floorcatch();lights();rcam();render(f'/tmp/rm/g{i}{l}.png',800,548,22,True)
