import bpy, math, random, sys, os
from mathutils import Vector
def reset(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.08
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=9; c.transmission_bounces=9; c.glossy_bounces=4; c.diffuse_bounces=2
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w_=bpy.data.worlds.new('w'); s.world=w_; w_.use_nodes=True
    bg=w_.node_tree.nodes.get('Background') or w_.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.012,.016,.03,1); bg.inputs[1].default_value=.35
    out=w_.node_tree.nodes.get('World Output') or w_.node_tree.nodes.new('ShaderNodeOutputWorld')
    w_.node_tree.links.new(bg.outputs[0],out.inputs[0])
    return s
def mat(name,color=(1,1,1),rough=.5,metal=0,trans=0,ior=1.45,emit=None,es=0,coat=0,sheen=0,aniso=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal; b.inputs['Transmission Weight'].default_value=trans
    b.inputs['IOR'].default_value=ior; b.inputs['Coat Weight'].default_value=coat
    b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Anisotropic'].default_value=aniso
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m
def lathe(name,prof,material,seg=64):
    v=[];f=[]
    for r,z in prof:
        for i in range(seg):
            a=2*math.pi*i/seg; v.append((r*math.cos(a),r*math.sin(a),z))
    n=len(prof)
    for j in range(n-1):
        for i in range(seg):
            k=(i+1)%seg; f.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(material)
    for p in me.polygons: p.use_smooth=True
    return me
def obj(name,data,loc=(0,0,0),coll=None):
    o=bpy.data.objects.new(name,data); o.location=loc; (coll or bpy.context.scene.collection).objects.link(o); return o
def area(name,loc,target,size,power,color,sy=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=color; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=obj(name,l,loc); o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(lens=70,f=2.8):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_fstop=f
    c.clip_start=.01
    o=obj('cam',c); bpy.context.scene.camera=o; return o
def aim(cam,loc,tgt,focus=None):
    cam.location=loc; d=Vector(tgt)-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=focus or d.length
def smooth(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
def lerp(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
def wet_ground(size=60):
    m=mat('ground',(.012,.013,.017),.35,coat=.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord')
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=8
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=10; n2.inputs['Roughness'].default_value=.7
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[0].color=(.05,)*3+(1,); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=(.5,)*3+(1,)
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.05
    L=nt.links.new
    L(tc.outputs['Object'],n.inputs['Vector']); L(tc.outputs['Object'],n2.inputs['Vector'])
    L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness']); L(n2.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    me=bpy.data.meshes.new('g'); s=size; me.from_pydata([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[],[(0,1,2,3)]); me.materials.append(m)
    return obj('ground',me)
def hairmat(name,melanin=.93,rough=.28,coat=.25):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); h.parametrization='MELANIN'
    for k,v in (('Melanin',melanin),('Melanin Redness',.75),('Roughness',rough),('Radial Roughness',.35),('Coat',coat),('Random Roughness',.3),('Random Color',.3)):
        if k in h.inputs: h.inputs[k].default_value=v
    nt.links.new(h.outputs[0],o.inputs[0]); return m
def braid_hair(name,paths,material,seed=1,hairs=140,rad=.0035,pts=None):
    """paths: liste de (fonction t->(pos,right,normal), longueur, largeur, croisements). Tresse a 3 brins, meche par meche."""
    import numpy as np
    rng=np.random.default_rng(seed); P=[];sizes=[]
    for f,wid,cross in paths:
        N=pts or int(cross*9)+8; T=np.linspace(0,1,N)
        fr=[f(t) for t in T]; O=np.array([a[0] for a in fr]);X=np.array([a[1] for a in fr]);Y=np.array([a[2] for a in fr])
        w=np.array([wid(t) if callable(wid) else wid for t in T])[:,None]
        for k in range(3):
            ph=T*cross*math.pi+2*math.pi*k/3
            cx=np.sin(ph)*.52; cy=np.sin(2*ph)*.24
            dx=np.cos(ph)
            for h in range(hairs):
                r=math.sqrt(rng.random())*(1.0 if rng.random()>.05 else 1.18); a=rng.random()*2*math.pi
                a2=a+T*cross*.35; ex=r*np.cos(a2)*.40; ey=r*np.sin(a2)*.33
                j=rng.normal(0,.012,(N,1)); j=np.cumsum(j,0)*.25
                q=O+w*((cx+ex)[:,None]*X+(cy+ey)[:,None]*Y+j*X)
                P.append(q); sizes.append(N)
    c=bpy.data.hair_curves.new(name); c.add_curves(sizes)
    A=np.concatenate(P).astype('f4'); c.attributes['position'].data.foreach_set('vector',A.ravel())
    ra=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.full(len(A),rad,'f4'))
    c.materials.append(material); return obj(name,c)
def args():
    a=sys.argv[1:]; d=dict(x.split('=') for x in a); return d
def render_range(s,setf,n,out,d):
    os.makedirs(out,exist_ok=True)
    fr=[int(x) for x in d['frames'].split(',')] if 'frames' in d else range(n)
    for i in fr:
        fn=f"{out}/{i:04d}.jpg"
        if os.path.exists(fn) and 'frames' not in d: continue
        if 'even_until' in d and i<int(d['even_until']) and i%2: continue
        setf(i); s.render.filepath=fn; bpy.ops.render.render(write_still=True)
