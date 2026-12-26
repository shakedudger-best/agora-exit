from veh import *
from mgr import ell
from mgr import torus as tor
import lib
Y0=8.0
def person(x,y,ph,sh,pt,hr,sk,fem=0,bag=None,hat=0):
    for n,c in(('ps',sh),('pt',pt),('ph',hr),('pk',sk)):mat(n,c,.75)
    a=math.sin(ph)*.42
    for s in(-1,1):
        t=s*a;k=(x+s*.09,y+.44*math.sin(t),.90-.44*math.cos(t)+.0);bk=max(0,-math.cos(ph)*s)*.7;an=(k[0],k[1]+.42*math.sin(t-bk),k[2]-.42*math.cos(t-bk));tube('pt',(x+s*.09,y,.90),k,.085,10,.065);tube('pt',k,an,.065,10,.05);ell('black' if hat else 'wht3',(an[0],an[1]+.06,max(.05,an[2]-.02)),(.055,.13,.05),seg=14)
        ar=-t*.9;e=(x+s*.25,y+.28*math.sin(ar),1.36-.28*math.cos(ar));w=(e[0],e[1]+.25*math.sin(ar+.35),e[2]-.25*math.cos(ar+.35));tube('ps',(x+s*.20,y,1.38),e,.055,10,.045);tube('pk',e,w,.042,10,.034);ell('pk',w,(.04,.045,.055),seg=12)
        if bag and s==1:boxw(bag,(w[0]-.03,w[1]-.14,w[2]-.42),(w[0]+.03,w[1]+.14,w[2]-.08));path('wht3',[(w[0],w[1]-.1,w[2]-.08),w,(w[0],w[1]+.1,w[2]-.08)],.008,5)
    ell('ps',(x,y,1.20),(.20,.13,.30));ell('pt',(x,y,.92),(.165,.125,.13));tube('pk',(x,y,1.42),(x,y,1.56),.05,10);ell('pk',(x,y+.01,1.64),(.105,.12,.14));ell('ph',(x,y-.025,1.67),(.115,.125,.13))
    if fem:ell('ph',(x,y-.09,1.52),(.10,.06,.18))
    if hat:ell('ph',(x,y,1.70),(.12,.13,.10));tube('ph',(x,y,1.70),(x,y,1.715),.2,20)
def go(k,fr):
    ph=fr*math.pi/2;mat('wht3',(.85,.85,.83),.5);mat('ora2',(.62,.25,.05),.85,bump=.4,bscale=60)
    if k=='bus':
        x,y=.0,Y0;W=1.25;L=10.5;y0=y;mat('bg',(.02,.36,.16),.3,coat=1);boxw('bg',(x-W,y0,.42),(x+W,y0+L,1.25));boxw('wht3',(x-W,y0,1.25),(x+W,y0+L,3.05));boxw('bg',(x-W-.005,y0-.005,2.75),(x+W+.005,y0+L,3.07));boxw('glass',(x-W+.14,y0-.02,1.55),(x+W-.14,y0,2.62));[boxw('glass',(x+W,y0+.5+j*1.62,1.5),(x+W+.015,y0+1.95+j*1.62,2.6)) for j in range(6)];mat('dsp',(1,.45,.02),.5,emit=3);boxw('black',(x-.7,y0-.03,2.72),(x+.7,y0-.005,3.0));text('5',.24,Matrix.Translation((x,y0-.04,2.86))@Matrix.Rotation(math.pi/2,4,'X'),'dsp',ext=.003,rev=False,font='heebolat.ttf')
        [boxw('red',(x+s*1.08-.09,y0-.02,.75),(x+s*1.08+.09,y0,1.15)) for s in(-1,1)];boxw('yellow',(x-.28,y0-.025,.62),(x+.28,y0,.75));boxw('black',(x-W,y0-.03,.36),(x+W,y0+.1,.5));[tube('rubber',(x+s*(W-.28),y0+yy,.48),(x+s*(W+.01),y0+yy,.48),.48,26) for s in(-1,1) for yy in(2.4,8.4)];[tube('alu',(x+s*W,y0+yy,.48),(x+s*(W+.02),y0+yy,.48),.26,20) for s in(1,) for yy in(2.4,8.4)];boxw('grey',(x-.8,y0+3,3.05),(x+.8,y0+5.5,3.3))
    if k=='mop':
        x,y=.9,Y0;vehicle(5,x,y,math.pi/2);person(x,y-.12,0,(.55,.18,.02),(.03,.04,.07),(.8,.8,.78),(.5,.27,.15));ell('red',(x,y-.12,1.70),(.16,.18,.17))
    if k=='pa':person(4.55,Y0,ph,(.12,.28,.5),(.06,.07,.12),(.03,.015,.008),(.6,.34,.2),bag='wht3')
    if k=='pb':person(-1.1 if 0 else 4.15,Y0,ph,(.6,.10,.25),(.55,.5,.42),(.10,.04,.015),(.62,.36,.22),fem=1,bag='pink')
    if k=='pc':person(4.35,Y0,ph,(.8,.79,.74),(.25,.22,.17),(.45,.34,.18),(.45,.24,.12),hat=1)
    if k in('ct','cs'):
        x,y=2.9,6.2;z=.0
        if k=='ct':
            b=lambda dx,dz,r:ell('ora2',(x+dx,y,z+dz),r,seg=24);b(0,.24,(.21,.085,.09));b(-.24,.33,(.075,.07,.068));b(-.30,.315,(.035,.035,.03));[tube('ora2',(x-.24,y+s*.035,.38),(x-.24,y+s*.05,.44),.022,6,.003) for s in(-1,1)];path('ora2',[(x+.19,y,.27),(x+.29,y,.36+.02*math.sin(ph)),(x+.31+.02*math.cos(ph),y,.47),(x+.36+.03*math.sin(ph),y,.54)],.022,8)
            for i,(dx,s) in enumerate(((-.13,1),(-.13,-1),(.13,1),(.13,-1))):a=math.sin(ph+(i%2)*math.pi+(i//2)*1.6)*.55;tube('ora2',(x+dx,y+s*.045,.22),(x+dx-.10*math.sin(a),y+s*.045,.11),.028,8,.02);tube('ora2',(x+dx-.10*math.sin(a),y+s*.045,.11),(x+dx-.19*math.sin(a),y+s*.045,.015),.02,8,.02)
        else:
            x,y=3.72,5.6;ell('blk',(x,y,.29),(.10,.13,.16),seg=24) if 'blk' in MATS else ell('black',(x,y,.29),(.10,.13,.16),seg=24);ell('black',(x,y-.03,.50),(.075,.07,.07),seg=24);[tube('black',(x+s*.045,y-.03,.55),(x+s*.055,y-.03,.61),.024,6,.003) for s in(-1,1)];[ell('yellow',(x+s*.03,y-.095,.505),(.014,.008,.016),seg=10) for s in(-1,1)];path('black',[(x+.08,y+.05,.16),(x+.22,y+.02,.16),(x+.30,y-.02,.18+.05*math.sin(ph)),(x+.33,y-.04,.26+.10*math.sin(ph))],.022,8);[tube('black',(x+s*.04,y-.09,.30),(x+s*.04,y-.12,.14),.026,8) for s in(-1,1)]
if __name__=='__main__':
    for k,n in(('bus',1),('mop',1),('pa',4),('pb',4),('pc',4),('ct',4),('cs',2)):
        for fr in range(n):
            bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();R.seed(3);std();extra();cars_std();world('d');go(k,fr if k!='cs' else fr*2+1);flush(('rubber','ora2','black'));cam(*CAM,64)
            me=D.meshes.new('g');me.from_pydata([(-30,-30,.13 if k in('pa','pb','pc','cs') else 0),(30,-30,.13 if k in('pa','pb','pc','cs') else 0),(30,60,.13 if k in('pa','pb','pc','cs') else 0),(-30,60,.13 if k in('pa','pb','pc','cs') else 0)],[],[(0,1,2,3)]);o=D.objects.new('g',me);o.is_shadow_catcher=True;bpy.context.scene.collection.objects.link(o)
            for o2 in list(bpy.context.scene.collection.objects):
                if k in('pa','pb','pc','cs') and o2.type in('MESH','FONT') and o2.name!=o.name:o2.location.z+=.13
            render(f'/tmp/mv/{k}{fr}.png',720,1040,22,True)
    c=bpy.context.scene;from bpy_extras.object_utils import world_to_camera_view as w
    bpy.context.view_layer.update();p=w(c,c.camera,Vector((4.55,1e6,1.65)));print('VP',p.x,1-p.y)
