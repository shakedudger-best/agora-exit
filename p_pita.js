$('pita').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();getPita()});$('pita').onclick=e=>{if(!e.detail)getPita()};
function getPita(){if(!pL)return;pL=0;$('pita').style.display='none';S.pt++;cnt('pt');pT=60+Math.random()*60;win();gogo(1);if(Math.random()<.5){const v=Math.max(2,pot()*30);earn(v);toast((hol()>=0?'פינוק לחג! ':'פיתת זהב! ')+'גוגו ועוד '+f(v))}else{S.bo.unshift({m:4,t:20,b:null});toast((hol()>=0?'פינוק לחג! ':'פיתת זהב! ')+'גוגו, וכל העסקים פי 4 ל-20 שניות')}}

