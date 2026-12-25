# Acte 3 : macro editoriale de tresses, meche par meche
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
d=args(); W=int(d.get('w',640)); s=reset(W,W*16//9,int(d.get('spp',40)))
s.cycles.max_bounces=12; s.cycles.transmission_bounces=12
random.seed(11); hm=hairmat('hair',.80,.24,.4); gold=mat('gold',(1,.66,.24),.16,1)
paths=[]; rings=[]
def mk(x0,y0,ph,amp,wid):
    def f(t):
        z=4.6-9.2*t; x=x0+amp*math.sin(z*.42+ph)+.04*z*x0; y=y0+.18*math.sin(z*.5+ph*2)
        a=.35*math.sin(z*.3+ph)+x0*.12
        return (x,y,z),(math.cos(a),math.sin(a),0),(math.sin(a),-math.cos(a),0)
    return f
L=[(-1.75,.35),(-1.02,-.05),(-.30,.12),(.42,-.12),(1.12,.10),(1.85,.38),(-1.4,.95),(-.65,.9),(.1,.95),(.8,.9),(1.5,1.0)]
for i,(x,y) in enumerate(L):
    f=mk(x,y,.5+i*.07,.16,.4); paths.append((f,.42,15.5))
    if i in (1,3,5): rings.append((f,(.38,.585,.47)[(i-1)//2]))
braid_hair('tresses',paths,hm,seed=3,hairs=170 if 'fast' not in d else 60,rad=.0052)
for f,t in rings:
    for dt in (0,.013,.026) if t==.585 else (0,):
        p,x,n=f(t+dt); me=lathe('r',[(1.0,-.045),(1.05,-.05),(1.09,-.03),(1.09,.03),(1.05,.05),(1.0,.045),(1.0,-.045)],gold,72)
        o=obj('ring',me,p); o.scale=(.345,.225,1); o.rotation_euler[2]=math.atan2(x[1],x[0])
area('rimR',(4.2,2.6,2.2),(0,0,0),1.2,520,(1,.60,.20),6)
area('rimL',(-4.4,1.4,-1.0),(0,0,0),1.0,260,(1,.55,.18),5)
area('top',(-2.2,-3.6,5.2),(0,0,.4),1.4,900,(1,.80,.55),4)
area('key',(5.0,-3.6,1.0),(0,0,-.3),1.6,520,(1,.70,.36),5)
area('low',(-4.4,-3.0,-3.8),(0,0,-.6),1.4,300,(1,.62,.28),4)
area('cool',(3,-5,-3),(0,0,-.5),3,40,(.5,.65,1))
cam=camera(85,1.1); n=int(d.get('n',120))
def setf(i):
    t=i/(n-1); aim(cam,(-1.5+1.9*t,-7.4+.9*t,1.35-1.9*t),(-.10+.15*t,0,.75-1.15*t),7.35-.9*t); cam.rotation_euler.rotate_axis('Z',math.radians(24-5*t))
render_range(s,setf,n,d['out'],d)
