// Composition deterministe : tout l'etat est calcule depuis t (secondes). render(t) -> Promise
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),P=(t,a,d)=>cl((t-a)/d),L=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,4),ex=x=>x>=1?1:1-Math.pow(2,-10*x),ei=x=>x*x*x,io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
const spr=(x,f=2.1,d=6)=>x<=0?0:1-Math.exp(-d*x)*Math.cos(f*Math.PI*x); // ressort amorti, x en s
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const fr=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,' ');
const T=TL.ph,w=(p,s)=>{const x=T[p-1].w.find(q=>q[0].toLowerCase().includes(s));if(!x)throw Error(p+s);return x[1]},ps=p=>T[p-1].s,pe=p=>T[p-1].e;
const A=[0,...TL.actes];
function st(e,o){if(typeof e=='string')e=$(e);const op=o.o??1;e.style.opacity=op;e.style.visibility=op<=.001?'hidden':'visible';
 e.style.transform=`translate3d(${o.x||0}px,${o.y||0}px,${o.z||0}px) rotateX(${o.rx||0}deg) rotateY(${o.ry||0}deg) rotate(${o.r||0}deg) scale(${o.s??1},${o.sy??o.s??1})`;e.style.filter=o.f||(o.bl>.2?`blur(${o.bl}px)`:'none')}
const show=(e,b)=>{$(e).style.display=b?'block':'none'};
function split(e,txt){$(e).innerHTML=[...txt].map(c=>c==' '?'&nbsp;':`<span class=ch><i>${c}</i></span>`).join('')}
function letters(e,t,t0,{d=.5,g=.028,out=1e9}={}){[...$(e).querySelectorAll('i')].forEach((c,i)=>{const k=ex(P(t,t0+i*g,d)),q=ei(P(t,out+i*g*.5,.22));c.style.transform=`translateY(${(1-k)*112-q*112}%)`})}
// ---- sequences 3D
const SEQ=window.SEQ||{},cache={};
function img(s,i){const n=SEQ[s];i=cl(Math.round(i),0,n-1);const k=s+i;if(!cache[k]){const m=new Image();m.src=`frames/${s}/${String(i).padStart(4,'0')}.${s=='masque'?'png':'jpg'}`;cache[k]={m,p:m.decode()};const ks=Object.keys(cache);if(ks.length>70)delete cache[ks[0]]}return cache[k]}
async function draw(cv,s,u,{z=1,x=0,y=0,a=1,clear=true,f='none'}={}){const g=cv.getContext('2d'),W=cv.width,H=cv.height;const q=img(s,u*(SEQ[s]-1));await q.p;if(clear)g.clearRect(0,0,W,H);const k=Math.max(W/q.m.width,H/q.m.height)*z,iw=q.m.width*k,ih=q.m.height*k;g.imageSmoothingQuality='high';g.globalAlpha=a;g.filter=f;g.drawImage(q.m,(W-iw)/2+x,(H-ih)/2+y,iw,ih);g.filter='none';g.globalAlpha=1}
// ---- construction
$('money').innerHTML='<span id=mL style="position:absolute;right:672px;top:0"></span><span id=mR style="position:absolute;left:672px;top:0"></span>';
split('fcfa','');$('fcfa').innerHTML='<span id=fc style="position:absolute;left:745px;top:-14px;font-size:60px;letter-spacing:.16em">FCFA</span>';
split('f50','50');split('f50b','FLACONS');split('ch1','ELLE A');split('ch2','TOUT CHANGÉ');split('q2b','d’une meilleure');split('q2c','histoire.');
for(let i=0;i<21;i++)$('ticks').innerHTML+='<i style="flex:1;height:54px;border-radius:5px"></i>';
const CARD=(id,p)=>`<div class=card id=${id}><div class=im><canvas width=360 height=400></canvas><svg class=full width=360 height=400 fill=none stroke=#EF4444 stroke-width=16 stroke-linecap=round><path d="M34 40L326 360"/><path d="M326 40L34 360"/></svg></div><b>Huile capillaire</b><span>${p}</span></div>`;
$('s2').innerHTML=CARD('k0','6 900 FCFA')+CARD('k1','6 900 FCFA')+CARD('k2','6 900 FCFA');$('pile').innerHTML=CARD('j0','6 900 FCFA')+CARD('j1','6 900 FCFA')+CARD('j2','6 900 FCFA');
const NT=['Aïssatou','Fatou','Mariam','Awa','Khady','Rokia'].map((n,i)=>[n,i%2]);$('nts').innerHTML=NT.map(([n,o],i)=>`<div class=nt id=n${i}><i style="background:${o?'#FF7900':'#1DC8F1'}"></i><div><b>Paiement de ${n}</b><br>${o?'Orange Money':'Wave'}</div><u>+6 900 FCFA</u></div>`).join('');
let r='';for(let i=0;i<14;i++){const a=(i/14)*2*Math.PI-Math.PI/2,b=((i+.8)/14)*2*Math.PI-Math.PI/2,R=196;r+=`<path d="M${210+R*Math.cos(a)} ${210+R*Math.sin(a)}A${R} ${R} 0 0 1 ${210+R*Math.cos(b)} ${210+R*Math.sin(b)}" fill=none stroke-width=14 stroke-linecap=round />`}$('ring').innerHTML='<circle cx=210 cy=210 r=184 fill=#070A12d9 />'+r;
$('ann').innerHTML=`<path id=c1 d="M300 640C250 500 420 430 560 470C720 515 760 690 650 790C530 890 330 860 285 720C270 650 300 590 380 545" stroke=#F8FAFC stroke-width=9 /><path id=c2 d="M330 392C330 430 340 450 372 480" stroke=#F8FAFC stroke-width=7 /><path id=c3 d="M770 1200C780 1130 740 1080 660 1060M660 1060l34 -14M660 1060l24 30" stroke=#FBBF24 stroke-width=8 />`;
let cv='M90 1290';for(let i=1;i<=60;i++){const u=i/60;cv+=`L${90+900*u} ${1290-430*(Math.exp(4*u)-1)/(Math.exp(4)-1)}`}
$('curve').innerHTML=`<defs><linearGradient id=gg x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color=#F59E0B stop-opacity=.5 /><stop offset=1 stop-color=#F59E0B stop-opacity=0 /></linearGradient><clipPath id=cp><rect id=cpr x=0 y=0 width=0 height=1920 /></clipPath></defs><g clip-path=url(#cp)><path d="${cv}L990 1290Z" fill=url(#gg) /><path d="${cv}" stroke=#FBBF24 stroke-width=11 stroke-linecap=round /></g><path d="M90 1290H990" stroke=#ffffff40 stroke-width=2 /><circle id=dot r=18 fill=#fff /><text x=90 y=1340 font-family=I font-weight=600 font-size=30 fill=#94a3b8>Jour 1</text><text x=990 y=1340 text-anchor=end font-family=I font-weight=600 font-size=30 fill=#94a3b8>Mois suivant</text>`;
const dash=(p,k)=>{const l=p._l||(p._l=p.getTotalLength());p.style.strokeDasharray=l+' '+l;p.style.strokeDashoffset=l*(1-k);p.style.visibility=k>0?'visible':'hidden'};
// sous-titres : groupes courts
const CH=[];T.forEach((p,pi)=>{let c=[],n=0;const fl=()=>{if(c.length)CH.push(c);c=[];n=0};p.w.forEach((q,i)=>{if(n+q[0].length>24&&c.length)fl();c.push(q);n+=q[0].length+1;if(/[,:]$/.test(q[0])&&n>9)fl()});if(c.length==1&&c[0][0].length<9&&CH.length&&CH[CH.length-1][0][1]>=p.s){CH[CH.length-1].push(...c)}else fl()});
let capk=-1;function caps(t){let i=CH.findIndex((c,i)=>t>=c[0][1]-.04&&t<Math.min(c[c.length-1][2]+.3,i+1<CH.length?CH[i+1][0][1]-.04:1e9));if(i!=capk){$('cap').innerHTML=i<0?'':CH[i].map(q=>`<span>${q[0]}</span>`).join('');capk=i}if(i<0)return;const k=eo(P(t,CH[i][0][1]-.04,.16));$('cap').style.transform=`translateY(${(1-k)*18}px)`;$('cap').style.opacity=k;[...$('cap').children].forEach((e,j)=>{const q=CH[i][j],nx=CH[i][j+1],on=t>=q[1]-.02&&t<(nx?nx[1]-.02:q[2]+.3);e.style.color=on?'#FBBF24':'#F8FAFC'})}
function dust(t,o,gold=0){const g=$('dust').getContext('2d');g.clearRect(0,0,1080,1920);for(let i=0;i<46;i++){const d=.3+rnd(i)*.9,x=(rnd(i+50)*1200+t*(14+30*d)*(rnd(i+9)>.5?1:-1)+Math.sin(t*.7+i)*20+12000)%1200-60,y=((rnd(i+99)*2000-t*26*d)%2000+2000)%2000-40,R=1.2+d*d*3.2;g.globalAlpha=o*(.18+.4*rnd(i+3))*(.6+.4*Math.sin(t*1.4+i*2));const G=g.createRadialGradient(x,y,0,x,y,R*2);G.addColorStop(0,'#ffe2a6');G.addColorStop(.35,'#FBBF24');G.addColorStop(1,'#F59E0B00');g.fillStyle=G;g.fillRect(x-R*2,y-R*2,R*4,R*4)}
 if(gold>0&&gold<2.6){for(let i=0;i<120;i++){const a=-Math.PI*(.08+.84*rnd(i+7)),v=500+1150*rnd(i+21),q=gold,x=540+Math.cos(a)*v*q*(1/(1+q*.7)),y=640+Math.sin(a)*v*q*(1/(1+q*.7))+430*q*q,s=4+9*rnd(i+5);g.globalAlpha=cl(1.6-q*.75)*(.5+.5*rnd(i));g.fillStyle=rnd(i+2)>.4?'#FBBF24':'#FDE9B8';g.save();g.translate(x,y);g.rotate(q*4*rnd(i+8)+i);g.fillRect(-s,-s*.35*Math.abs(Math.cos(q*7+i)),s*2,s*.7*Math.abs(Math.cos(q*7+i))+1);g.restore()}}g.globalAlpha=1}
const env=t=>{if(!TL.env)return .35+.3*Math.sin(t*9)*Math.sin(t*3.1);return TL.env[cl(Math.floor(t*60),0,TL.env.length-1)]};
function flask(card,u){return draw(card.querySelector('canvas'),'flacons',u,{z:1.15,y:20})}
// ---- rendu
async function render(t){
 const bg=$('bg'),B1=A[1],B2=A[2],B3=A[3],B4=A[4],act=t<B1?1:t<B2?2:t<B3?3:t<B4?4:5;
 const t2b=ps(6)-.12,t4b=ps(12)-.14,t4c=ps(13)-.12;
 show('s1',act==1);show('s2',act==2&&t<t2b);show('s2b',act==2&&t>=t2b);show('s3',act==3);show('s4',act==4&&t<t4b);show('s4b',act==4&&t>=t4b&&t<t4c);show('s4c',act==4&&t>=t4c);show('s5',act==5);
 bg.style.filter='none';bg.style.transform='none';bg.style.opacity=1;let grade='none',shx=0,shy=0,dO=.8,gold=0;$('grade').style.opacity=1;
 const shake=(t0,a,d=.45)=>{const k=P(t,t0,d);if(t>=t0&&k<1){const e=(1-k)**2*a;shx+=e*Math.sin((t-t0)*88);shy+=e*Math.cos((t-t0)*71)}};
 if(act==1){
  const c0=w(1,'cinquante')-.25,c1=ps(2)-.05;const u=t<c0?.42*(t/c0):.42+.58*P(t,c0,c1-c0),z0=w(3,'zéro');
  const sad=io(P(t,ps(2)-.1,.6)),red=ex(P(t,z0,.25)),pu=1+.05*P(t,c1,3);
  await draw(bg,'flacons',u,{z:pu*(1+.10*io(P(t,c0,c1-c0))),y:95*io(P(t,c0,c1-c0))});bg.style.filter=`saturate(${1-.9*sad}) brightness(${1.08+.42*io(P(t,c0,c1-c0))-.45*sad-.25*red})${red?` blur(${red*7}px)`:''}`;
  const m0=w(1,'150'),mo=c0+.3;if(t<mo+.4){await draw($('fg'),'masque',Math.min(1,u/.42),{});const fg=$('fg').getContext('2d');fg.globalCompositeOperation='source-in';await draw($('fg'),'flacons',u,{clear:false});fg.globalCompositeOperation='source-over';$('fg').style.opacity=1-P(t,mo,.3)}else $('fg').style.opacity=0;
  const mk=ex(P(t,m0-.05,.6)),n=150000*eo(P(t,m0-.05,.5)),q=ei(P(t,mo,.3)),s=fr(Math.max(n,1000)).split(' ');$('mL').textContent=s[0];$('mR').textContent=s[1]||'000';
  st('mL',{x:-(1-mk)*260-q*500,o:P(t,m0-.05,.12)*(1-q)});st('mR',{x:(1-mk)*260+q*500,o:P(t,m0-.05,.12)*(1-q)});st('fc',{y:(1-ex(P(t,w(1,'derniers'),.5)))*30+0,o:P(t,w(1,'derniers'),.2)*(1-q)});
  const f0=w(1,'flacons')-.1,fo=ps(2)-.1;letters('f50',t,f0,{out:fo,d:.6,g:.06});letters('f50b',t,f0+.12,{out:fo});
  const dk=P(t,ps(2),.25)*(1-P(t,z0-.12,.1)),dd=io(P(t,ps(2)+.05,pe(2)-ps(2)));st('days',{o:dk,y:(1-eo(P(t,ps(2),.4)))*40});$('dl').textContent='JOUR '+Math.max(1,Math.round(21*dd));[...$('ticks').children].forEach((e,i)=>{const on=dd*21>i;e.style.background=on?'#EF4444':'#ffffff26';e.style.transform=`scaleY(${on?1:.55})`});
  const zk=P(t,z0,.2);st('zero',{o:P(t,z0-.01,.04),s:L(1.9,1,eo(zk))*(1+.05*P(t,z0,1.5)),bl:(1-eo(zk))*26});$('zero').style.textShadow='0 0 140px #ef4444aa';st('vente',{o:P(t,w(3,'vente'),.05),s:L(1.5,1,eo(P(t,w(3,'vente'),.2))),bl:(1-eo(P(t,w(3,'vente'),.2)))*14});
  shake(z0,26);shake(w(3,'vente'),18);if(red)grade=`radial-gradient(70% 45% at 50% 38%,rgba(190,20,25,${.42*red}),rgba(40,2,6,${.6*red}) 75%)`;dO=.8*(1-sad);
 }else if(act==2&&t<t2b){
  const u=P(t,B1,t2b-B1);await draw(bg,'amina',u,{z:1.04+.05*u,x:-40+30*u});bg.style.filter='brightness(1.4) contrast(1.04)';
  const q0=[w(4,'photos'),w(4,'belles'),w(4,'prix')],X=[610,105,560],Y=[150,800,690],Z=[-120,60,180],n0=w(5,'personne'),fl=w(5,'flacon');
  for(let i=0;i<3;i++){const e=$('k'+i),k=ex(P(t,q0[i]-.1,.8)),x0=n0+i*.13,xk=io(P(t,x0,.2)),dr=ei(P(t,fl+.02+i*.07,.55)),lt=t-q0[i];await flask(e,.03+i*.13);
   st(e,{x:X[i]+(1-k)*(i==1?-700:700)-26*u*(1+Z[i]/200),y:Y[i]+Math.sin(t*1.1+i*2)*9+dr*1500,z:Z[i]+60*u,ry:(i==1?16:-14)+(1-k)*(i==1?-60:60)+Math.sin(t*.8+i)*3,rx:4+dr*40,r:(i-1)*2+dr*(i==1?-24:18),o:P(t,q0[i]-.1,.15)});
   e.firstChild.firstChild.style.filter=`saturate(${1-xk}) brightness(${1-.45*xk})`;const ps_=e.querySelectorAll('path');dash(ps_[0],eo(P(t,x0,.16)));dash(ps_[1],eo(P(t,x0+.1,.16)));
   const pr=e.querySelector('span'),pk=i==2?spr(t-w(4,'prix')-.2):1;pr.style.color=i==2&&t>w(4,'prix')&&!xk?'#FBBF24':'#cbd5e1'}
 }else if(act==2){
  bg.style.opacity=0;const k0=w(6,'fin'),k3=w(6,'douleur');st('d0',{o:P(t,t2b,.15)*(1-.35*P(t,k0,.2)),y:(1-eo(P(t,t2b,.4)))*30});
  const hit=(e,t0,a=1.7)=>{const k=eo(P(t,t0-.03,.22));st(e,{o:P(t,t0-.03,.05),s:L(a,1,k),bl:(1-k)*18})};hit('d1',k0-.12);hit('d2',w(6,'une')-.0,1.3);hit('d3',k3,1.9);shake(k0-.1,16);shake(k3,24);
  $('s2b').style.background=`radial-gradient(75% 50% at 50% 42%,rgba(245,158,11,${.05+.2*ex(P(t,k3,.4))}),#070A12 72%)`;
  // trois brins qui se tressent : la douleur (rouge, defaite) devient tresse (or)
  const pr=.12+.88*P(t,t2b,B2-t2b)**1.3,N=110;let h='';for(let j=0;j<3;j++)for(let pass=0;pass<2;pass++){let d='';for(let i=0;i<=N*Math.min(1,pr*1.25);i++){const v=i/N,y=-60+2040*v,op=cl((v-pr*1.02+.10)*9),ph=v*Math.PI*9+j*2.094,x=540+Math.sin(ph)*150*(1+op*(1.6+j*.5))+op*Math.sin(v*31+j*9)*70;d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)}if(d)h+=`<path d="${d}" fill=none stroke="${pass?['#F59E0B','#B9770E','#FBBF24'][j]:'#070A12'}" stroke-opacity="${pass?.34:.9}" stroke-width="${pass?34:50}" stroke-linecap=round />`}$('braid').innerHTML=h;st('braid',{o:1});
 }else if(act==3){
  const u=P(t,B2,B3-B2),t9=ps(9);await draw(bg,'tresses',u,{z:1.02+.06*u});
  const co=ps(8)-.05;letters('ch1',t,w(7,'elle')-.1,{out:co});letters('ch2',t,w(7,'tout')-.05,{out:co+.05});
  const hs=w(8,'raconté');bg.style.filter=t<hs?`brightness(${L(.85,.5,P(t,co,.3))})`:`brightness(${L(.5,1.4,io(P(t,hs,.6)))})`;
  for(let i=0;i<3;i++){const e=$('j'+i),i0=co+i*.08,k=ex(P(t,i0,.6)),g0=w(8,'catalogue')-.1,gk=io(P(t,g0+(2-i)*.04,.42)),o=ei(P(t,hs-.1,.4));await flask(e,.03+i*.13);st(e,{x:L([90,350,610][i],340+i*10,gk),y:L(480,540-i*14,gk)+(1-k)*900+o*1500,z:L(0,i*30,gk),r:L([-8,2,9][i],(i-1)*2,gk)-o*14,ry:L([18,0,-18][i],0,gk),o:P(t,i0,.1)*(1-P(t,hs+.32,.05))});e.firstChild.firstChild.style.filter='saturate(.25) brightness(.8)';e.querySelectorAll('path').forEach(p=>dash(p,0))}
  const rk=P(t,w(8,'vraie')-.1,.25);st('rec',{o:rk});$('rec').firstChild.style.opacity=(t*1.6)%1<.6?1:.25;$('rect').textContent='SON HISTOIRE   00:'+String(Math.max(0,Math.floor((t-hs)*1))).padStart(2,'0');
  const g=$('wave').getContext('2d');g.clearRect(0,0,1080,1920);if(rk>0){const by=w(9,'quatorze')-.1,hh=1;for(let i=0;i<61;i++){const q=Math.abs(i-30)/30,a=env(t-q*.42)*(1-q*.75)*rk,h=8+a*150*(.55+.45*Math.sin(i*1.7+t*9))*hh;g.fillStyle=`rgba(251,191,36,${.95-.6*q})`;g.beginPath();g.roundRect(145+i*13,1335-h/2,7,h,3.5);g.fill()}}
  const a1=w(9,'tempes'),bO=w(9,'quatorze')-.15,fo=1-P(t,bO,.2);dash($('c1'),io(P(t,a1-.05,.5))*(fo>0));dash($('c2'),eo(P(t,a1+.3,.2))*(fo>0));$('ann').style.opacity=1;st('an1',{o:P(t,a1+.3,.08)*fo,x:(1-ex(P(t,a1+.3,.4)))*-60});
  const a2=w(9,'tresses')-.1;dash($('c3'),eo(P(t,a2,.35))*(fo>0));st('an2',{o:P(t,a2+.1,.08)*fo,x:(1-ex(P(t,a2+.1,.4)))*60});
  const bk=t-bO;st('badge',{o:P(t,bO,.08),s:bk>0?L(.5,1.12,spr(bk,1.7,7)):0.5,ry:(1-eo(P(t,bO,.6)))*-70});const nd=14*io(P(t,bO+.05,.75));$('b14').textContent=Math.max(1,Math.round(nd));[...$('ring').querySelectorAll('path')].forEach((p,i)=>p.setAttribute('stroke',nd>i+.4?'#FBBF24':'#ffffff2e'));
 }else if(act==4&&t<t4b){
  await draw(bg,'tresses',.5,{z:1.5,f:'none'});bg.style.filter='blur(34px) brightness(.38)';
  const k=ex(P(t,B3-.02,1)),li=w(11,'lien'),pg=w(11,'page')-.25,wv=w(11,'wave'),om=w(11,'orange'),c2=w(11,'deux'),fin=w(11,'clics')+.12;
  const zo=io(P(t,w(11,'encaisse'),.7));st('ph',{y:(1-k)*900+Math.sin(t*1.2)*6+30,z:-60+zo*50,ry:L(-52,-15,k)+30*io(P(t,pg-.3,1.2))-zo*7+Math.sin(t*.9)*2,rx:L(28,7,k)-3*zo,r:L(8,2,k)-2*zo});
  await draw($('pvc'),'tresses',((t-B3)*.22)%1,{f:'brightness(1.45)'});$('views').textContent=fr(120*Math.pow(10,2.6*io(P(t,B3+.1,1.9))))+' vues';
  const sl=io(P(t,pg,.42));st('pv',{x:-160*sl,o:1-.6*sl});st('pp',{x:508*(1-sl)});await draw($('ppc'),'flacons',.1+.1*P(t,pg,4),{z:1,y:10});
  $('lk').style.transform=`scale(${1-.06*Math.sin(Math.PI*P(t,pg-.28,.24))})`;
  const sel=P(t,c2,.1);[['p1',wv,0,'#1DC8F1'],['p2',om,1,'#FF7900']].forEach(([e,t0,i,c])=>{const a=spr(t-t0+.05,1.8,7);st(e,{s:t<t0-.05?.94:L(.94,1,a),o:t<t0-.05?.35:i?1-.55*sel:1});$(e).style.boxShadow=t>=t0-.05?`0 0 0 5px ${c},0 14px 50px ${c}88`:'none'});
  st('p3',{s:1-.05*Math.sin(Math.PI*P(t,fin-.2,.2)),o:P(t,c2-.02,.15)});const t1=c2-.05,t22=fin-.18,taps=[[pg-.24,254,1010],[t1,300,794],[t22,254,1050]];let tp=null;taps.forEach(([a,x,y])=>{if(t>a-.3&&t<a+.3)tp=[a,x,y]});if(tp){const[a,x,y]=tp,q=eo(P(t,a-.3,.26)),o=P(t,a,.28);st('tap',{x:x-45,y:y-45+(1-q)*130,s:t<a?L(1.2,.8,q):L(.8,1.9,o),o:q*(1-o)})}else st('tap',{o:0});
  const n=t>=t22?2:t>=t1?1:0;$('clic').innerHTML=n?`<span style="color:var(--or2)">${n}</span> clic${n>1?'s':''}`:'';st('clic',{o:n?1:0,s:n==0?1:L(1.35,1,eo(P(t,n==2?t22:t1,.25)))});
  const ok=P(t,fin,.14);st('ok',{o:ok});dash($('okc'),eo(P(t,fin,.35)));dash($('okp'),eo(P(t,fin+.12,.25)));
 }else if(act==4&&t<t4c){
  const r0=w(12,'rupture'),k=P(t,t4b+.1,r0-t4b-.15),u=Math.pow(k,1.25),hit=t>=r0;await draw(bg,'vide',u,{z:1.16+.04*P(t,t4b,3),y:120});bg.style.filter=hit?`brightness(${L(1,.5,ex(P(t,r0,.2)))}) saturate(.7)`:'none';
  const n=Math.round(50*u);$('sn').innerHTML=n+'<span style="font-size:52px;color:#94a3b8"> / 50</span>';$('sj').textContent='JOUR '+(1+Math.min(3,Math.floor(u*4)));st('sold',{o:P(t,t4b+.05,.2)});
  NT.forEach((q,i)=>{const e='n'+i,i0=t4b+.12+i*.17,j=ex(P(t,i0,.5)),after=NT.reduce((s,_,m)=>s+(m>i?ex(P(t,t4b+.12+m*.17,.5)):0),0),o=hit?1-P(t,r0-.02,.1):1;st(e,{y:300+after*152+(1-j)*-160,z:-after*26,s:1,rx:(1-j)*50,o:P(t,i0,.08)*o*cl(5.6-after)})});
  const sk=P(t,r0,.13);st('stamp',{o:P(t,r0,.03),s:L(2.6,1,sk*sk)*(1+.02*P(t,r0+.13,2)),r:-8});shake(r0+.12,30);
 }else if(act==4){
  bg.style.opacity=0;const c=w(13,'cent'),k=io(P(t,t4c+.1,c+.25-t4c)),n=100*ei(k)**.6;$('n100').textContent=Math.round(n);const done=t>=c+.33;st('n100',{s:(.82+.18*k)*(done?1+.09*Math.exp(-7*(t-c-.33))*Math.cos((t-c-.33)*16):1)});$('n100').style.color=done?'#FBBF24':'#F8FAFC';$('n100').style.textShadow=done?'0 0 120px #f59e0b88':'none';st('ncl',{o:P(t,w(13,'clientes')-.05,.12),y:(1-eo(P(t,w(13,'clientes')-.05,.35)))*30});
  const uu=.02+.98*k,x=90+900*uu,y=1290-430*(Math.exp(4*uu)-1)/(Math.exp(4)-1);$('cpr').setAttribute('width',x);$('dot').setAttribute('cx',x);$('dot').setAttribute('cy',y);
  $('s4c').style.background=`radial-gradient(80% 50% at 50% 30%,rgba(245,158,11,${.06+.2*k}),#070A12 75%)`;gold=Math.max(0,t-c-.3);
 }else{
  const q2=ps(15)-.1,pr=w(14,'produit'),ct=ps(16)-.1;
  if(t<q2){const off=ex(P(t,pr+.25,.35));await draw(bg,'flacons',.02+.1*P(t,B4,3),{z:.82,y:330});bg.style.filter=`brightness(${L(1.05,.12,off)}) saturate(${1-.8*off})`;grade=`radial-gradient(42% 34% at 50% 62%,#0000 40%,#070A12 100%),linear-gradient(#070A12 18%,#0000 46%)`}
  else{const u=P(t,q2,A[5]-q2);await draw(bg,'amina',.5+.5*u,{z:1.12+.08*u,y:180});bg.style.filter=`brightness(${.95*ex(P(t,q2,.8))}) saturate(1.15)`;grade='linear-gradient(#070A12d9 10%,#070A1280 50%,#070A12cc)'}
  st('q1',{o:P(t,B4+.05,.2)*(1-P(t,q2-.05,.12)),y:(1-eo(P(t,B4+.02,.5)))*36,s:1+.03*P(t,B4,3)});$('pst').style.transform=`scaleX(${io(P(t,pr+.2,.28))})`;
  const up=io(P(t,ct,.5));st('q2',{y:-120*up,s:1-.08*up,o:t<q2?0:1});st('q2a',{o:P(t,q2+.02,.18),y:(1-eo(P(t,q2,.4)))*30});letters('q2b',t,w(15,'une')-.1,{g:.02});letters('q2c',t,w(15,'histoire')-.12,{g:.035,d:.7});
  const h=w(15,'histoire');gold=0;st('sub',{o:P(t,ct+.05,.15),y:(1-eo(P(t,ct+.05,.4)))*24});const m=w(16,'méthode')-.1,ck=t-m;st('cta',{o:P(t,m,.08),s:ck<=0?.7:L(.7,1,spr(ck,1.6,7))*(1+.018*Math.sin(Math.max(0,ck-.7)*5.5)*P(t,m+.7,.2)),y:(1-eo(P(t,m,.4)))*60});$('sh').style.left=L(-260,1060,io(P(t,m+.45,.9)))+'px';$('arr').style.transform=`translateX(${7*Math.sin(t*7)}px)`;
 }
 $('grade').style.background=grade;dust(t,dO,gold);
 // transitions : whip-zoom + light leak a chaque changement d'acte ; coupes internes plus legeres
 let Z=1,X=0,lk=0,R=0;[B1,B2,B3,B4].forEach((b,i)=>{const s=i%2?-1:1;if(t>=b-.2&&t<b){const k=ei(P(t,b-.2,.2));Z*=1+.9*k;X+=s*900*k*k;R+=s*5*k;lk=Math.max(lk,k)}else if(t>=b&&t<b+.42){const k=1-eo(P(t,b,.42));Z*=1+.7*k;X-=s*620*k*k;R-=s*4*k;lk=Math.max(lk,(1-P(t,b,.42))**2)}});
 [t2b,t4b,t4c].forEach(b=>{if(t>=b&&t<b+.3){const k=1-eo(P(t,b,.3));Z*=1+.22*k;lk=Math.max(lk,.3*k)}});
 $('stage').style.transform=`translate(${X+shx}px,${shy}px) rotate(${R}deg) scale(${Z})`;
 $('leak').style.background=lk>.01?`radial-gradient(60% 45% at ${L(10,95,P(t%8,0,8))}% 22%,rgba(255,196,84,${.95*lk}),#0000 75%),radial-gradient(70% 50% at 100% 78%,rgba(245,120,11,${.8*lk}),#0000 70%),linear-gradient(100deg,rgba(255,170,50,${.35*lk}),#0000 60%)`:'none';
 const fz=w(3,'zéro'),fs=w(12,'rupture')+.12;$('flash').style.background=t>=fz&&t<fz+.1?`rgba(255,60,50,${.55*(1-P(t,fz,.1))})`:t>=fs&&t<fs+.08?`rgba(255,255,255,${.35*(1-P(t,fs,.08))})`:lk>.8?`rgba(255,228,170,${(lk-.8)*2.4})`:'none';
 caps(t);
 const fi=P(t,0,.25),fo=P(t,TL.dur-.22,.2);document.body.style.opacity=(.25+.75*fi)*(1-fo);
}
window.render=render;window.ready=document.fonts.ready.then(()=>Promise.all(['800 40px J','600 40px I','italic 600 40px PF'].map(f=>document.fonts.load(f))));
