# Bande-son synthetisee, calee sur comp/timeline.json. Voix facultative : audio/voix.wav
import json,os,sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
D=os.path.dirname(os.path.abspath(__file__)); TL=json.load(open(D+'/../comp/timeline.json')); SR=48000; N=int((TL['dur'])*SR); rng=np.random.default_rng(7)
w=lambda p,s: next(q[1] for q in TL['ph'][p-1]['w'] if s in q[0].lower()); ps=lambda p:TL['ph'][p-1]['s']; A=[0]+TL['actes']
mus=np.zeros((N,2)); fx=np.zeros((N,2)); tt=np.arange(N)/SR
def add(b,x,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: b[i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.41; b[i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.41
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x)
def ramp(pts): return np.interp(tt,*zip(*pts))
# --- nappe : re mineur, un accord par acte, resolution majeure a l'acte 5
CH=[[38,45,53,57],[34,41,50,53],[31,38,46,50,57],[41,48,53,57,60],[38,45,54,57,62]]; hz=lambda m:440*2**((m-69)/12)
for a,ch in enumerate(CH):
    s,e=A[a]-.5,A[a+1]+.9; t=T(e-s); en=np.clip(t/1.2,0,1)*np.clip((e-s-t)/1.2,0,1)
    for j,m in enumerate(ch):
        for det,pan in ((-.09,-.6),(.07,.6),(0,0)):
            f=hz(m+det); ph=rng.random()*6.28; x=sum(np.sin(2*np.pi*f*k*t+ph*k)/k**1.7 for k in range(1,9))
            add(mus,lp(x*en*(1+.18*np.sin(t*.9+j)),[700,520,900,1900,1500][a]),s,.035,pan)
# pouls : battement discret, disparait avant "zero vente", s'intensifie acte 4
def kick(f0=52,d=.32,c=1.6): t=T(d); return np.sin(2*np.pi*(f0*t+f0*c*.03*(1-np.exp(-t/.03))))*np.exp(-t/(d/4))
def hat(d=.05): t=T(d); return bp(rng.standard_normal(len(t)),6500,14000)*np.exp(-t/.013)
def pluck(m,d=.7): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t/.08)+.2*np.sin(6*np.pi*f*t)*np.exp(-t/.04))*np.exp(-t/.17)*np.clip(t/.003,0,1)
z0,rs,cent=w(3,'zéro'),w(12,'rupture'),w(13,'cent')
b=60/92
def beats(s,e,step): return np.arange(s,e-.02,step)
for x in beats(0,ps(2),b*2): add(mus,kick(),x,.30); add(mus,kick(46),x+.22,.18)
for x in beats(A[1]+.3,ps(6)-.3,b*2): add(mus,kick(),x,.24); add(mus,kick(46),x+.22,.14)
for i,x in enumerate(beats(A[2],A[3]-.4,b/2)):
    add(mus,pluck([62,57,65,62,69,65,57,62][i%8]),x,.05+.03*(x-A[2])/8,(-1)**i*.45)
    if i%4==0: add(mus,kick(),x,.34)
for i,x in enumerate(beats(A[3],rs-.45,b/2)):
    k=(x-A[3])/(rs-A[3]); add(mus,pluck([65,60,69,65,72,69,60,65][i%8]),x,.08+.07*k,(-1)**i*.5); add(mus,hat(),x,.05+.06*k,.3)
    if i%2==0: add(mus,kick(),x,.45+.15*k)
for i,x in enumerate(beats(ps(13),A[4]-.1,b/4)): add(mus,pluck([65,69,72,77][i%4]+12*(i//8%2),.4),x,.07+.03*i/14,(-1)**i*.6)
for i,x in enumerate(beats(ps(15),TL['dur']-1.0,b)): add(mus,pluck([62,66,69,74][i%4],1.4),x,.08,(-1)**i*.35)
# silences : respiration avant les deux chocs
duck=np.ones(N)
for t0,l in ((z0,.30),(rs,.34),(ps(14),.1)):
    duck*=1-np.interp(tt,[t0-l-.08,t0-l,t0-.02,t0+.25],[0,.93,.93,0],0,0)
mus*=(duck*ramp([(0,.85),(A[1],.7),(A[3],.95),(A[3]+3,1.25),(rs,1.45),(A[4],1.2),(A[4]+.6,.75),(TL['dur']-1.1,.9),(TL['dur'],0)]))[:,None]
# --- effets
def whoosh(d=.75,lo=300,hi=5200):
    t=T(d); n=rng.standard_normal(len(t)); pk=.42; e=np.where(t/d<pk,(t/d/pk)**2.6,((1-t/d)/(1-pk))**2.2); o=0
    for k,c in enumerate(np.geomspace(lo,hi,7)): o=o+bp(n,c*.75,c*1.3)*np.exp(-((e*6.5-k)/1.7)**2)
    return o*e
def sub(f=44,d=1.7): t=T(d); return np.tanh(1.7*np.sin(2*np.pi*(f*t+f*.09*(1-np.exp(-t/.05)))))*np.exp(-t/(d/4.2))*np.clip(t/.004,0,1)
def thud(): t=T(.4); return lp(rng.standard_normal(len(t)),900)*np.exp(-t/.05)+.5*bp(rng.standard_normal(len(t)),1500,5000)*np.exp(-t/.012)
def bell(m,d=1.1): t=T(d); f=hz(m); return sum(g*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,g,q in ((1,1,.26),(2.01,.4,.14),(3.9,.18,.06)))*np.clip(t/.002,0,1)
def tick(): t=T(.03); return bp(rng.standard_normal(len(t)),2200,6500)*np.exp(-t/.004)
def riser(d): t=T(d); return bp(rng.standard_normal(len(t)),900,7000)*(t/d)**3+.3*np.sin(2*np.pi*(160*t+260*t**3/d**2))*(t/d)**3
for i,x in enumerate(A[1:5]): add(fx,whoosh(),x-.33,1.25,(-.35,.35)[i%2]); add(fx,sub(50,.7),x,.30)
add(fx,whoosh(1.5,200,2600),w(1,'cinquante')-.3,.55)
m0=w(1,'150'); [add(fx,tick(),m0+.62*(1-(1-i/16)**.5),.35) for i in range(16)]
d0,d1=ps(2)+.05,TL['ph'][1]['e']; [add(fx,tick(),d0+(d1-d0)*(.2+.6*i/20),.28) for i in range(21)]
add(fx,sub(41,2.0),z0,.95); add(fx,thud(),z0,.6); add(fx,thud(),w(3,'vente'),.35)
for s in ('photos','belles','prix'): add(fx,whoosh(.4,600,5000),w(4,s)-.2,.35)
for i in range(3): add(fx,whoosh(.2,1800,8000),w(5,'personne')+i*.13-.03,.55); add(fx,tick(),w(5,'personne')+i*.13+.06,.4)
add(fx,sub(48,.9),w(6,'fin')-.12,.4); add(fx,sub(44,1.2),w(6,'douleur'),.55)
add(fx,whoosh(.45,500,4500),w(8,'raconté')-.25,.5)
for s in ('tempes','tresses'): add(fx,tick(),w(9,s)+.3,.45)
for i in range(14): add(fx,tick(),w(9,'quatorze')-.1+.75*(i+1)/15,.4)
add(fx,bell(81),w(9,'jours'),.10)
add(fx,tick(),w(11,'page')-.49,.7); add(fx,bell(77,.6),w(11,'wave'),.13,-.3); add(fx,bell(81,.6),w(11,'orange'),.13,.3)
add(fx,tick(),w(11,'deux')-.05,.8); add(fx,tick(),w(11,'clics')-.06,.8); add(fx,bell(81),w(11,'clics')+.12,.17); add(fx,bell(86),w(11,'clics')+.22,.17)
t4=ps(12)-.14
for i in range(6): add(fx,bell([77,81,84,86,89,93][i],.9),t4+.12+i*.17,.15,(-1)**i*.5); add(fx,bell([77,81,84,86,89,93][i]+7,.6),t4+.19+i*.17,.07,(-1)**i*.5)
add(fx,riser(1.1),rs-1.38,.30)
add(fx,sub(41,2.1),rs+.12,1.0); add(fx,thud(),rs+.12,1.0)
r=cent+.3-ps(13); add(fx,riser(r),ps(13),.30); add(fx,sub(52,1.4),cent+.33,.6); [add(fx,bell(m,1.6),cent+.33+j*.05,.10,p) for j,(m,p) in enumerate(((77,-.5),(81,.5),(84,0),(89,-.3)))]
add(fx,whoosh(.25,1200,6000),w(14,'produit')+.12,.4); add(fx,thud(),w(14,'produit')+.36,.25)
add(fx,sub(46,1.4),w(15,'histoire'),.35); add(fx,bell(74,2),w(15,'histoire'),.09); add(fx,tick(),w(16,'méthode')-.08,.5); add(fx,bell(86),w(16,'méthode')-.05,.08)
ir=rng.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR/.42)[:,None]; ir=np.stack([lp(ir[:,c],4200) for c in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
rv=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=rv(mus,.35); fx=rv(fx,.22)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
vp=D+'/voix.wav'; hasv=os.path.exists(vp)
if hasv:
    v,sr=sf.read(vp); v=v.mean(1) if v.ndim>1 else v
    if sr!=SR: v=resample_poly(v,SR,sr)
    v=np.pad(v,(0,max(0,N-len(v))))[:N]; v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v); act=np.abs(v)>.02; v*=10**(-17/20)/np.sqrt((v[act]**2).mean())
    e=np.sqrt(np.maximum(lp(v**2,5),0)); g=1/(1+np.clip(e/.05,0,1)*.7); mus*=10**((-29-rms(mus))/20); mus*=(.75+.6*g)[:,None]; fx*=10**((-29-rms(fx))/20)*g[:,None]**.35
    mix=mus+fx+v[:,None]
else: mus*=10**((-24-rms(mus))/20); fx*=10**((-25-rms(fx))/20); mix=mus+fx
o=sys.argv[1]; pk=np.abs(mix).max(); mix/=max(1,pk/.98); sf.write(o+'.brut.wav',mix,SR,subtype='FLOAT')
L=(-14,-15)[not hasv]
j=subprocess.run(['ffmpeg','-hide_banner','-i',o+'.brut.wav','-af',f'loudnorm=I={L}:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; m=json.loads(j[j.rindex('{'):])
g=L-float(m['input_i']); subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.brut.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=0,aresample=48000','-c:a','pcm_s24le',o],check=True); os.remove(o+'.brut.wav')
print('voix' if hasv else 'sans voix','gain',round(g,1))
