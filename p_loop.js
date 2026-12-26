/* ===== שמירה ולולאה ===== */
/* ===== רחוב חי: אוטובוס, קטנוע, הולכי רגל וחתול =====
 כל דמות צולמה במרחק אחד. הגדלה סביב נקודת המגוז נותנת תנועה נכונה לאורך הרחוב */
const VPX=.96985,VPY=.4448,MV={bus:[1,3.2,20,6.5,8,0],mop:[1,3.4,20,7,8,0],pa:[4,4.2,26,1.35,8,2.1],pb:[4,4.4,26,1.2,8,2.0],pc:[4,4.4,24,1.05,8,1.7],ct:[4,0,0,.9,6.2,2.6],cs:[2,0,0,0,5.6,.6]};
let lf=null,lfN=2.5;
const lifeReset=()=>{lf=null;lfN=1.5;$('mvl').innerHTML=''};
function lifeGo(){const l=S.home<3?['pa','pb','pc','ct','cs']:['bus','mop','mop','pa','pb','pc','ct','cs'],k=window.__lk||pick(l),m=MV[k],d=document.createElement('div');d.className='mv';d.innerHTML=Array.from({length:m[0]},(_,i)=>`<img src="${IM('v'+k+i)}" alt="" class="${i?'':'on'}">`).join('');$('mvl').append(d);
 lf={k,m,d,y:m[1],t:0,at:7.5+Math.random()*6,n:0};if(S.amb&&S.snd&&ac&&k==='mop')engine(95,150,3.2,.018);if(S.amb&&S.snd&&ac&&k==='bus')engine(48,38,5,.05)}
function life(dt){if(calm||tab!=='cash')return;if(!lf){if((lfN-=dt)<=0)lifeGo();return}
 const o=lf,m=o.m,e=o.d,w=e.clientWidth,h=e.clientHeight,s=Math.max(w/720,h/1040),ox=(w-720*s)*.92+VPX*720*s,oy=(h-1040*s)*.3+VPY*1040*s;o.t+=dt;let k,tx=0,op;
 if(o.k==='ct'){const x=2.6-o.t*m[3];k=m[4]/o.at;tx=x*832/o.at*s;op=Math.min(1,o.t*2)*(x<-6.6?0:1);if(x<-7)o.end=1}
 else if(o.k==='cs'){k=m[4]/(o.at+1);op=Math.min(1,o.t,16-o.t);if(o.t>16)o.end=1}
 else{o.y+=m[3]*dt*Math.min(1,.35+o.t);k=m[4]/o.y;op=Math.min(1,o.t*1.6,(m[2]-o.y)/(m[2]*.3));if(o.y>m[2])o.end=1}
 e.style.transformOrigin=`${ox}px ${oy}px`;e.style.transform=`translateX(${tx}px) scale(${k})`;e.style.opacity=Math.max(0,op);const z=o.k==='ct'||o.k==='cs'?o.at:o.y;$('mvl').style.zIndex=z<9?2:0;$('vei').style.zIndex=1;
 if(m[0]>1){const n=Math.floor(o.t*(o.k==='cs'?1.3:o.k==='ct'?7:m[5]*2.1))%m[0];if(n!==o.n){e.children[o.n].className='';e.children[n].className='on';o.n=n}}
 if(o.end){e.remove();lf=null;lfN=.8+Math.random()*3}}
/* רעשי רחוב: זמזום, צפירה רחוקה, ציפורים ביום וצרצרים בלילה */
let hum=null,aT=4;
function engine(a,b,d,v){try{const o=ac.createOscillator(),g=ac.createGain(),q=ac.createBiquadFilter(),t=ac.currentTime;o.type='sawtooth';o.frequency.setValueAtTime(a,t);o.frequency.linearRampToValueAtTime(b,t+d);q.type='lowpass';q.frequency.value=420;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.5);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(q).connect(g).connect(ac.destination);o.start();o.stop(t+d)}catch(e){}}
function amb(){const on=S.amb&&S.snd&&ac&&!document.hidden;if(on&&!hum)try{const b=ac.createBuffer(1,ac.sampleRate*4,ac.sampleRate),d=b.getChannelData(0);let x=0;for(let i=0;i<d.length;i++){x=(x+(Math.random()*2-1)*.03)/1.012;d[i]=x*2.2*Math.min(1,i/9e3,(d.length-i)/9e3)}const s=ac.createBufferSource(),q=ac.createBiquadFilter(),g=ac.createGain();s.buffer=b;s.loop=true;q.type='lowpass';q.frequency.value=520;g.gain.value=.05;s.connect(q).connect(g).connect(ac.destination);s.start();hum={s,g}}catch(e){}
 if(!on&&hum){try{hum.s.stop()}catch(e){}hum=null}}
function ambT(dt){if(!hum){if(ac)amb();return}if(!S.snd||!S.amb)return amb();if(tab!=='cash'||(aT-=dt)>0)return;aT=4+Math.random()*7;const n=tod()==='n',z=Math.random();
 if(n)for(let i=0;i<5;i++)setTimeout(()=>snd(4300,.05,.006),i*85);else if(z<.62||S.home<3)for(let i=0;i<3+Math.random()*4;i++)setTimeout(()=>snd(2600+Math.random()*1500,.07,.009),i*110);
 if(!n&&z>.8&&S.home>2){snd(410,.22,.012);snd(520,.22,.012)}}
const KEY='agora-exit-v1';
function save(){S.last=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function away(s){if(s<60)return;s=Math.min(s,28800+14400*S.fs[7]);const v=net()*s;if(v>0){earn(v);dlg(`<h2>חזרת! התגעגענו</h2><p>כשלא היית פה נכנסו ${f(v)}, אחרי שכבר שילמנו את החשבונות.</p><button class="buy" data-d="x">יופי, לקופה</button>`)}}
let last=performance.now(),dT=0,sT=0;
function loop(t){const dt=Math.min(1,(t-last)/1000);last=t;const open=$('ov').style.display==='grid';if(!open)step(dt);
 life(dt);ambT(dt);if(S.wm&&!open){const m=S.wm;S.wm='';dlg(`<h2>הקרב השבועי נגמר</h2><p>${esc(m)}</p><button class="buy" data-d="x">לשבוע החדש</button>`)}
 if((ct-=dt)<=0)combo=0;const m=1+Math.min(4,Math.floor(combo/10))*.5,c=$('combo');c.style.visibility=m>1?'visible':'hidden';st(c,`רצף פי ${m}`);
 if(gT&&!open){if((gT-=dt)<=0){gT=0;endBet()}}
 if(view()==='biz')for(const i of vis()){const u=$('b'+i)?.querySelector('u');if(u)u.style.transform=`scaleX(${mgd(i)&&cyc(i)<.35?1:Math.max(0,S.pr[i])})`}
 if(!open){if(ev==null){if(S.u[0]&&(evT-=dt)<=0){ev=pick(evOk());evL=45;st($('msgt'),EV[ev][1]);$('msg').style.display='flex';snd(990,.15)}}else if((evL-=dt)<=0)evEnd();
 if(pL){if((pL-=dt)<=0){pL=0;pT=60;$('pita').style.display='none'}}else if(S.u[0]&&tab==='cash'&&(pT-=dt)<=0){pL=11;const p=$('pita');if(!p.dataset.o)p.dataset.o=p.innerHTML;p.innerHTML=hol()>=0?htPic(hol()):p.dataset.o;p.style.display='block';p.style.left=(8+Math.random()*68)+'%';p.style.top=(20+Math.random()*20)+'%'}}
 if((dT+=dt)>.15){dT=0;draw()}if((sT+=dt)>5){sT=0;save()}
 requestAnimationFrame(loop)}
let hid=0;
document.addEventListener('visibilitychange',()=>{if(document.hidden){save();amb();hid=Date.now()}else if(hid){away((Date.now()-hid)/1000);hid=0;last=performance.now()}});
function start(d){let o=load(d);if(!o)try{o=load(JSON.parse(localStorage.getItem(KEY)))}catch(e){}
 if(o)S=o;if(S.pend){S.cash+=S.pend;S.pend=0}if(S.reset){S.reset=0;save();dlg(`<h2>המשחק עבר לסכומים אמיתיים</h2><p>דוכן ראשון ב-1,800 ₪, דירות במחירי 2026, ואקזיט בערך במיליארד. לכן מתחילים מחדש. השם ופריטי הנוסטלגיה נשמרו, ועוד 15 גוגואים מתנה.</p><button class="buy" data-d="x">יאללה, מהתחלה</button>`)}else away((Date.now()-S.last)/1000);draw();requestAnimationFrame(t=>{last=t;loop(t)})}
window.claude?.hot?.snapshot?.(()=>S);
window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data);
