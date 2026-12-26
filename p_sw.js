/* ===== החלקת כסף ===== */
/* שטר או מטבע מיוחד */
let spT=0;const re=x=>{x.s=1;S.bo=S.bo.filter(b=>!(b.s&&b.m===x.m));S.bo.unshift(x)};
function special(k){const nw=!S.sp[k]++,c=SPC[k];cnt('n60');let x='';
 if(k===0){S.n60++;gogo(1)}if(k===1){const v=Math.max(20,pot()*60);earn(v);x=' '+f(v)}if(k===2)S.wv=1;if(k===3)re({m:2,t:40,b:null});if(k===4)gogo(3);if(k===5)re({m:3,t:45,b:FOOD});
 nw?dlg(`<img src="${IM(c.i)}" alt="" style="width:100%;max-height:210px;object-fit:contain"><h2>חדש באלבום: ${c.n}</h2><p>${c.d}. ${c.p}${x&&':'+x}. כל כסף מיוחד ראשון מוסיף 2% קבוע להכנסות.</p><button class="buy" data-d="x">לשים באלבום</button>`):toast(`${c.n}! ${c.p}${x&&':'+x}`)}
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let combo=0,ct=0;const P=new Map();
function fling(dx,dy){S.taps++;cnt('sw');if(++combo===40)cnt('cb');combo=Math.min(41,combo);ct=1.5;const sp=gold;const v=tapV(1+Math.min(4,Math.floor(combo/10))*.5)*(sp===1?60:sp?10:1);earn(v);(gold?gold===1:S.coin>5)?paper():tink(combo);
 const m=$('money'),r=m.getBoundingClientRect(),q=$('stack').getBoundingClientRect(),d=document.createElement('div');d.className='fl';d.innerHTML=$('stack').children[1].innerHTML;
 d.style.cssText=`left:${q.left-r.left}px;top:${q.top-r.top}px;width:${q.width}px;height:${q.height}px`;m.append(d);
 const an=d.animate(calm?[{opacity:1},{opacity:0}]:[{transform:`perspective(900px) translate(${dx}px,${dy}px)`},{transform:`perspective(900px) translate(${dx*2.6+(Math.random()-.5)*60}px,${-q.top-q.height}px) rotate3d(1,${(Math.random()-.5).toFixed(2)},.35,${S.coin>5||gold?70+Math.random()*50:300+Math.random()*200}deg) scale(.32)`}],{duration:calm?200:480,easing:'cubic-bezier(.2,.6,.5,1)'});an.onfinish=()=>d.remove();
 txt('+'.slice(1)+f(v),q.left-r.left+q.width*.5-34+(Math.random()-.5)*50,q.top-r.top-10);
 if(sp){gold=0;special(sp-1);setCoin();win()}else if(S.taps>12&&performance.now()>spT&&Math.random()<.03){spT=performance.now()+25000;const z=Math.random();gold=z<.25?1:2+Math.floor((z-.25)/.15001);setCoin();snd(1200,.25,.06)}
 if(Math.random()<.012*(1+gear('gog')+tg('gog'))){gogo(1);toast('מצאת גוגו מתחת לערימה!');snd(1320,.2,.06)}}
function txt(t,x,y){const d=document.createElement('div');d.className='txt';d.textContent=t;d.style.left=x+'px';d.style.top=y+'px';$('money').append(d);setTimeout(()=>d.remove(),800)}
const topE=$('stack').children[1],put=(x,y)=>topE.style.transform=`translate(${x}px,${y}px) rotate(${x*.12}deg)`;
$('money').addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;P.set(e.pointerId,{x:e.clientX,y:e.clientY,ok:1,low:e.clientY,n:0});try{$('money').setPointerCapture(e.pointerId)}catch(_){}});
$('money').addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;
 if(p.ok){const dx=e.clientX-p.x,dy=Math.min(30,e.clientY-p.y);if(e.clientY>p.y+30){p.y=e.clientY-30}if(dy<-55){p.ok=0;p.n++;p.low=e.clientY;put(0,0);fling(dx,dy)}else put(dx*.8,dy)}
 else{p.low=Math.min(p.low,e.clientY);if(e.clientY>p.low+35){p.ok=1;p.x=e.clientX;p.y=e.clientY}}});
const endP=e=>{const p=P.get(e.pointerId);if(!p)return;P.delete(e.pointerId);put(0,0);if(e.type==='pointerup'&&!p.n&&Math.hypot(e.clientX-p.x,e.clientY-p.y)<12)txt('להחליק למעלה',e.clientX-$('money').getBoundingClientRect().left-55,e.clientY-$('money').getBoundingClientRect().top-40)};
$('money').addEventListener('pointerup',endP);$('money').addEventListener('pointercancel',endP);
$('money').addEventListener('contextmenu',e=>e.preventDefault());
document.addEventListener('keydown',e=>{if(tab==='cash'&&e.key==='ArrowUp'&&$('ov').style.display!=='grid'&&!/INPUT|TEXTAREA/.test(e.target.tagName)){e.preventDefault();fling(0,-40)}});

