/* ===== צליל ===== */
let ac;function snd(h,d=.06,v=.05){if(!S.snd)return;try{ac=ac||new(window.AudioContext||webkitAudioContext)();const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime;o.frequency.value=h;o.type='triangle';g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(ac.destination);o.start();o.stop(t+d)}catch(e){}}
/* רעש נייר, צלצול מטבע, קופה */
let nb;function paper(v=.09){if(!S.snd)return;try{ac=ac||new(window.AudioContext||webkitAudioContext)();if(!nb){nb=ac.createBuffer(1,ac.sampleRate*.2,ac.sampleRate);const d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*(1-i/d.length)**1.6*(.55+.45*Math.sin(i*.021))}const s=ac.createBufferSource(),q=ac.createBiquadFilter(),g=ac.createGain();s.buffer=nb;s.playbackRate.value=.85+Math.random()*.4;q.type='bandpass';q.frequency.value=2600+Math.random()*1200;q.Q.value=.6;g.gain.value=v;s.connect(q).connect(g).connect(ac.destination);s.start()}catch(e){}}
const tink=c=>{const b=2100+Math.random()*260+c*14;snd(b,.22,.035);snd(b*1.51,.14,.02);setTimeout(()=>snd(b*1.18,.12,.015),55)};
const till=()=>{paper(.05);snd(1568,.12,.04);setTimeout(()=>snd(2093,.3,.04),70)};
const win=()=>[660,880,1175].forEach((h,i)=>setTimeout(()=>snd(h,.18,.06),i*90));
let tt;function toast(t){$('toast').textContent=t;$('toast').style.opacity=1;clearTimeout(tt);tt=setTimeout(()=>$('toast').style.opacity=0,2800)}
window.onAch=a=>{toast(`הישג: ${a[0]}. 3 גוגואים, וכל ההכנסות עלו ב-3%`);win()};
window.onMinus=b=>{toast(`החשבונות הגיעו: ${f(b)}. נכנסת למינוס, וההכנסות יורדות ב-20% עד שתצא`);snd(170,.4,.08)};
window.onCrash=(d,m)=>{if(m.q)toast(`${d.n} התרסק ב-65%. המייסד בחופשה`)};
window.onBill=b=>{if(tab==='cash'){toast(`שילמת חשבונות: ${f(b)}`);snd(260,.12)}};
function dlg(h){$('dlg').innerHTML=h;$('ov').style.display='grid';$('dlg').querySelector('button')?.focus({preventScroll:true})}
const shut=()=>$('ov').style.display='none';

