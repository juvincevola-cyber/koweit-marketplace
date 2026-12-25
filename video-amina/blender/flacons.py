# Acte 1 : macro du flacon -> travelling arriere sur 50 flacons. mode=vide : les 50 flacons partent un a un (Acte 4)
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
d=args(); W=int(d.get('w',720)); H=W*16//9
s=reset(W,H,int(d.get('spp',40)))
glass=mat('glass',(.97,.50,.10),.03,trans=1,ior=1.35)
oil=mat('oil',(1,.66,.20),.0,trans=1,ior=1.2)
gold=mat('gold',(.95,.62,.22),.2,1); black=mat('rubber',(.012,.012,.014),.38,coat=.2)
label=mat('label',(.02,.018,.018),.45); cream=mat('cream',(.80,.62,.33),.35,.7)
R=.5
body=[(0,.0),(.42,.0),(.48,.03),(R,.09),(R,1.20)]+[(.215+.285*math.cos(a*math.pi/28),1.20+.34*math.sin(a*math.pi/28)) for a in range(1,15)]+[(.215,1.58),(.215,1.68)]
def ring(r0,z0,z1,b=.015): return [(r0-.03,z0),(r0-b,z0),(r0,z0+b),(r0,z1-b),(r0-b,z1),(0,z1)]
C=bpy.data.collections.new('flacon')
obj('body',lathe('body',body,glass,72),coll=C)
obj('oil',lathe('oil',[(0,.06),(.40,.06),(.445,.11),(.445,1.08),(0,1.08)],oil,56),coll=C)
obj('lab',lathe('lab',[(R+.004,.30),(R+.004,.98)],label,72),coll=C)
for z in (.33,.95): obj('l',lathe('l',[(R+.007,z-.006),(R+.007,z+.006)],cream,72),coll=C)
# embleme : tresse stylisee en relief dore sur l'etiquette
cu=bpy.data.curves.new('emb','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0075; cu.materials.append(cream)
for ph in (0,2*math.pi/3,4*math.pi/3):
    sp=cu.splines.new('POLY'); N=60; sp.points.add(N-1)
    for i in range(N):
        t=i/(N-1); a=t*math.pi*4+ph; x=.085*math.sin(a)*(1-.35*t); z=.86-.44*t; th=-math.pi/2+x/R; r=R+.012+.006*math.cos(2*a)
        sp.points[i].co=(r*math.cos(th),r*math.sin(th),z,1)
obj('emb',cu,coll=C)
obj('col',lathe('col',ring(.262,1.54,1.80),gold,64),coll=C)
cap=[(.20,1.80),(.235,1.80),(.237,1.83),(.235,1.86)]+[(.155+.08*(1-smooth(i/10)),1.86+.13*i/10) for i in range(1,11)]+[(.155+.006*i/6,1.99+.24*i/6) for i in range(1,7)]+[(.161*math.cos(a*math.pi/28),2.23+.19*math.sin(a*math.pi/28)) for a in range(1,15)]
ribs=lathe('cap',cap,black,72); obj('cap',ribs,coll=C)
obj('pip',lathe('pip',[(0,.2),(.03,.22),(.045,.4),(.045,1.6)],mat('pip',(.9,.75,.5),.05,trans=1),24),coll=C)
random.seed(4); inst=[]
for r in range(10):
    for c in range(5):
        e=bpy.data.objects.new(f'b{r}{c}',None); e.instance_type='COLLECTION'; e.instance_collection=C
        e.location=((c-2)*1.42+random.uniform(-.03,.03), r*1.5+random.uniform(-.03,.03),0); e.rotation_euler[2]=random.uniform(-.07,.07)
        if (r,c)==(0,2): e.location=(0,0,0); e.rotation_euler[2]=-.16
        s.collection.objects.link(e); inst.append(e)
wet_ground()
area('rimL',(-7,7,5),(0,3,1),3,1500,(1,.62,.22),7)
area('rimR',(7,9,4),(0,4,1),2.5,1100,(1,.55,.16),6)
bk=area('back',(0,24,7),(0,6,0),12,1700,(1,.6,.22),2.5)
bk.visible_glossy=False
area('strip',(-3.2,-2.4,2.2),(0,0,1),.35,75,(1,.86,.66),3.4)
area('fill',(4,-5,3.5),(0,0,1),3,60,(.55,.68,1))
cam=camera(70,2.2)
if d.get('mode')=='vide':
    order=list(range(50)); random.shuffle(order); n=int(d.get('n',60))
    aim(cam,(0,-13.2,11.4),(0,5.2,.4)); cam.data.lens=50; cam.data.dof.aperture_fstop=8
    def setf(i):
        k=i/(n-1); gone=round(50*k)
        for j,o in enumerate(order): inst[o].hide_render = j<gone
else:
    n=int(d.get('n',126))
    def setf(i):
        t=i/(n-1); 
        a=smooth(min(1,t/.62)*.5)*2 if False else t
        k=smooth((t-.40)/.52)           # macro lente puis travelling arriere
        ang=math.radians(-24+30*t)
        m=(4.6*math.sin(ang),-4.6*math.cos(ang),1.5-.25*t); mt=(0,0,1.16+.1*t)
        w=(0,-13.2,11.4); wt=(0,5.2,.4)
        loc=lerp(m,w,k); tgt=lerp(mt,wt,k)
        aim(cam,loc,tgt,(Vector(loc)-Vector((0,-.4+3*k,1))).length); cam.data.lens=62-12*k; cam.data.dof.aperture_fstop=1.4*.35+(8)*k
render_range(s,setf,n,d['out'],d)
