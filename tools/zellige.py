"""Zellige étoile et croix aux couleurs du site, rendu dans Blender (Cycles).
Usage : python3 zellige.py sortie.png largeur hauteur echantillons vue"""
import bpy,sys,math,random
out,W,H,S,V=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
random.seed(7);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
lin=lambda h:[((c/255)/12.92 if c/255<.04045 else ((c/255+.055)/1.055)**2.4) for c in (int(h[i:i+2],16) for i in(1,3,5))]
def mat(name,col,rough=.12):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.06
    t=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.7;z.inputs['Detail'].default_value=5
    r=n.new('ShaderNodeObjectInfo');hs=n.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(*lin(col),1)
    mr=n.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.45;mr.inputs['To Max'].default_value=1.5
    ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.55;L.new(r.outputs['Random'],ad.inputs[0]);ml=n.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.45
    L.new(t.outputs['Object'],z.inputs['Vector']);L.new(z.outputs['Fac'],ml.inputs[0]);L.new(ml.outputs[0],ad.inputs[2]);L.new(ad.outputs[0],mr.inputs['Value']);L.new(mr.outputs[0],hs.inputs['Value']);L.new(hs.outputs[0],b.inputs['Base Color'])
    z2=n.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=2.6;z2.inputs['Detail'].default_value=3;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.17;bp.inputs['Distance'].default_value=.12
    L.new(t.outputs['Object'],z2.inputs['Vector']);L.new(z2.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);L.new(bp.outputs[0],b.inputs['Coat Normal'])
    v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=5;L.new(t.outputs['Object'],v.inputs['Vector'])
    z3=n.new('ShaderNodeTexNoise');z3.inputs['Scale'].default_value=9;z3.inputs['Detail'].default_value=8;L.new(t.outputs['Object'],z3.inputs['Vector'])
    pr=n.new('ShaderNodeValToRGB');pr.color_ramp.elements[0].position=.66;pr.color_ramp.elements[1].position=.72;L.new(z3.outputs['Fac'],pr.inputs[0])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(*lin('#CDB9A0'),1);mf=n.new('ShaderNodeMath');mf.operation='MULTIPLY';mf.inputs[1].default_value=.3;L.new(pr.outputs[0],mf.inputs[0]);L.new(mf.outputs[0],mx.inputs[0]);L.new(hs.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],b.inputs['Base Color'])
    rr=n.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=rough*.6;rr.inputs['To Max'].default_value=rough*3.2;L.new(z3.outputs['Fac'],rr.inputs['Value']);L.new(rr.outputs[0],b.inputs['Roughness'])
    return m
M=dict(nu=mat('nuit','#1F2E4A'),ac=mat('acier','#4D6A93'),cu=mat('cuivre','#94603F'),cr=mat('creme','#EDE6DA',.18),ci=mat('ciel','#C3D0E2',.16))
q=math.cos(math.pi/4)/math.cos(math.pi/8)
pt=lambda k:((1 if k%2==0 else q)*math.cos(k*math.pi/8),(1 if k%2==0 else q)*math.sin(k*math.pi/8))
star=[pt(k) for k in range(16)]
cross=[]
for a,(cx,cy) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)]):      # contour de la croix, coins des 4 étoiles voisines
    s=a*4+4;cross+=[(cx+pt((s-k)%16)[0],cy+pt((s-k)%16)[1]) for k in range(4)]
def mesh(n,P,sc_,m):
    me=bpy.data.meshes.new(n);N=len(P);v=[(x*sc_,y*sc_,z) for z in(-.22,0) for x,y in P]
    f=[tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)];me.from_pydata(v,[],f);me.validate();me.update();me.materials.append(m);return me
ME={(k,t):mesh(k+t,star if t=='s' else cross,.975,M[k]) for k in M for t in 'sx'}
def put(k,t,x,y):
    o=bpy.data.objects.new('t',ME[k,t]);sc.collection.objects.link(o);o.location=(x+random.gauss(0,.006),y+random.gauss(0,.006),random.gauss(0,.02))
    o.rotation_euler=(random.gauss(0,.024),random.gauss(0,.024),random.gauss(0,.01))
    b=o.modifiers.new('b','BEVEL');b.width=.016;b.segments=2;b.limit_method='ANGLE';b.angle_limit=.6
for i in range(-15,16):
    for j in range(-8,24):
        e=(i+j)%2;k=('cr' if i%2==0 else 'nu') if e==0 else ('cu' if (i-j)%4==1 else 'ac')
        put(k,'s',2*i,2*j);put('nu','x',2*i+1,2*j+1)
bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,-.1));g=bpy.context.object;m=bpy.data.materials.new('j');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*lin('#b9ae9c'),1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95;g.data.materials.append(m)
# rameau d'olivier hors champ : seule son ombre se voit
lm=bpy.data.materials.new('f');lm.use_nodes=True
def leaf(p,ang,L,tilt):
    w=L*.13;pr=[(-L*.5,0),(-L*.25,w*.8),(0,w),(L*.25,w*.75),(L*.5,0),(L*.25,-w*.75),(0,-w),(-L*.25,-w*.8)]
    me=bpy.data.meshes.new('l');me.from_pydata([(x,y,0) for x,y in pr],[],[tuple(range(8))]);o=bpy.data.objects.new('l',me);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(tilt,random.uniform(-.4,.4),ang);o.visible_camera=False;o.visible_glossy=False
sun=(math.radians(56),0,math.radians(116))
from mathutils import Vector,Euler
d=Euler(sun).to_matrix()@Vector((0,0,1))
for b in range(17):
    bx,by=random.uniform(-14,15),random.uniform(-1,19);a=random.uniform(.2,1.1);px,py=bx,by
    for s in range(26):
        a+=random.gauss(0,.05);px+=.3*math.cos(a);py+=.3*math.sin(a);h=3.2+random.uniform(-.5,.5)
        base=Vector((px,py,0))+d*(h/d.z)
        for sg in(-1,1):leaf(base+Vector((random.gauss(0,.1),random.gauss(0,.1),0)),a+sg*random.uniform(.5,1),random.uniform(1.0,1.5),random.uniform(-.7,.7))
L=bpy.data.lights.new('s','SUN');L.energy=5.6;L.angle=math.radians(.9);L.color=(1,.86,.68);o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);o.rotation_euler=sun
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*lin('#9fb6da'),1);w.node_tree.nodes['Background'].inputs[1].default_value=.3
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
loc,tgt,c.lens={'large':((-3.5,-6.5,6.2),(0,3.2,0),42),'haut':((-1.5,-5,7.5),(0,2.4,0),40)}[V]
co.location=loc;co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
c.dof.use_dof=True;c.dof.focus_distance=(Vector(tgt)-Vector(loc)).length*.92;c.dof.aperture_fstop=.55 if 0 else .9
r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5
r.resolution_x=W;r.resolution_y=H;r.filepath=out;r.image_settings.file_format='PNG';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
bpy.ops.render.render(write_still=True)
