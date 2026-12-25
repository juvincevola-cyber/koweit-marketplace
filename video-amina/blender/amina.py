# Acte 2 : Amina de dos, la nuit, eclairee par son telephone (visage volontairement hors champ)
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
d=args(); W=int(d.get('w',640)); s=reset(W,W*16//9,int(d.get('spp',40)))
random.seed(5); hm=hairmat('hair',.94,.3); gold=mat('gold',(1,.66,.24),.16,1)
skin=mat('skin',(.19,.085,.045),.42,coat=.12); sb=skin.node_tree.nodes['Principled BSDF']; sb.inputs['Subsurface Weight'].default_value=.12; sb.inputs['Subsurface Scale'].default_value=.05
scalp=mat('scalp',(.02,.011,.008),.6); cloth=mat('cloth',(.10,.028,.012),.8,sheen=.25)
nt=cloth.node_tree; wv=nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=16; wv.bands_direction='Z'; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.02
tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],wv.inputs[0]); nt.links.new(wv.outputs[1],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
def meta(name,els,m,res=.06):
    mb=bpy.data.metaballs.new(name); mb.resolution=res; mb.render_resolution=res; mb.threshold=.1
    for co,r,sc in els:
        e=mb.elements.new(type='ELLIPSOID'); e.co=co; e.radius=1.0; e.size_x,e.size_y,e.size_z=[r*q for q in sc]
    mb.materials.append(m); return obj(name,mb)
E3=(.80,.98,1.08); BUN=Vector((0,-.62,.80)).normalized()
def surf(v,k=1): v=Vector(v).normalized(); return Vector((v.x*E3[0]*k,v.y*E3[1]*k,v.z*E3[2]*k))
def sph(name,c,r,m,rot=(0,0,0)):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=40,radius=1); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=True
    me.materials.append(m); o=obj(name,me,c); o.scale=r; o.rotation_euler=rot; return o
sph('scalp',(0,0,0),E3,scalp)
sph('face',(0,.16,-.28),(.735,.86,.98),skin)
# nattes plaquees convergeant vers le chignon
paths=[]; M=34
up=Vector((0,.8,.62)).normalized(); side=Vector((1,0,0)); 
for i in range(M):
    a=2*math.pi*i/M; dirp=(side*math.cos(a)+up*math.sin(a))
    ang=(1.36+.12*abs(math.cos(a)) if math.sin(a)>=0 else 1.40+.62*(-math.sin(a))**1.2)
    def f(t,dirp=dirp,ang=ang):
        th=ang*(1-t)+.16*t; v=BUN*math.cos(th)+dirp*math.sin(th); p=surf(v,1.035); n=Vector((v.x/E3[0],v.y/E3[1],v.z/E3[2])).normalized()
        v2=BUN*math.cos(th-.01)+dirp*math.sin(th-.01); tan=(surf(v2,1.035)-p).normalized(); x=tan.cross(n).normalized(); return tuple(p),tuple(x),tuple(n)
    paths.append((f,lambda t:.088*(1-t)+.052*t,24))
braid_hair('nattes',paths,hm,seed=2,hairs=46,rad=.0032)
# chignon : tresse epaisse enroulee
c0=surf(BUN,1.0); ax=BUN; ux=ax.cross(Vector((1,0,0))).normalized(); uy=ax.cross(ux).normalized()
def coil(t):
    a=t*2*math.pi*3.6; r=.44*(1-t)**.8+.05; h=.10+.42*t**.9
    o=lambda a,r,h: c0+ux*math.cos(a)*r+uy*math.sin(a)*r+ax*h
    p=o(a,r,h); tan=(o(a+.02,r,h)-p).normalized(); out=(ux*math.cos(a)+uy*math.sin(a))*.75+ax*.65; out=(out-tan*out.dot(tan)).normalized(); return tuple(p),tuple(tan.cross(out)),tuple(out)
braid_hair('chignon',[(coil,lambda t:.25*(1-.25*t),46)],hm,seed=8,hairs=170,rad=.0038,pts=520)
sph('noyau',tuple(c0+ax*.16),(.40,.40,.34),scalp)
# cou, oreilles, buste
meta('cou',[((0,.02,-.95),1,(.47,.52,.9)),((0,-.02,-1.5),1,(.50,.52,.8)),((0,-.02,-2.0),1,(.60,.54,.55)),((0,.0,-2.45),1,(.95,.55,.45))],skin)
for sx in (-1,1):
    e=sph('oreille',(sx*.80,.05,-.26),(.055,.17,.27),skin,(.15,0,sx*-.45)); 
    tor=bpy.data.curves.new('h','CURVE'); tor.dimensions='3D'; tor.bevel_depth=.017; tor.bevel_resolution=6; tor.materials.append(gold); sp=tor.splines.new('POLY'); sp.points.add(47); sp.use_cyclic_u=True
    for k in range(48): a=2*math.pi*k/48; sp.points[k].co=(0,.21*math.cos(a),.21*math.sin(a),1)
    h=obj('creole',tor,(sx*.85,.05,-.74)); h.rotation_euler[2]=sx*.5
meta('buste',[((0,-.05,-2.85),1,(1.6,.85,.95)),((-1.05,.0,-2.78),1,(.85,.72,.72)),((1.05,.0,-2.78),1,(.85,.72,.72)),((0,-.02,-1.78),1,(.60,.62,.62)),((0,-.04,-2.25),1,(.80,.66,.42)),((0,-.05,-3.7),1,(1.8,1.0,1.5)),((-1.62,.25,-3.5),1,(.66,.7,1.3)),((1.62,.35,-3.4),1,(.66,.75,1.2))],cloth)
# telephone
scr=bpy.data.materials.new('screen'); scr.use_nodes=True; nt=scr.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1)
im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(d['screen']); nt.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.3
ph=bpy.data.objects.new('tel',None); s.collection.objects.link(ph); ph.location=(1.90,1.70,-.62); ph.rotation_euler=(math.radians(-14),0,math.radians(-20))
import bmesh
bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(.98,.09,2.02),verts=bm.verts); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.04,segments=4,affect='EDGES'); me=bpy.data.meshes.new('tel'); bm.to_mesh(me); bm.free(); me.materials.append(mat('body',(.03,.03,.035),.25,.8)); o=obj('telb',me); o.parent=ph
me=bpy.data.meshes.new('scr'); w,h=.455,.965; me.from_pydata([(-w,-.047,-h),(w,-.047,-h),(w,-.047,h),(-w,-.047,h)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
for k,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[k].uv=c
me.materials.append(scr); o=obj('scr',me); o.parent=ph
# main : doigts passant sur la tranche
def cap(pts,r):
    c=bpy.data.curves.new('d','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.use_fill_caps=True; c.materials.append(skin); sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1)
    for q,pp in zip(sp.points,pts): q.co=(*pp,1)
    sp.use_endpoint_u=True; sp.order_u=3; o=obj('d',c); o.parent=ph
    e=sph('bout',pts[-1],(r,r,r),skin); e.parent=ph
for k in range(4): z=-.12-.2*k; cap([(.30,.22,z-.12),(-.35,.20,z-.03),(-.60,.10,z),(-.60,-.05,z+.01),(-.47,-.10,z+.01)],.082)
cap([(.42,.18,-.95),(.66,.12,-.6),(.62,-.06,-.32),(.40,-.12,-.14)],.10)
cap([(.35,.2,-.6),(.42,.12,-1.1),(.55,-.05,-1.7),(.60,-.12,-1.9),(.62,-.3,-3.6)],.2)
# lumieres
area('tel',(1.25,1.55,-.5),(0,.2,-.3),1.0,34,(1,.72,.40),1.8)
area('rimR',(4.6,2.6,2.8),(0,0,-.4),1.6,420,(1,.58,.20),4)
area('rimL',(-4.6,1.9,1.4),(0,0,-.6),1.2,330,(1,.56,.18),5)
area('haut',(-1.2,-3.2,5.0),(0,0,0),1.6,95,(1,.78,.52)); area('froid',(-3,-6,0),(0,0,-1),4,60,(.42,.58,1))
for i in range(95):
    x=random.uniform(-15,15); z=random.uniform(-7,11); y=random.uniform(17,30)
    col=random.choice([(1,.55,.15)]*5+[(1,.74,.40)]*3+[(.35,.55,1)]); r=random.uniform(.05,.13)
    o=sph('b',(x,y,z),(r,r,r),mat('bk',(0,0,0),1,emit=col,es=random.uniform(6,42)))
cam=camera(58,.32); n=int(d.get('n',150))
def setf(i):
    t=i/(n-1); aim(cam,(-2.95+.6*t,-7.9+1.2*t,.75-.1*t),(.42+.1*t,0,-.50),7.75-1.2*t+1.25*smooth((t-.3)/.4))
render_range(s,setf,n,d['out'],d)
