from lib import *
import lib,bmesh
def ell(m,c,r,cut=None,rot=(0,0,0),seg=40,disp=0):
    if cut:seg=190
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2+4,radius=1)
    if cut:
        dl=[v for v in bm.verts if not cut(v.co)];bmesh.ops.delete(bm,geom=dl,context='VERTS')
    me=D.meshes.new('e');bm.to_mesh(me);bm.free();o=D.objects.new('e',me);o.location=c;o.scale=r;o.rotation_euler=rot;me.materials.append(MATS[m]);bpy.context.scene.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    if cut:s=o.modifiers.new('s','SOLIDIFY');s.thickness=.09;s.offset=1
    return o
def torus(m,c,Rr,r,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=Rr,minor_radius=r,location=c,rotation=rot,major_segments=40,minor_segments=10);o=bpy.context.object;o.data.materials.append(MATS[m])
    for p in o.data.polygons:p.use_smooth=True
SK=[(.80,.50,.35),(.66,.37,.22),(.50,.26,.14),(.36,.17,.09),(.88,.62,.48)]
HC=dict(bk=(.012,.009,.008),br=(.09,.04,.018),bl=(.55,.33,.11),gr=(.42,.42,.42),wh=(.8,.8,.78),rd=(.35,.07,.02))
def bust(sk,hair,hc,shirt,fem=0,beard=0,must=0,glass=0,hat=None,ext=(),wide=1,old=0,smile=1):
    mat('sk',SK[sk],.5,sss=.12);mat('lip',tuple(x*.62 for x in SK[sk]) if not fem else (.45,.06,.07),.45);mat('h',HC[hc],.55);mat('eye',(.008,.006,.006),.12,coat=1);mat('ew',(.85,.85,.83),.3);mat('sh',shirt,.8,bump=.2,bscale=30);mat('w',(.85,.85,.83),.6);mat('k',(.015,.015,.018),.45);mat('gold',(.8,.52,.14),.25,1);mat('ol',(.13,.16,.06),.85);mat('red',(.55,.02,.03),.55);mat('blu',(.02,.10,.42),.5);mat('yel',(.85,.55,.03),.5);mat('gls',(.01,.012,.016),.08);mat('met',(.7,.7,.72),.2,1);mat('kh',(.45,.34,.18),.85)
    ell('sh',(0,.05,-1.95),(1.32*wide,.82,1.15));ell('sk',(0,.02,-.92),(.33,.33,.42))
    ell('sk',(0,0,0),(.80*(.95 if fem else 1),.80,.95 if not fem else .92));ell('sk',(0,-.1,-.42),(.56*wide**.5,.62,.52))
    for s in(-1,1):
        ell('sk',(s*.79,.05,-.05),(.13,.17,.22));ell('ew',(s*.28,-.69,.07),(.135,.07,.12));ell('eye',(s*.27,-.745,.065),(.075,.045,.085));ell('ew',(s*.27-.025,-.787,.10),(.016,.01,.018))
        tube('h',(s*.13,-.78,.30+(.02 if fem else 0)),(s*.45,-.68,.32-(0 if smile else -.05)),.035 if not fem else .022,8,.02)
        if fem:tube('k',(s*.17,-.765,.185),(s*.44,-.69,.17),.018,6)
        if old:tube('lip',(s*.30,-.72,-.12),(s*.48,-.62,-.10),.012,5)
    ell('sk',(0,-.84,-.10),(.10,.13,.14) if not fem else (.075,.10,.10))
    P=[(math.sin(a)*.27,-.70-.03*math.cos(a),-.36-(.09 if smile else -.02)*math.cos(a*1.0)) for a in[-1.1+i*.055 for i in range(41)]];path('lip',[(x,y-(.10 if beard else .02),z) for x,y,z in P],.036 if fem else .028,10);[ell('lip',(P[k][0],P[k][1]-(.10 if beard else .02),P[k][2]),(.036 if fem else .028,)*3,seg=12) for k in(0,-1)]
    up=lambda f:(lambda c:c.z>f(c))
    if hair=='short':ell('h',(0,.05,.10),(.82,.83,.92),up(lambda c:.42 if c.y<-.35 else -.12+.6*max(0,-c.y)))
    if hair=='fade':ell('h',(0,.04,.13),(.79,.80,.92),up(lambda c:.52 if c.y<-.3 else .28))
    if hair=='side':ell('h',(0,.05,.12),(.83,.84,.94),up(lambda c:(.38+.25*c.x) if c.y<-.35 else -.1))
    if hair=='bald':ell('h',(0,.10,-.02),(.80,.80,.86),lambda c:-.25<c.z<.32 and c.y>.05)
    if hair in('long','wavy'):
        ell('h',(0,.08,.10),(.86,.86,.95),up(lambda c:.40+.35*abs(c.x+.25) if c.y<-.42 else -.5))
        for s in(-1,1):
            for k in range(7):ell('h',(s*(.76+.05*math.sin(k*(1.7 if hair=='wavy' else .5))),.12,.12-k*.21),(.20,.30,.24))
        ell('h',(0,.42,-.45),(.74,.40,.85))
    if hair=='curly':
        for _ in range(190):
            a=R.uniform(0,6.283);z=R.uniform(-.25,1);q=math.sqrt(1-z*z) if z<1 else 0;x,y=q*math.cos(a),q*math.sin(a)
            if y<-.35 and z<.50:continue
            ell('h',(x*.88,.06+y*.88,.10+z*.95),(.17,)*3,seg=12)
    if hair=='bun':
        ell('h',(0,.07,.09),(.84,.85,.94),up(lambda c:.45+.2*abs(c.x) if c.y<-.38 else -.45));ell('h',(0,.38,1.02),(.36,.34,.32))
    if hair=='pony':ell('h',(0,.07,.09),(.84,.85,.94),up(lambda c:.45 if c.y<-.38 else -.35));[ell('h',(.55+.08*k,.62,.55-.25*k),(.2-.01*k,.2,.22)) for k in range(6)]
    if beard:
        ell('h',(0,-.13,-.47),(.655*wide**.4,.68,.50 if beard<2 else .72));[ell('h',(q*.70,-.10,-.20),(.13,.26,.30)) for q in(-1,1)]
        if not must:[ell('h',(q*.15,-.80,-.235),(.18,.07,.05),rot=(0,q*.25,0)) for q in(-1,1)]
    if must:
        for s in(-1,1):ell('h',(s*.15,-.80,-.245),(.19,.075,.065),rot=(0,s*.25,0))
    if glass:
        for s in(-1,1):torus('k' if glass==1 else 'gold',(s*.28,-.79,.07),.185,.022,(math.pi/2,0,s*.12));tube('k',(s*.46,-.74,.10),(s*.80,-.05,.08),.018,6)
        tube('k',(-.10,-.82,.10),(.10,-.82,.10),.018,6)
        if glass==2:[ell('gls',(s*.28,-.785,.07),(.185,.03,.185)) for s in(-1,1)]
    if hat=='beret':ell('red' if 'redb' in ext else 'ol',(.10,.02,.72),(.92,.92,.34),rot=(.12,.24,0));torus('k',(0,.0,.55),.80,.05,(.06,.06,0));ell('gold',(-.42,-.72,.70),(.09,.04,.1))
    if hat=='cap':ell('sh',(0,.04,.16),(.86,.87,.92),up(lambda c:.30));o=ell('sh',(0,-.86,.46),(.60,.52,.06),rot=(.18,0,0))
    if hat=='tembel':ell('kh',(0,.03,.36),(.84,.85,.72),up(lambda c:.05));bpy.ops.mesh.primitive_cone_add(radius1=1.22,radius2=.80,depth=.30,location=(0,.03,.42),vertices=48,end_fill_type='NOTHING');o=bpy.context.object;o.data.materials.append(MATS['kh']);[setattr(p,'use_smooth',True) for p in o.data.polygons];o.modifiers.new('s','SOLIDIFY').thickness=.04
    if hat=='helm':ell('orh' if 'orh' in MATS else 'yel',(0,.05,.18),(.92,.98,.90),up(lambda c:.22));[ell('k',(s*.33,-.35,.95),(.09,.32,.05),rot=(.5,0,0)) for s in(-1,1)]
    if hat=='hard':ell('yel',(0,.04,.20),(.90,.92,.86),up(lambda c:.20));torus('yel',(0,-.02,.40),.93,.05);tube('yel',(0,-.7,.75),(0,.8,.85),.07)
    if hat=='scarf':
        ell('sc' if 'sc' in MATS else 'blu',(0,.08,.08),(.88,.88,.97),up(lambda c:.38+.2*abs(c.x) if c.y<-.35 else -.55));ell('blu',(0,-.42,-.98),(.24,.16,.16))
    if 'head' in ext:path('k',[(.84,.02,.0),(.86,.02,.5),(.6,.02,.98),(0,.02,1.13),(-.6,.02,.98),(-.86,.02,.5),(-.84,.02,0)],.045,8);[ell('k',(s*.87,0,-.05),(.10,.2,.24)) for s in(-1,1)];path('k',[(.86,-.1,-.15),(.70,-.65,-.42),(.32,-.88,-.42)],.025,6);ell('k',(.30,-.89,-.42),(.07,.06,.05))
    if 'whistle' in ext:path('red',[(-.45,-.55,-1.0),(-.2,-.82,-1.45),(0,-.86,-1.6),(.2,-.82,-1.45),(.45,-.55,-1.0)],.03,6);ell('met',(0,-.90,-1.68),(.13,.08,.09))
    if 'tie' in ext:hexa('red',[(-.10,-.80,-1.95),(.10,-.80,-1.95),(.10,-.72,-1.95),(-.10,-.72,-1.95),(-.07,-.60,-1.10),(.07,-.60,-1.10),(.07,-.5,-1.10),(-.07,-.5,-1.10)]);[quad('w',(0,-.60,-1.18),(s*.42,-.46,-1.0),(s*.36,-.42,-.86),(0,-.52,-1.02)) for s in(-1,1)]
    if 'col' in ext:[quad('w',(0,-.62,-1.22),(s*.44,-.50,-1.02),(s*.36,-.42,-.84),(0,-.52,-1.02)) for s in(-1,1)]
    if 'chain' in ext:P=[(math.sin(a)*.42,-.58-.10*math.cos(a),-1.02-.26*math.cos(a)) for a in[-1.5+i*.25 for i in range(13)]];path('gold',P,.035,8);ell('gold',(0,-.72,-1.36),(.08,.04,.10))
    if 'ear' in ext:[torus('gold',(s*.82,-.02,-.36),.11,.022,(0,math.pi/2,.4)) for s in(-1,1)]
    if 'pearl' in ext:[ell('ew',(math.sin(a)*.42,-.52-.12*math.cos(a),-.98-.20*math.cos(a)),(.06,)*3,seg=12) for a in[-1.4+i*.28 for i in range(11)]]
    if 'tag' in ext:tube('blu',(-.5,-.5,-1.0),(-.15,-.86,-1.7),.025);tube('blu',(.5,-.5,-1.0),(.15,-.86,-1.7),.025);boxw('w',(-.2,-.92,-2.05),(.2,-.88,-1.65))
    if 'pen' in ext:tube('blu',(.80,-.42,.28),(.76,.30,.34),.035,8)
    if 'bandolier' in ext:tube('ol',(-.95,-.5,-1.1),(.7,-.85,-2.3),.10,8)
C=[dict(sk=1,hair='fade',hc='bk',shirt=(.62,.03,.04),ext=('head',),beard=1),
 dict(sk=0,hair='pony',hc='br',shirt=(.10,.32,.55),fem=1,ext=('pen',)),
 dict(sk=2,hair='short',hc='bk',shirt=(.13,.16,.06),beard=1,hat='beret'),
 dict(sk=1,hair='wavy',hc='bl',shirt=(.75,.10,.35),fem=1,ext=('ear','tag')),
 dict(sk=0,hair='bald',hc='gr',shirt=(.25,.35,.42),must=1,glass=1,old=1,ext=('pen',)),
 dict(sk=2,hair='short',hc='bk',shirt=(.02,.38,.42),hat='helm'),
 dict(sk=4,hair='bun',hc='rd',shirt=(.20,.13,.30),fem=1,glass=1,ext=('pearl',),smile=0),
 dict(sk=0,hair='long',hc='br',shirt=(.70,.38,.05),beard=2,ext=('chain',)),
 dict(sk=1,hair='fade',hc='br',shirt=(.05,.05,.055),glass=2,wide=1.12,ext=('bandolier',),smile=0),
 dict(sk=2,hair='short',hc='gr',shirt=(.13,.16,.06),must=1,hat='beret',ext=('redb','whistle'),wide=1.15,smile=0),
 dict(sk=1,hair='curly',hc='br',shirt=(.45,.05,.40),fem=1,glass=1,ext=('ear',)),
 dict(sk=2,hair='short',hc='bk',shirt=(.75,.32,.02),must=1,hat='hard',wide=1.15,ext=('pen',)),
 dict(sk=4,hair='side',hc='bl',shirt=(.06,.07,.11),fem=1,glass=1,ext=('col','pearl')),
 dict(sk=2,hair='bald',hc='bk',shirt=(.85,.82,.72),must=1,beard=1,hat='tembel',ext=('chain',),wide=1.18),
 dict(sk=0,hair='bun',hc='bk',shirt=(.03,.30,.26),fem=1,glass=1,ext=('head',)),
 dict(sk=1,hair='side',hc='bk',shirt=(.03,.03,.04),ext=('tie',)),
 dict(sk=1,hair='bun',hc='wh',shirt=(.42,.20,.45),fem=1,glass=1,old=1,hat='scarf',ext=('pearl',)),
 dict(sk=2,hair='short',hc='bk',shirt=(.85,.84,.80),glass=2,ext=('chain',),wide=1.1),
 dict(sk=0,hair='curly',hc='rd',shirt=(.10,.12,.30),fem=1,glass=1,old=1,ext=('pearl','tag')),
 dict(sk=1,hair='side',hc='gr',shirt=(.07,.10,.20),ext=('tie',),beard=1,wide=1.05)]
if __name__=='__main__':
    for i in (range(20) if len(sys.argv)<2 else map(int,sys.argv[1].split(','))):
        bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();R.seed(i);world('d');bg=bpy.context.scene.world.node_tree.nodes['Background'];bg.inputs[1].default_value=.09
        bust(**C[i]);flush(('sk','h','lip','k','gold','red','blu','met'))
        for loc,e,sz,c in(((-3,-5,3),260,3,(1,.93,.84)),((4,-3,1),90,3,(.8,.9,1)),((0,4,4),240,2,(1,1,1))):
            L=D.lights.new('a','AREA');L.energy=e;L.size=sz;L.color=c;o=D.objects.new('a',L);o.location=loc;o.rotation_euler=(Vector((0,0,-.3))-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
        cam((1.1,-7.2,.35),(0,0,-.34),25);render(f'/tmp/m/m{i}.png',340,340,24,True)
