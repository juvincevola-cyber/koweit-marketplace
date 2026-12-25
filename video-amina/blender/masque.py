# masque du flacon de tete (texte passe derriere) pour les images 0..49 paires
import sys,re; P=__file__.rsplit('/',1)[0]; sys.path.insert(0,P)
src=open(P+'/flacons.py').read().replace("render_range(s,setf,n,d['out'],d)","")
exec(compile(src,'f','exec'))
wm=bpy.data.materials.new('w'); wm.use_nodes=True; nt=wm.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0])
for x in list(s.collection.objects):
    if x.name!='b02' and x.type!='CAMERA': x.hide_render=True
for x in C.objects:
    x.hide_render=False
    for i in range(len(x.data.materials)): x.data.materials[i]=wm
s.render.film_transparent=True; s.cycles.samples=16; s.cycles.use_denoising=False; s.cycles.max_bounces=0; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.cycles.use_adaptive_sampling=False
os.makedirs(d['out'],exist_ok=True)
for i in range(0,57):
    setf(i); s.render.filepath=f"{d['out']}/{i:04d}.png"; bpy.ops.render.render(write_still=True)
