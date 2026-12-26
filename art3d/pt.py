from lib import *
import lib
def new():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();BATCH.clear();lib._F.clear();world('d');bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.13
def tcam():
    c=D.cameras.new('c');o=D.objects.new('c',c);bpy.context.scene.collection.objects.link(o);o.location=(0,-17,30);o.rotation_euler=(Vector((0,-.3,0))-Vector(o.location)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(27);bpy.context.scene.camera=o
def imat(name,img,metal=0,rough=.5,bump=False,col=None):
    m=mat(name,col or (.8,.8,.8),rough,metal);n=m.node_tree.nodes;l=m.node_tree.links;b=next(x for x in n if x.type=='BSDF_PRINCIPLED');t=n.new('ShaderNodeTexImage');t.image=D.images.load(img)
    if bump:
        t.image.colorspace_settings.name='Non-Color';bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.16;l.new(t.outputs[0],bp.inputs['Height'])
        ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=9;ns.inputs['Detail'].default_value=12;b2=n.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.12;b2.inputs['Distance'].default_value=.02;l.new(ns.outputs[0],b2.inputs['Height']);l.new(bp.outputs[0],b2.inputs['Normal']);l.new(b2.outputs[0],b.inputs['Normal'])
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.65;r.inputs[3].default_value=rough;r.inputs[4].default_value=rough+.08;l.new(ns.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Roughness'])
    else:
        l.new(t.outputs[0],b.inputs['Base Color']);ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.3;ns.inputs['Detail'].default_value=5;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.12;l.new(ns.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def note(m,z=0,rot=0,dx=0,dy=0,bend=.35,seed=0,ph=0):
    nx,ny=48,24;W,H=13.8,7.1;v=[];uv=[];q=random.Random(seed);f1,f2=q.uniform(-1,1),q.uniform(-1,1);c,s=math.cos(rot),math.sin(rot)
    for j in range(ny+1):
        for i in range(nx+1):
            a,b=i/nx-.5,j/ny-.5;x,y=a*W,b*H;zz=z+bend*(4*a*a)*.8+bend*.18*math.sin(a*9+f1)*b*2+.05*math.sin(b*7+f2)
            zz+=-.05*math.exp(-(x-.3)**2/.02) # fold line
            v.append((x*c-y*s+dx,x*s+y*c+dy,zz));uv.append((i/nx,j/ny))
    fc=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];me=D.meshes.new('n');me.from_pydata(v,[],fc);u=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:u.data[li].uv=uv[me.loops[li].vertex_index]
    o=D.objects.new('n',me);me.materials.append(m);bpy.context.scene.collection.objects.link(o);return o
def disc(k):
    R0=[5.0,5.1,4.3,4.7,4.9,5.0][k];th=.42;n=96;br=k<2;col=(.78,.50,.14) if br else (.60,.61,.62);m=imat('coin',f'/tmp/t/c{k}.png',1,.2,True,col)
    if k==5:
        nn=m.node_tree.nodes;ll=m.node_tree.links;b=next(x for x in nn if x.type=='BSDF_PRINCIPLED');tc=nn.new('ShaderNodeTexCoord');s=nn.new('ShaderNodeVectorMath');s.operation='DISTANCE';s.inputs[1].default_value=(.5,.5,0);ll.new(tc.outputs['UV'],s.inputs[0]);g=nn.new('ShaderNodeMath');g.operation='LESS_THAN';g.inputs[1].default_value=.333;ll.new(s.outputs[1],g.inputs[0]);mx=nn.new('ShaderNodeMix');mx.data_type='RGBA';ll.new(g.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.60,.61,.62,1);mx.inputs[7].default_value=(.80,.53,.17,1);ll.new(mx.outputs[2],b.inputs['Base Color'])
    v=[];uv=[];fc=[];rs=[0,.3,.6,.9,.965,1,1]
    zs=[th]*4+[th,th-.05,0]
    for r_,z in zip(rs,zs):
        for i in range(n):
            t=6.28318*i/n;rr=R0*r_
            if k==4 and r_>.9:
                a=(t%(math.pi/6))-math.pi/12;rr*=math.cos(math.pi/12)/math.cos(a)*.35+.65*(1-.0)*1 if False else rr*0+R0*r_*(math.cos(math.pi/12)/math.cos(a)) if True else 1
            if k in(0,1) or r_<1:pass
            v.append((rr*math.cos(t),rr*math.sin(t),z));uv.append((.5+.49*r_*math.cos(t),.5+.49*r_*math.sin(t)))
    for a in range(len(rs)-1):
        for i in range(n):j=(i+1)%n;fc.append((a*n+i,(a+1)*n+i,(a+1)*n+j,a*n+j))
    me=D.meshes.new('c');me.from_pydata(v,[],fc);u=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:u.data[li].uv=uv[me.loops[li].vertex_index]
    o=D.objects.new('c',me);me.materials.append(m);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(math.radians(-9),math.radians(7),math.radians(4));o.location=(0,.2,.8);return o
def hand():
    mat('skin',(.63,.29,.16),.5,sss=.3,bump=.5,bscale=5,spec=.35);mat('nail',(.72,.44,.36),.25,coat=.6)
    mb=D.metaballs.new('h');mb.resolution=.13;mb.render_resolution=.13;mb.threshold=.12;o=D.objects.new('h',mb);bpy.context.scene.collection.objects.link(o)
    def cap(pts):
        for (a,ra),(b,rb) in zip(pts,pts[1:]):
            A,B=Vector(a),Vector(b);n=max(2,int((B-A).length/.32))
            for i in range(n):
                t=i/n;e=mb.elements.new();e.co=A.lerp(B,t);e.radius=(ra+(rb-ra)*t)*1.42;e.stiffness=1.6
    T=[((12.2,-10.4,-2.4),2.5),((9.9,-7.7,-.6),1.75),((8.0,-5.6,.75),1.16),((7.2,-4.75,1.15),1.24),((6.3,-3.9,1.12),1.06),((5.2,-2.95,.95),1.13),((4.45,-2.3,.8),.92)]
    cap(T);return o
def studio():
    w=bpy.context.scene.world;n=w.node_tree.nodes;l=w.node_tree.links;bg=next(x for x in n if x.type=='BACKGROUND');tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(.5,.35,0);s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],mp.inputs[0]);l.new(mp.outputs[0],s.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;l.new(s.outputs[1],mr.inputs[0]);l.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(.10,.08,.06,1);e[1].color=(.55,.66,.8,1)
    for p,c in((.36,(.25,.21,.17,1)),(.47,(1.5,1.4,1.25,1)),(.56,(.75,.8,.85,1)),(.66,(1.7,1.7,1.65,1)),(.8,(.5,.58,.68,1))):x=e.new(p);x.color=c
    l.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.1;L=D.lights.new('s','SUN');L.energy=2.5;L.angle=.02;L.color=(1,.95,.86);o=D.objects.new('s',L);o.rotation_euler=(.75,.35,.4);bpy.context.scene.collection.objects.link(o)
def catcher(z):
    me=D.meshes.new('g');me.from_pydata([(-6.7,-3.4,z),(6.7,-3.4,z),(6.7,3.4,z),(-6.7,3.4,z)],[],[(0,1,2,3)]);o=D.objects.new('g',me);o.is_shadow_catcher=True;bpy.context.scene.collection.objects.link(o)
W,H=1000,860
a=sys.argv[1]
if a=='n':
    for v in(20,50,100,200,60):
        new();note(imat('n',f'/tmp/t/n{v}.png',0,.42),.45,math.radians(-3),0,.3,.35,1);tcam();render(f'/tmp/t/N{v}.png',W,H,40,True)
        new();m=imat('n',f'/tmp/t/n{v}.png',0,.45);mat('paper',(.75,.73,.68),.8)
        for i in range(16):q=random.Random(i+v);note(m,-1.35+i*.1,math.radians(q.uniform(-3.5,1.5)+(4 if i==15 else 0)),q.uniform(-.16,.16),.1+q.uniform(-.14,.14),.35,i)
        tcam();render(f'/tmp/t/W{v}.png',W,H,40,True)
if a=='c':
    for k in(0,2,5):new();studio();disc(k);tcam();render(f'/tmp/t/C{k}.png',W,H,48,True)
if a=='h':
    new();h=hand();mb=h;dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(h.evaluated_get(dg));o=D.objects.new('hm',me);bpy.context.scene.collection.objects.link(o);D.objects.remove(h);me.materials.clear();me.materials.append(MATS['skin'])
    for p in me.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SMOOTH');s.iterations=6
    # nail
    d=(Vector((4.45,-2.3,.8))-Vector((7.2,-4.75,1.15))).normalized();up=Vector((0,0,1));sd=d.cross(up).normalized();nn=sd.cross(d).normalized();v=[];n=18;c=Vector((4.95,-2.75,.0))
    for j in range(n+1):
        for i in range(n+1):
            x,y=i/n*2-1,j/n*2-1;wd=.72*(1-.10*max(0,-y));le=.86;rr=min(1,(abs(x)**3.2+abs(y)**3.2)**(1/3.2)/max(1e-6,max(abs(x),abs(y)))) if max(abs(x),abs(y))>0 else 1;k=max(abs(x),abs(y));L=((abs(x)**3.2+abs(y)**3.2)**(1/3.2)) or 1;xx,yy=x*k/L,y*k/L
            v.append(tuple(c+sd*xx*wd+d*yy*le+nn*(3.5-.5*xx*xx-.10*yy*yy-.14*max(0,yy))))
    m2=D.meshes.new('nail');m2.from_pydata(v,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]);m2.materials.append(MATS['nail'])
    for p in m2.polygons:p.use_smooth=True
    q=D.objects.new('nail',m2);bpy.context.scene.collection.objects.link(q);sw=q.modifiers.new('w','SHRINKWRAP');sw.target=o;sw.wrap_method='PROJECT';sw.use_project_z=True;sw.use_negative_direction=True;sw.use_positive_direction=False;sw.offset=.05;so=q.modifiers.new('s','SOLIDIFY');so.thickness=.1;so.offset=-1
    catcher(.45);tcam();render('/tmp/t/H.png',W,H,48,True)
