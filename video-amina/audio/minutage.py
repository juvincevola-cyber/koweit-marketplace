# Sans voix : repartit les mots selon les durees d'actes du script -> comp/timeline.js
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'; S=json.load(open(D+'/script.json'))
W=lambda w: 12 if w.startswith('150') else len(re.sub(r'[^\w]','',w))+1.6
out=[];t0=0
for a,end in enumerate(S['actes'],1):
    ph=[p for p in S['phrases'] if p['a']==a]; sp=end-t0-sum(p['p'] for p in ph)
    tot=sum(sum(map(W,p['t'].replace(' :','\u00a0:').split(' ')))+3 for p in ph); t=t0
    for p in ph:
        ws=p['t'].replace(' :','\u00a0:').split(' '); d=sp*(sum(map(W,ws))+3)/tot; k=d/(sum(map(W,ws))); s=t; words=[]
        for w in ws: words.append([w,round(t,3),round(t+W(w)*k,3)]); t+=W(w)*k
        out.append(dict(a=a,s=round(s,3),e=round(t,3),w=words)); t+=p['p']
    t0=end
json.dump(dict(dur=S['actes'][-1],actes=S['actes'],ph=out),open(D+'/comp/timeline.json','w'),ensure_ascii=False)
open(D+'/comp/timeline.js','w').write('window.TL='+open(D+'/comp/timeline.json').read())
