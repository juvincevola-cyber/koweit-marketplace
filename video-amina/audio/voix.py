# Voix Remy (edge-tts) phrase par phrase, pauses exactes, horodatage WordBoundary -> voix.wav + timeline
import asyncio,json,os,re,subprocess,numpy as np,soundfile as sf,edge_tts
D=os.path.dirname(os.path.abspath(__file__)); S=json.load(open(D+'/../script.json')); SR=48000; PX=os.environ.get('HTTPS_PROXY')
async def one(txt,i):
    mp=f'{D}/tmp_{i}.mp3'
    for k in range(4):
        try:
            wb=[]; f=open(mp,'wb')
            async for c in edge_tts.Communicate(txt,'fr-FR-RemyMultilingualNeural',rate='+5%',boundary='WordBoundary',proxy=PX).stream():
                if c['type']=='audio': f.write(c['data'])
                elif c['type']=='WordBoundary': wb.append([c['text'],c['offset']/1e7,(c['offset']+c['duration'])/1e7])
            f.close(); break
        except Exception as e:
            if k==3: raise
            await asyncio.sleep(3)
    raw=subprocess.run(['ffmpeg','-v','error','-i',mp,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; os.remove(mp)
    return np.frombuffer(raw,'f4').copy(),wb
norm=lambda s:re.sub(r'[^\w]','',s.lower())
async def main():
    # 1) prises rognees  2) reste de chaque acte reparti en respirations pour tomber sur les temps d'actes du script
    takes=[]
    for i,p in enumerate(S['phrases']):
        x,wb=await one(p.get('dit',p['t']),i)
        on=np.where(np.abs(x)>.012)[0]; a=max(0,on[0]-int(.03*SR)); b=min(len(x),on[-1]+int(.07*SR)); x=x[a:b]; n=int(.008*SR); x[:n]*=np.linspace(0,1,n); x[-n*3:]*=np.linspace(1,0,n*3); takes.append((x,wb,a))
    ex={}; pv=0
    for k,end in enumerate(S['actes'],1):
        I=[i for i,p in enumerate(S['phrases']) if p['a']==k]; ex[k]=max(0,(end-pv-sum(len(takes[i][0])/SR+S['phrases'][i]['p'] for i in I))/len(I)); pv=end
    t=0;audio=[];out=[];acts=[]
    for i,p in enumerate(S['phrases']):
        x,wb,a=takes[i]; gap=p['p']+ex[p['a']]
        # aligner les mots affiches sur les mots prononces, par nombre de caracteres cumules
        disp=p['t'].replace(' :','\u00a0:').split(' '); say=p.get('dit',p['t']).replace(' :','').split(' ')
        if 'dit' in p: k=next(j for j,w in enumerate(disp) if w.startswith('150')); say=say[:k]+[''.join(say[k:k+3])]+say[k+3:]
        assert len(say)==len(disp)
        chars=''.join(norm(q[0]) for q in wb); 
        assert chars==''.join(map(norm,say)),(chars,say)
        ct=[];
        for q in wb:
            m=len(norm(q[0])); ct+=[(q[1]+(q[2]-q[1])*j/m,q[1]+(q[2]-q[1])*(j+1)/m) for j in range(m)]
        c=0;words=[]
        for d,s in zip(disp,say):
            m=len(norm(s)); words.append([d,round(t+max(0,ct[c][0]-a/SR),3),round(t+min(len(x)/SR,ct[c+m-1][1]-a/SR),3)]); c+=m
        d=len(x)/SR; out.append(dict(a=p['a'],s=round(t,3),e=round(t+d,3),w=words)); audio+=[x,np.zeros(int(gap*SR),'f4')]; t+=d+int(gap*SR)/SR
        if i==len(S['phrases'])-1 or S['phrases'][i+1]['a']!=p['a']: acts.append(round(t,3))
    v=np.concatenate(audio); sf.write(D+'/voix.wav',v,SR); h=SR//60; e=np.sqrt(np.array([(v[k*h:(k+1)*h]**2).mean() for k in range(len(v)//h)])); e=np.clip(e/np.percentile(e,97),0,1)
    json.dump(dict(dur=round(t,3),actes=acts,ph=out,env=[round(float(q),2) for q in e]),open(D+'/../comp/timeline.json','w'),ensure_ascii=False); open(D+'/../comp/timeline.js','w').write('window.TL='+open(D+'/../comp/timeline.json').read()); print('duree',t,'actes',acts)
asyncio.run(main())
