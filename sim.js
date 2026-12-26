
const fs=require('fs');const src=fs.readFileSync(__dirname+'/core.js','utf8');
function go(human){eval(src+`;let t=0,next=0;
function play(max){const t0=t;S.q=1;while(t-t0<max){const act=t%60<(human?25:40);
 if(act){S.taps++;earn(tapV(human?1.2:1.5)*(human?1:1.5))}
 if(t%(human?6:2)<.5)for(let i=0;i<NB;i++)A.run(i);
 step(.5);t+=.5;if(t%90<.5&&S.u[0])gogo(1);
 if(S.ex===0||1){const m=(t-t0)/60;if(m>5&&!S.st[0]){gain(0)}if(m>7&&!S.st[1]){gain(1);gain(5)}if(m>11&&!S.st[9]){gain(9);gain(3)}if(m>16&&!S.st[14]){gain(14);gain(13)}for(const x of[0,1,5,9,3,14,13])if(S.st[x]&&!S.as.includes(x))A.put(TEAM[x].f,x);for(const i of[1,3,0,2,4])A.fs(i)}
 if(human&&t<next)continue;let n=0;
 while(n<(human?1:6)){let b=null;const inc=pot()*.7+tapV(1)*.8+1e-9,con=(c,g,f)=>{const w=Math.max(0,c-S.cash)/inc+c/g;if(!b||w<b.w)b={w,c,f}};
  for(let i=0;i<NB;i++){if(i&&!S.u[i-1]&&!S.u[i])break;let k=1;if(human&&S.u[i]&&cost(i,10)<S.cash)k=10;const c=cost(i,k),o=raw(i)/cyc(i);S.u[i]+=k;const g=raw(i)/cyc(i)-o;S.u[i]-=k;con(c,g,()=>{S.q=k;A.biz(i);S.q=1});
   if(S.u[i]&&!S.mg[i])con(mgC(i),raw(i)/cyc(i)*.7,()=>A.mgr(i));if(S.u[i]&&S.up[i]<3)con(upC(i),raw(i)/cyc(i),()=>A.upg(i))}
  if(coinOk())con(COINS[S.coin+1][1],(COINS[S.coin+1][0]-COINS[S.coin][0]+auto()*.012)*1,()=>A.coin());
  EST.forEach((e,k)=>{if(S.e[k].u<10){con(estP(k,S.e[k].u),e.p*.0012*perm(),()=>A.ebuy(k))}});
  if(HOME[S.home+1])con(HOME[S.home+1].c,pot()*.12,()=>A.home());if(CAR[S.car+1])con(CAR[S.car+1].c,pot()*.08,()=>A.car());
  GEAR.forEach((g,i)=>{if(S.gr[i]<3&&g.h<=S.home&&g.e==='inc')con(gearC(i),pot()*g.v,()=>A.gear(i))});
  if(S.run>.35*goal()&&!S.u[LAST]){for(let i=0;i<NB;i++)if(!S.u[i]){b={c:cost(i,1),f:()=>{S.q=1;A.biz(i)}};break}}
  if(b.c<=S.cash){b.f();n++;}else break}
 if(human)next=t+3.5;
 if(exitPts()){console.log(human?'human':'bot','exit',(t/60).toFixed(0),'len',((t-t0)/60).toFixed(1),'pts',exitPts(),'home',S.home,'car',S.car,S.u.join());A.exit();return}}
 console.log(human,'none',S.run.toExponential(1),S.u.join())}
for(let r=0;r<5;r++)play(3*3600);`)}
go(true);go(false);
