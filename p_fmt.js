const $=i=>document.getElementById(i),pick=a=>a[Math.random()*a.length|0];
const UN=['','','מיליון','מיליארד','טריליון','קוודריליון','קווינטיליון','סקסטיליון','ספטיליון'];
function f(x){if(x<0)return 'מינוס '+f(-x);if(x<1000)return (x<100&&x%1>.001?x.toFixed(2):Math.floor(x+.001))+'\u00a0₪';
 if(x<1e6)return Math.floor(x).toLocaleString('en-US')+'\u00a0₪';
 const k=Math.min(8,Math.floor(Math.log10(x)/3)),v=x/1000**k;return (v>=1e4?v.toExponential(2):v.toFixed(v<10?2:v<100?1:0))+'\u00a0'+UN[k]+'\u00a0₪'}
const tm=s=>s>=60?Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0')+' דק׳':Math.ceil(s)+' שנ׳';

