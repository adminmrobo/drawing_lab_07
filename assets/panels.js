/* 구조 먼저 그리기 연구실 07 · 비지도학습 편 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','실험 그림: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}

function board(el_,items){el_.innerHTML=items.map(function(it){return '<div class="'+(it[2]?'good':'bad')+'"><span>'+it[0]+'</span><b>'+it[1]+'</b></div>';}).join('');}
function say(el_,lines){el_.innerHTML=lines.map(function(l){return '<div class="line"><img src="../assets/chars/'+l[0]+'_'+l[1]+'.webp" alt="" width="48" height="48"><div class="bub"><b>'+l[2]+'</b>'+l[3]+'</div></div>';}).join('');}
function missions(el_,state,touched){el_.querySelectorAll('li').forEach(function(li,i){if(touched&&state[i])li.classList.add('done');});}
var DONE={};
var PC={ink:'#3a3f47',soft:'#9aa5b1',guide:'#e0337f',paper:'#ffffff',hot:'#e8731a',fill:'#dfe6ee'};
function pth(s,d,a){a=a||{};return el('path',{d:d,fill:a.fill||'none',stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function ln(s,x1,y1,x2,y2,a){a=a||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function P2(x,y){return x.toFixed(1)+','+y.toFixed(1);}
function wrapT(t,n){var out=[],cur='';t.split(' ').forEach(function(w){if((cur+' '+w).trim().length>n&&cur){out.push(cur);cur=w;}else cur=(cur?cur+' ':'')+w;});if(cur)out.push(cur);var o2=[];out.forEach(function(l){while(l.length>n+2){o2.push(l.slice(0,n));l=l.slice(n);}o2.push(l);});return o2;}
function wtxt(s,x,y,t,n,lh,a){wrapT(t,n).forEach(function(l,i){ktxt(s,x,y+i*lh,l,a);});}
function pick(h,sel){return ctl(h).querySelector(sel);}
function rv(h,name){var e=pick(h,'[name='+name+']');return e?(e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value)):null;}
function allIn(h,f){ctl(h).querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function bg(s,W,H){el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);}
function seg2(h,cb){var bs=ctl(h).querySelectorAll('button[data-v]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b.dataset.v);});});}
function verdict(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+(ok?'✔ ':'⚠ ')+txt+'</span>';}
function frame(s,x,y,w,h,a){a=a||{};return el('rect',{x:x,y:y,width:w,height:h,fill:a.fill||PC.paper,stroke:a.stroke||PC.ink,'stroke-width':a.w||1.6,rx:a.rx||0},s);}
var CLIPN=0;
function clipTo(s,x,y,w,h){var id='cl'+(++CLIPN)+'_'+Math.floor(Math.random()*1e6);var d=el('defs',{},s);var c=el('clipPath',{id:id},d);el('rect',{x:x,y:y,width:w,height:h},c);return el('g',{'clip-path':'url(#'+id+')'},s);}
function arrow(s,x1,y1,x2,y2,a){a=a||{};var col=a.stroke||PC.ink,w=a.w||2.4,ang=Math.atan2(y2-y1,x2-x1),L=a.head||10;
  if(a.hollow){var nx=-Math.sin(ang)*w*1.6,ny=Math.cos(ang)*w*1.6;var bx=x2-Math.cos(ang)*L,by=y2-Math.sin(ang)*L;
    el('path',{d:'M'+P2(x1+nx,y1+ny)+' L'+P2(bx+nx,by+ny)+' L'+P2(bx+nx*2.6,by+ny*2.6)+' L'+P2(x2,y2)+' L'+P2(bx-nx*2.6,by-ny*2.6)+' L'+P2(bx-nx,by-ny)+' L'+P2(x1-nx,y1-ny)+'Z',fill:'#fff',stroke:col,'stroke-width':1.8,'stroke-linejoin':'round'},s);return;}
  ln(s,x1,y1,x2-Math.cos(ang)*L*0.6,y2-Math.sin(ang)*L*0.6,{stroke:col,w:w,dash:a.dash});
  el('path',{d:'M'+P2(x2,y2)+' L'+P2(x2-Math.cos(ang-0.45)*L,y2-Math.sin(ang-0.45)*L)+' L'+P2(x2-Math.cos(ang+0.45)*L,y2-Math.sin(ang+0.45)*L)+'Z',fill:col},s);}
/* ===================== 07 비지도학습 편 실험 패널 (외부 라이브러리 없음) ===================== */
/* 숫자는 모두 설명용 예시값이며 본문(check_numbers.py)과 같게 둔다. */
var COL={haru:'#e86fa0',sia:'#2b2f3a',moa:'#c9a77a',noeul:'#d4702a',staff:'#9aa5b1'};
var NAME={haru:'하루',sia:'시아',moa:'모아',noeul:'노을'};
/* 특징: x = 머리색 밝기(0 검정 ~ 1 은빛), y = 머리 실루엣 크기(0 작음 ~ 1 큼) */
var FEAT={haru:[0.55,0.7],sia:[0.08,0.3],moa:[0.8,0.55]};
function dist(a,b){return Math.sqrt((a[0]-b[0])*(a[0]-b[0])+(a[1]-b[1])*(a[1]-b[1]));}
function lab(s,x,y,t,o){o=o||{};ktxt(s,x,y,t,{size:o.size||13,anchor:o.anchor||'middle',fill:o.fill||C.ink,weight:o.weight||'bold'});}
function axes(s,x0,y0,w,h,xl,yl,keep){if(!keep)el('rect',{x:x0,y:y0,width:w,height:h,fill:'#fff'},s);el('rect',{x:x0,y:y0,width:w,height:h,fill:'none',stroke:'#d5dbe2'},s);for(var i=1;i<4;i++){ln(s,x0+w*i/4,y0,x0+w*i/4,y0+h,{stroke:'#eef1f4',w:1});ln(s,x0,y0+h*i/4,x0+w,y0+h*i/4,{stroke:'#eef1f4',w:1});}
  ktxt(s,x0+w/2,y0+h+30,xl,{size:12,anchor:'middle'});var t=ktxt(s,x0-30,y0+h/2,yl,{size:12,anchor:'middle'});t.setAttribute('transform','rotate(-90 '+(x0-30)+' '+(y0+h/2)+')');
  [0,0.5,1].forEach(function(v){ktxt(s,x0+w*v,y0+h+15,f2(v,1),{size:11,anchor:'middle'});ktxt(s,x0-6,y0+h-h*v+4,f2(v,1),{size:11,anchor:'end'});});}
function mapXY(x0,y0,w,h){return function(p){return [x0+p[0]*w,y0+h-p[1]*h];};}

/* ---------- 목차: 일곱 짝 지도 ---------- */
P.p0_pairs=function(h){var c=ctl(h);var PAIRS=[['군집화','인물 구별','1부'],['오토인코더','구조 먼저 그리기','2부'],['차원 축소','외형 고정값','3부'],['잠재 공간 보간','베리에이션 시트','4부'],['연관 규칙','의상·소품 설계','5부'],['이상치 탐지','컷 일관성 점검','6부'],['밀도 추정','새 인물(일일 알바)','7부']];var cur=0;
  c.innerHTML=PAIRS.map(function(p,i){return '<button type="button" data-i="'+i+'"'+(i===0?' class="on"':'')+'>'+p[2]+'</button>';}).join('');
  c.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){c.querySelectorAll('button').forEach(function(x){x.classList.remove('on');});b.classList.add('on');cur=+b.dataset.i;draw();});});
  function draw(){var s=svgOf(h,720,300,'비지도학습 원리와 캐릭터 제작 방법의 일곱 짝');bg(s,720,300);
    PAIRS.forEach(function(p,i){var y=26+i*38,on=i===cur;el('rect',{x:20,y:y-18,width:250,height:28,rx:14,fill:on?C.navy:'#fff',stroke:C.navy},s);lab(s,145,y+1,p[0],{size:13,fill:on?'#fff':C.navy});
      el('rect',{x:450,y:y-18,width:250,height:28,rx:14,fill:on?C.orange:'#fff',stroke:C.orange},s);lab(s,575,y+1,p[1],{size:13,fill:on?'#fff':C.orange});
      ln(s,272,y-4,448,y-4,{stroke:on?C.ink:'#d5dbe2',w:on?2.4:1,dash:on?null:'4 4'});if(on)lab(s,360,y-10,p[2],{size:12,fill:C.muted});});
    out(h).innerHTML='<b>'+PAIRS[cur][2]+'</b> — 왼쪽은 라벨 없이 데이터의 구조를 찾는 원리(<b>'+PAIRS[cur][0]+'</b>), 오른쪽은 그 원리를 옮긴 캐릭터 만드는 방법(<b>'+PAIRS[cur][1]+'</b>)입니다.';}
  draw();};

/* ---------- 1부 1단계: 거리 ---------- */
P.p1_dist=function(h){function draw(){var wig=rv(h,'wig'),wv=rv(h,'wv');var F={};['haru','sia','moa'].forEach(function(k){F[k]=[wig?wv:FEAT[k][0],FEAT[k][1]];});
    var s=svgOf(h,640,330,'두 특징으로 놓은 세 사람과 서로의 거리');bg(s,640,330);var m=mapXY(70,20,260,260);axes(s,70,20,260,260,'머리색 밝기','머리 실루엣 크기');
    var pairs=[['haru','sia'],['haru','moa'],['sia','moa']];pairs.forEach(function(p){var a=m(F[p[0]]),b=m(F[p[1]]);ln(s,a[0],a[1],b[0],b[1],{stroke:'#c9d2dc',w:1.5,dash:'5 4'});});
    Object.keys(F).forEach(function(k){var p=m(F[k]);el('circle',{cx:p[0],cy:p[1],r:11,fill:COL[k],stroke:'#fff','stroke-width':2},s);lab(s,p[0],p[1]-16,NAME[k],{size:12});});
    var mn=9,mp=null;pairs.forEach(function(p,i){var d=dist(F[p[0]],F[p[1]]);if(d<mn){mn=d;mp=p;}var y=60+i*52;el('rect',{x:370,y:y-22,width:240,height:40,rx:8,fill:d<0.2?'#fdecea':'#f2f6fa',stroke:d<0.2?C.red:'#d5dbe2'},s);
      ktxt(s,384,y+3,NAME[p[0]]+' ↔ '+NAME[p[1]],{size:13,fill:C.ink});ktxt(s,598,y+3,f2(d,2),{size:15,anchor:'end',fill:d<0.2?C.red:C.navy,weight:'bold'});});
    ktxt(s,370,250,'0.2보다 가까우면 헷갈림(예시 기준)',{size:12});
    out(h).innerHTML='가장 가까운 두 사람: <b>'+NAME[mp[0]]+'·'+NAME[mp[1]]+'</b> 거리 '+f2(mn,2)+' — '+verdict(mn>=0.2,mn>=0.2?'세 사람이 떨어져 있어 구별된다':'너무 가까워 같은 무리로 보인다')+(wig?' · 셋 모두 머리색 밝기를 '+f2(wv,2)+'로 맞췄습니다.':'');}
  allIn(h,draw);draw();};

/* ---------- 1부 2단계: k-평균 ---------- */
var KM_PTS=[[0.10,0.25],[0.18,0.35],[0.12,0.38],[0.22,0.28],[0.15,0.20],[0.08,0.33],[0.50,0.70],[0.60,0.78],[0.55,0.82],[0.48,0.76],[0.62,0.70],[0.57,0.66],[0.78,0.40],[0.86,0.48],[0.80,0.52],[0.90,0.42],[0.84,0.36],[0.76,0.46]];
var KM_COL=['#2458d6','#e8731a','#13733a','#6b4fb0'];
function assign(pts,cs){return pts.map(function(p){var b=0,bd=9;cs.forEach(function(c,i){var d=dist(p,c);if(d<bd){bd=d;b=i;}});return b;});}
function inertia(pts,cs,a){return pts.reduce(function(s,p,i){var d=dist(p,cs[a[i]]);return s+d*d;},0);}
function means(pts,a,k,old){var cs=[];for(var i=0;i<k;i++){var sx=0,sy=0,n=0;pts.forEach(function(p,j){if(a[j]===i){sx+=p[0];sy+=p[1];n++;}});cs.push(n?[sx/n,sy/n]:old[i]);}return cs;}
var KM_START={good:[[0.30,0.10],[0.45,0.90],[0.95,0.30],[0.60,0.40]],bad:[[0.35,0.15],[0.40,0.30],[0.45,0.45],[0.30,0.60]]};
P.p1_kmeans=function(h){var k=3,cs,it,a;
  function reset(){k=+rv(h,'k');cs=KM_START[rv(h,'st')].slice(0,k).map(function(c){return c.slice();});it=0;a=assign(KM_PTS,cs);draw();}
  function step(){cs=means(KM_PTS,a,k,cs);a=assign(KM_PTS,cs);it++;draw();}
  function draw(){var s=svgOf(h,620,330,'k-평균 — 중심을 옮기며 무리를 나누기');bg(s,620,330);var m=mapXY(70,20,260,260);axes(s,70,20,260,260,'머리색 밝기','머리 실루엣 크기');
    KM_PTS.forEach(function(p,i){var q=m(p);ln(s,q[0],q[1],m(cs[a[i]])[0],m(cs[a[i]])[1],{stroke:KM_COL[a[i]],w:1,op:0.35});el('circle',{cx:q[0],cy:q[1],r:6,fill:KM_COL[a[i]]},s);});
    cs.forEach(function(c,i){var q=m(c);el('rect',{x:q[0]-8,y:q[1]-8,width:16,height:16,fill:'#fff',stroke:KM_COL[i],'stroke-width':3,transform:'rotate(45 '+q[0]+' '+q[1]+')'},s);});
    var J=inertia(KM_PTS,cs,a);var nxt=means(KM_PTS,a,k,cs);var moved=cs.some(function(c,i){return dist(c,nxt[i])>1e-6;});
    lab(s,470,50,'반복 '+it+'번',{size:16});lab(s,470,90,'무리 안 거리 합',{size:13,fill:C.muted});lab(s,470,118,f2(J,3),{size:22,fill:C.navy});
    for(var i=0;i<k;i++){var n=a.filter(function(x){return x===i;}).length;el('rect',{x:400,y:150+i*30,width:140,height:22,rx:6,fill:'#fff',stroke:KM_COL[i]},s);ktxt(s,410,166+i*30,'무리 '+(i+1)+': '+n+'장',{size:12.5,fill:KM_COL[i],weight:'bold'});}
    out(h).innerHTML=(moved?'"한 걸음"을 누르면 ① 각 점이 가장 가까운 중심으로 가고 ② 중심이 무리의 평균으로 옮겨 갑니다.':verdict(true,'중심이 더 움직이지 않습니다 — 반복 '+it+'번에서 멈췄습니다.'))+' 무리 안 거리 합 = 각 점과 제 중심 사이 거리의 제곱을 모두 더한 값 = <b>'+f2(J,3)+'</b>';}
  ctl(h).querySelector('[name=k]').addEventListener('change',reset);ctl(h).querySelector('[name=st]').addEventListener('change',reset);ctl(h).querySelector('[data-a=step]').addEventListener('click',step);ctl(h).querySelector('[data-a=reset]').addEventListener('click',reset);reset();};

/* ---------- 1부 3단계: 실루엣 겹침 ---------- */
var SIL={haru:{hair:[50,80,37,52],buns:[[30,18,13],[70,18,13]]},sia:{hair:[50,92,27,66]},moa:{hair:[50,76,44,48],band:[50,26,32,7],ribbon:[88,42,10]}};
function inSil(k,x,y,o){var S=SIL[k];function E(e){var dx=(x-e[0])/e[2],dy=(y-e[1])/e[3];return dx*dx+dy*dy<=1;}function Cc(c){return (x-c[0])*(x-c[0])+(y-c[1])*(y-c[1])<=c[2]*c[2];}
  if(Cc([50,50,28]))return true;if(y>118&&E([50,140,42,22]))return true;var hair=o.same?SIL.sia.hair:S.hair;if(E(hair)&&y>22)return true;
  if(!o.plain){if(S.buns&&S.buns.some(Cc))return true;if(S.band&&E(S.band))return true;if(S.ribbon&&Cc(S.ribbon))return true;}return false;}
function silIoU(a,b,o){var i=0,u=0;for(var x=0;x<100;x+=2)for(var y=0;y<160;y+=2){var p=inSil(a,x,y,o),q=inSil(b,x,y,o);if(p&&q)i++;if(p||q)u++;}return i/u;}
P.p1_sil=function(h){function draw(){var o={plain:rv(h,'plain'),same:rv(h,'same')};var s=svgOf(h,640,300,'세 사람의 실루엣과 겹침 비율');bg(s,640,300);
    ['haru','sia','moa'].forEach(function(k,i){var g=el('g',{transform:'translate('+(30+i*120)+',40)'},s);for(var x=0;x<100;x+=2)for(var y=0;y<160;y+=2)if(inSil(k,x,y,o))el('rect',{x:x,y:y,width:2,height:2,fill:'#2b2f3a'},g);lab(s,80+i*120,226,NAME[k]);});
    var P3=[['haru','sia'],['haru','moa'],['sia','moa']],mx=0;P3.forEach(function(p,i){var v=silIoU(p[0],p[1],o);mx=Math.max(mx,v);var y=70+i*50;el('rect',{x:410,y:y-20,width:200,height:36,rx:8,fill:v>0.85?'#fdecea':'#f2f6fa',stroke:v>0.85?C.red:'#d5dbe2'},s);ktxt(s,422,y+3,NAME[p[0]]+' ↔ '+NAME[p[1]],{size:13,fill:C.ink});ktxt(s,598,y+3,f2(v*100,0)+'%',{size:15,anchor:'end',fill:v>0.85?C.red:C.navy,weight:'bold'});});
    ktxt(s,410,240,'겹침 비율 = 겹친 넓이 ÷ 합친 넓이',{size:12});
    out(h).innerHTML='가장 많이 겹친 두 실루엣: <b>'+f2(mx*100,0)+'%</b> — '+verdict(mx<=0.85,mx<=0.85?'검게 칠해도 누가 누구인지 갈린다':'실루엣만으로는 거의 같은 사람이다');}
  allIn(h,draw);draw();};

/* ---------- 1부 4단계: 대표색 ---------- */
function hueD(a,b){var d=Math.abs(a-b)%360;return Math.min(d,360-d);}
P.p1_hue=function(h){function draw(){var H={haru:rv(h,'hh'),sia:rv(h,'hs'),moa:rv(h,'hm')};var s=svgOf(h,640,300,'색상환 위 세 사람의 대표색');bg(s,640,300);var cx=150,cy=150,r=110;
    for(var a=0;a<360;a+=6){var a1=rad(a-90),a2=rad(a+6-90);el('path',{d:'M'+P2(cx+Math.cos(a1)*r,cy+Math.sin(a1)*r)+' A'+r+' '+r+' 0 0 1 '+P2(cx+Math.cos(a2)*r,cy+Math.sin(a2)*r)+' L'+P2(cx+Math.cos(a2)*(r-22),cy+Math.sin(a2)*(r-22))+' A'+(r-22)+' '+(r-22)+' 0 0 0 '+P2(cx+Math.cos(a1)*(r-22),cy+Math.sin(a1)*(r-22))+'Z',fill:'hsl('+a+',70%,60%)'},s);}
    Object.keys(H).forEach(function(k){var a=rad(H[k]-90);ln(s,cx,cy,cx+Math.cos(a)*(r-26),cy+Math.sin(a)*(r-26),{stroke:'#3a3f47',w:2});el('circle',{cx:cx+Math.cos(a)*(r-11),cy:cy+Math.sin(a)*(r-11),r:10,fill:'hsl('+H[k]+',70%,55%)',stroke:'#fff','stroke-width':3},s);lab(s,cx+Math.cos(a)*(r+20),cy+Math.sin(a)*(r+20)+4,NAME[k],{size:12});});
    var P3=[['haru','sia'],['haru','moa'],['sia','moa']],mn=999;P3.forEach(function(p,i){var d=hueD(H[p[0]],H[p[1]]);mn=Math.min(mn,d);var y=70+i*50;el('rect',{x:350,y:y-20,width:260,height:36,rx:8,fill:d<60?'#fdecea':'#f2f6fa',stroke:d<60?C.red:'#d5dbe2'},s);ktxt(s,362,y+3,NAME[p[0]]+' ↔ '+NAME[p[1]],{size:13,fill:C.ink});ktxt(s,598,y+3,f2(d,0)+'°',{size:15,anchor:'end',fill:d<60?C.red:C.navy,weight:'bold'});});
    ktxt(s,350,240,'색 차이 = 두 각도 차이와 360°에서 뺀 값 중 작은 쪽',{size:12});
    out(h).innerHTML='가장 가까운 두 대표색의 차이: <b>'+f2(mn,0)+'°</b> — '+verdict(mn>=60,mn>=60?'60° 이상: 멀리서도 세 무리로 갈린다':'60° 미만: 두 사람이 한 무리로 보이기 쉽다');}
  allIn(h,draw);draw();};

/* ---------- 2부: 외곽선 압축 ---------- */
var OUTL=(function(){var n=72,pts=[];for(var i=0;i<n;i++){var t=i/n*Math.PI*2,a=t-Math.PI/2;var r=1+0.42*Math.exp(-Math.pow((t-5.65)/0.22,2))+0.42*Math.exp(-Math.pow((t-0.63)/0.22,2))+0.18*Math.exp(-Math.pow((t-Math.PI)/0.9,2))-0.1*Math.exp(-Math.pow((t-0)/0.12,2));pts.push([Math.cos(a)*r,Math.sin(a)*r*1.08]);}return pts;})();
function segD(p,a,b){var dx=b[0]-a[0],dy=b[1]-a[1],L=dx*dx+dy*dy,t=L?((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L:0;t=clamp(t,0,1);var x=a[0]+t*dx,y=a[1]+t*dy;return Math.sqrt((p[0]-x)*(p[0]-x)+(p[1]-y)*(p[1]-y));}
function polyErr(idx){var poly=idx.map(function(i){return OUTL[i];});var e=0;OUTL.forEach(function(p){var m=9;for(var i=0;i<poly.length;i++){m=Math.min(m,segD(p,poly[i],poly[(i+1)%poly.length]));}e+=m;});return e/OUTL.length;}
function keepUniform(n){var r=[];for(var i=0;i<n;i++)r.push(Math.round(i*OUTL.length/n)%OUTL.length);return r.filter(function(v,i,a){return a.indexOf(v)===i;}).sort(function(a,b){return a-b;});}
function keepSmart(n){var keep=[0,18,36,54];while(keep.length<n){var best=-1,bd=-1;for(var j=0;j<keep.length;j++){var a=keep[j],b=keep[(j+1)%keep.length];var end=b>a?b:b+OUTL.length;for(var q=a+1;q<end;q++){var qi=q%OUTL.length;var d=segD(OUTL[qi],OUTL[a],OUTL[b]);if(d>bd){bd=d;best=qi;}}}if(best<0)break;keep.push(best);keep.sort(function(x,y){return x-y;});}return keep;}
function drawOutline(s,cx,cy,sc,idx,col,title){el('path',{d:'M'+OUTL.map(function(p){return P2(cx+p[0]*sc,cy+p[1]*sc);}).join(' L')+'Z',fill:'#fde7f0',stroke:'#e8a8c4','stroke-width':1.5},s);
  if(idx){el('path',{d:'M'+idx.map(function(i){return P2(cx+OUTL[i][0]*sc,cy+OUTL[i][1]*sc);}).join(' L')+'Z',fill:'none',stroke:col,'stroke-width':2.4},s);idx.forEach(function(i){el('circle',{cx:cx+OUTL[i][0]*sc,cy:cy+OUTL[i][1]*sc,r:3.5,fill:col},s);});}
  if(title)lab(s,cx,cy+sc*1.5+6,title,{size:13});}
P.p2_encode=function(h){function draw(){var n=rv(h,'n');var idx=keepUniform(n),e=polyErr(idx);var s=svgOf(h,620,300,'외곽선 점 72개 가운데 몇 개만 남기기');bg(s,620,300);
    drawOutline(s,140,140,80,null,null,'원래 외곽선 (점 72개)');drawOutline(s,420,140,80,idx,C.navy,'남긴 점 '+idx.length+'개로 다시 이은 선');
    out(h).innerHTML='압축률 = 남긴 점 ÷ 원래 점 = '+idx.length+' ÷ 72 = <b>'+f2(idx.length/72,2)+'</b> · 복원 오차(원래 선과 다시 이은 선 사이 평균 거리, 반지름 1 기준) = <b>'+f2(e,3)+'</b> — '+verdict(e<=0.03,e<=0.03?'번 두 개까지 살아 있다':'번이나 앞머리 모양이 뭉개진다');}
  allIn(h,draw);draw();};
P.p2_smart=function(h){function draw(){var n=rv(h,'n');var u=keepUniform(n),m=keepSmart(n),eu=polyErr(u),em=polyErr(m);var s=svgOf(h,620,300,'같은 점 개수, 고르게 남기기와 중요한 점 먼저 남기기');bg(s,620,300);
    drawOutline(s,140,140,80,u,C.blue,'고르게 남기기 · 오차 '+f2(eu,3));drawOutline(s,420,140,80,m,C.orange,'튀어나온 곳 먼저 · 오차 '+f2(em,3));
    out(h).innerHTML='점 '+n+'개로 같은데 오차는 고르게 '+f2(eu,3)+', 중요한 점 먼저 '+f2(em,3)+'. '+(em<eu?verdict(true,'좁은 통로(병목)일수록 무엇을 남기느냐가 결과를 가른다'):'점이 넉넉하면 두 방법의 차이가 줄어든다');}
  allIn(h,draw);draw();};

/* ---------- 2부 3단계: 골격에서 그림으로 ---------- */
P.p2_decode=function(h){function draw(){var la=rv(h,'la'),ra=rv(h,'ra'),lean=rv(h,'lean'),leg=rv(h,'leg');var s=svgOf(h,640,330,'골격 점 13개에서 몸을 되살리기');bg(s,640,330);
    function pose(cx){var hip=[cx+lean*0.5,230],neck=[cx+lean,120],head=[neck[0]+lean*0.2,86];var sh=[[neck[0]-34,130],[neck[0]+34,130]];
      var el1=[sh[0][0]-Math.cos(rad(la))*48,sh[0][1]+Math.sin(rad(la))*48],el2=[sh[1][0]+Math.cos(rad(ra))*48,sh[1][1]+Math.sin(rad(ra))*48];
      var w1=[el1[0]-Math.cos(rad(la+20))*44,el1[1]+Math.sin(rad(la+20))*44],w2=[el2[0]+Math.cos(rad(ra+20))*44,el2[1]+Math.sin(rad(ra+20))*44];
      var hp=[[hip[0]-20,hip[1]],[hip[0]+20,hip[1]]],kn=[[hp[0][0]-leg,hip[1]+45],[hp[1][0]+leg,hip[1]+45]],ft=[[kn[0][0]-leg*0.4,hip[1]+90],[kn[1][0]+leg*0.4,hip[1]+90]];
      return {head:head,neck:neck,sh:sh,el:[el1,el2],wr:[w1,w2],hp:hp,kn:kn,ft:ft};}
    var A=pose(170),Bp=pose(470);el('rect',{x:20,y:20,width:300,height:290,rx:10,fill:'#111'},s);
    var bones=function(p){return [[p.neck,p.head],[p.sh[0],p.sh[1]],[p.sh[0],p.el[0]],[p.el[0],p.wr[0]],[p.sh[1],p.el[1]],[p.el[1],p.wr[1]],[p.neck,[(p.hp[0][0]+p.hp[1][0])/2,p.hp[0][1]]],[p.hp[0],p.hp[1]],[p.hp[0],p.kn[0]],[p.kn[0],p.ft[0]],[p.hp[1],p.kn[1]],[p.kn[1],p.ft[1]]];};
    var bc=['#ff3355','#ffaa00','#ffee00','#88ff00','#00ffaa','#00ccff','#3366ff','#aa33ff','#ff33cc','#ff6600','#33ffcc','#ccff33'];
    bones(A).forEach(function(b,i){ln(s,b[0][0],b[0][1],b[1][0],b[1][1],{stroke:bc[i],w:4});});
    [A.head,A.neck,A.sh[0],A.sh[1],A.el[0],A.el[1],A.wr[0],A.wr[1],A.hp[0],A.hp[1],A.kn[0],A.kn[1],A.ft[0]].forEach(function(p){el('circle',{cx:p[0],cy:p[1],r:4,fill:'#fff'},s);});
    lab(s,170,300,'골격 13점 (숫자 26개)',{fill:'#fff',size:12});
    bones(Bp).slice(2).forEach(function(b){ln(s,b[0][0],b[0][1],b[1][0],b[1][1],{stroke:'#f3dcd0',w:16});});
    el('path',{d:'M'+P2(Bp.sh[0][0],Bp.sh[0][1])+' L'+P2(Bp.sh[1][0],Bp.sh[1][1])+' L'+P2(Bp.hp[1][0]+14,Bp.hp[1][1]+10)+' L'+P2(Bp.hp[0][0]-14,Bp.hp[0][1]+10)+'Z',fill:'#b9a6e0',stroke:'#7d68b8'},s);
    el('path',{d:'M'+P2(Bp.sh[0][0]-6,Bp.sh[0][1])+' L'+P2(Bp.hp[0][0]-26,Bp.hp[0][1]+40)+' L'+P2(Bp.hp[0][0]-4,Bp.hp[0][1]+40)+'Z',fill:'#fff',stroke:'#c9d2dc'},s);
    el('path',{d:'M'+P2(Bp.sh[1][0]+6,Bp.sh[1][1])+' L'+P2(Bp.hp[1][0]+26,Bp.hp[1][1]+40)+' L'+P2(Bp.hp[1][0]+4,Bp.hp[1][1]+40)+'Z',fill:'#fff',stroke:'#c9d2dc'},s);
    var hx=Bp.head[0],hy=Bp.head[1];el('path',{d:'M'+P2(hx-30,hy-4)+' Q'+P2(hx,hy-46)+' '+P2(hx+30,hy-4)+' L'+P2(hx+32,hy+52)+' L'+P2(hx-32,hy+52)+'Z',fill:'#e86fa0'},s);
    el('circle',{cx:hx-15,cy:hy-30,r:9,fill:'#e86fa0'},s);el('circle',{cx:hx+15,cy:hy-30,r:9,fill:'#e86fa0'},s);el('circle',{cx:hx,cy:hy+2,r:23,fill:'#f7e2d6'},s);
    el('path',{d:'M'+P2(hx-24,hy-4)+' Q'+P2(hx,hy-34)+' '+P2(hx+24,hy-4)+' Q'+P2(hx,hy-16)+' '+P2(hx-24,hy-4)+'Z',fill:'#e86fa0'},s);el('rect',{x:hx-3,y:hy-22,width:6,height:14,fill:'#2b3a7a'},s);
    pth(s,'M'+P2(hx-5,hy+13)+' Q'+P2(hx,hy+16)+' '+P2(hx+5,hy+13),{stroke:'#8a3442',w:1.6});
    el('circle',{cx:hx-8,cy:hy+3,r:3,fill:'#2458d6'},s);el('circle',{cx:hx+8,cy:hy+3,r:3,fill:'#2458d6'},s);
    lab(s,470,312,'되살린 그림 (하루의 고정값을 입힘)',{size:12});
    out(h).innerHTML='골격 13점 × 좌표 2개 = <b>숫자 26개</b>. 512×512 컬러 그림의 숫자 786,432개와 비교하면 약 <b>3만 분의 1</b>로 줄인 정보로 자세를 되살립니다. 팔·몸통·다리를 움직여 보세요.';}
  allIn(h,draw);draw();};

/* ---------- 2부 4단계: 복원 오차 지도 ---------- */
function inPoly(x,y,poly){var c=false;for(var i=0,j=poly.length-1;i<poly.length;j=i++){var a=poly[i],b=poly[j];if(((a[1]>y)!==(b[1]>y))&&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]))c=!c;}return c;}
function errGrid(idx){var poly=idx.map(function(i){return OUTL[i];});var G=[],d=0,o=0;for(var gy=0;gy<30;gy++)for(var gx=0;gx<30;gx++){var x=-1.6+gx*3.2/30+0.05,y=-1.7+gy*3.4/30+0.05;var a=inPoly(x,y,OUTL),b=inPoly(x,y,poly);if(a)o++;if(a!==b)d++;G.push([gx,gy,a,b]);}return {G:G,rate:d/o};}
P.p2_error=function(h){function draw(){var n=rv(h,'n');var R=errGrid(keepUniform(n));var s=svgOf(h,620,320,'원래 실루엣과 되살린 실루엣이 다른 곳을 붉게 칠한 지도');bg(s,620,320);var c=9;
    R.G.forEach(function(g){var f=g[2]&&g[3]?'#cfd8e3':(g[2]!==g[3]?'#e8731a':'#fff');el('rect',{x:60+g[0]*c,y:20+g[1]*c,width:c-0.5,height:c-0.5,fill:f},s);});
    el('rect',{x:400,y:60,width:16,height:16,fill:'#cfd8e3'},s);ktxt(s,424,73,'둘 다 칠해진 곳',{size:12.5});el('rect',{x:400,y:92,width:16,height:16,fill:'#e8731a'},s);ktxt(s,424,105,'한쪽만 칠해진 곳 = 오차',{size:12.5});
    lab(s,480,170,'오차 비율',{size:13,fill:C.muted});lab(s,480,200,f2(R.rate*100,1)+'%',{size:24,fill:C.navy});
    out(h).innerHTML='오차 비율 = 한쪽만 칠해진 곳 ÷ 원래 칠해진 곳 = <b>'+f2(R.rate*100,1)+'%</b> · 남긴 점 '+n+'개. 붉은 곳이 번과 앞머리처럼 튀어나온 곳에 몰리는지 보세요.';}
  allIn(h,draw);draw();};

/* ---------- 3부 1단계: 특징 고르기 ---------- */
var F8=['머리색','머리 길이','머리 장식','눈 색','겉옷 색','신발','배경 밝기','자세'];
var BASE={haru:[0.6,0.9,0.9,0.7,0.6,0.5,0.5,0.5],sia:[0.05,0.9,0.0,0.4,0.15,0.5,0.5,0.5],moa:[0.75,0.8,0.5,0.85,0.7,0.5,0.5,0.5]};
function scenes(){var r=rng(7),D=[];['haru','sia','moa'].forEach(function(k){for(var i=0;i<4;i++){var v=BASE[k].map(function(b,j){return j<4?b+(r()-0.5)*0.08:r();});D.push([k,v]);}});return D;}
var SCN=scenes();
function acc(keep){if(!keep.length)return 1/3;var ok=0;SCN.forEach(function(d){var best='',bd=9;Object.keys(BASE).forEach(function(k){var s=0;keep.forEach(function(j){s+=Math.pow(d[1][j]-BASE[k][j],2);});if(s<bd){bd=s;best=k;}});if(best===d[0])ok++;});return ok/SCN.length;}
P.p3_feat=function(h){function draw(){var keep=[];F8.forEach(function(f,j){if(rv(h,'f'+j))keep.push(j);});var a=acc(keep);var s=svgOf(h,620,240,'고른 특징만으로 장면 12장의 인물 맞히기');bg(s,620,240);
    SCN.forEach(function(d,i){var x=30+(i%6)*95,y=30+Math.floor(i/6)*90;var best='',bd=9;Object.keys(BASE).forEach(function(k){var t=0;keep.forEach(function(j){t+=Math.pow(d[1][j]-BASE[k][j],2);});if(t<bd){bd=t;best=k;}});var ok=keep.length&&best===d[0];
      el('rect',{x:x,y:y,width:80,height:70,rx:8,fill:'#fff',stroke:ok?C.green:C.red,'stroke-width':2},s);el('circle',{cx:x+40,cy:y+28,r:16,fill:COL[d[0]]},s);ktxt(s,x+40,y+62,keep.length?(ok?'맞힘':NAME[best]+'?'):'?',{size:12,anchor:'middle',fill:ok?C.green:C.red,weight:'bold'});});
    out(h).innerHTML='고른 특징 '+keep.length+'개: '+(keep.map(function(j){return F8[j];}).join(', ')||'없음')+' · 맞힌 비율 <b>'+f2(a*100,0)+'%</b> — '+verdict(a>=0.99,a>=0.99?'장면이 바뀌어도 누구인지 맞힌다':'장면마다 바뀌는 특징에 흔들린다');}
  allIn(h,draw);draw();};

/* ---------- 3부 2단계: 주성분 ---------- */
var PCA_PTS=(function(){var r=rng(11),p=[];for(var i=0;i<30;i++){var u=(r()+r()+r()-1.5)*1.6,v=(r()+r()+r()-1.5)*0.5,a=rad(30);p.push([u*Math.cos(a)-v*Math.sin(a),u*Math.sin(a)+v*Math.cos(a)]);}return p;})();
function projVar(ang){var a=rad(ang),c=Math.cos(a),s_=Math.sin(a);var pr=PCA_PTS.map(function(p){return p[0]*c+p[1]*s_;});var m=pr.reduce(function(x,y){return x+y;},0)/pr.length;return pr.reduce(function(x,y){return x+(y-m)*(y-m);},0)/pr.length;}
function bestAng(){var b=0,bv=-1;for(var a=0;a<180;a++){var v=projVar(a);if(v>bv){bv=v;b=a;}}return [b,bv];}
P.p3_pca=function(h){var BA=bestAng();function draw(){var ang=rv(h,'ang');var s=svgOf(h,620,320,'점구름 위에 축을 돌려 퍼짐이 가장 큰 방향 찾기');bg(s,620,320);var cx=170,cy=160,k=55;
    el('rect',{x:20,y:20,width:300,height:280,fill:'#fff',stroke:'#d5dbe2'},s);var a=rad(ang);ln(s,cx-Math.cos(a)*140,cy+Math.sin(a)*140,cx+Math.cos(a)*140,cy-Math.sin(a)*140,{stroke:C.orange,w:2.4});
    PCA_PTS.forEach(function(p){var x=cx+p[0]*k,y=cy-p[1]*k;var t=p[0]*Math.cos(a)+p[1]*Math.sin(a);var px=cx+t*Math.cos(a)*k,py=cy-t*Math.sin(a)*k;ln(s,x,y,px,py,{stroke:'#c9d2dc',w:1});el('circle',{cx:x,cy:y,r:4,fill:C.navy},s);el('circle',{cx:px,cy:py,r:2.5,fill:C.orange},s);});
    var v=projVar(ang);lab(s,470,60,'이 축 위의 퍼짐(분산)',{size:13,fill:C.muted});lab(s,470,92,f2(v,2),{size:24,fill:C.navy});
    var bw=200;el('rect',{x:370,y:120,width:bw,height:14,fill:'#eef1f4'},s);el('rect',{x:370,y:120,width:bw*v/BA[1],height:14,fill:C.orange},s);ktxt(s,370,154,'가장 큰 퍼짐 '+f2(BA[1],2)+' (축 '+BA[0]+'°)에 대한 비율',{size:12});
    out(h).innerHTML='축 '+ang+'°에서 분산 '+f2(v,2)+' / 최대 '+f2(BA[1],2)+' — '+verdict(Math.abs(ang-BA[0])<=5||Math.abs(ang-BA[0])>=175,Math.abs(ang-BA[0])<=5||Math.abs(ang-BA[0])>=175?'제1 주성분: 점들이 가장 길게 퍼진 방향':'축을 더 돌려 퍼짐이 가장 커지는 곳을 찾아보세요');}
  allIn(h,draw);draw();};

/* ---------- 3부 3단계: 고정값 셋 고르기 ---------- */
var CANDS={sia:[['긴 생머리','shape',false,true],['흑발','color',true,true],['머리 장식 없음','acc',true,true],['회색 눈','color',true,true],['메이드복','outfit',true,false],['은색 작은 귀걸이','acc',true,true],['큰 회색 리본(옷깃)','outfit',true,false],['20대 성인 키','shape',false,true]],
 haru:[['번 정확히 두 개','shape',true,true],['앞머리 가운데 남색 줄','acc',true,true],['분홍 긴 머리','color',true,true],['파란 큰 눈','color',false,true],['라벤더 후드','outfit',true,false],['랩코트','outfit',false,false],['작은 삐침 머리','shape',true,true],['20대 성인 키','shape',false,true]],
 moa:[['흰 프릴 머리띠 하나','acc',true,true],['왼쪽 귀 위 흰 리본','acc',true,true],['회갈색 웨이브','color',true,true],['호박색 눈','color',true,true],['카디건','outfit',true,false],['체크 나비넥타이','outfit',true,false],['긴 머리','shape',false,true],['20대 성인 키','shape',false,true]]};
function fixScore(who,sel){var C3=CANDS[who];var uniq=sel.filter(function(i){return C3[i][2];}).length,stab=sel.filter(function(i){return C3[i][3];}).length,ax={};sel.forEach(function(i){ax[C3[i][1]]=1;});return {uniq:uniq,stab:stab,axes:Object.keys(ax).length,good:sel.length===3&&uniq===3&&stab===3};}
P.p3_fixed=function(h){function draw(){var who=rv(h,'who');var boxes=ctl(h).querySelectorAll('input[type=checkbox]');boxes.forEach(function(b,i){b.parentNode.lastChild.textContent=' '+CANDS[who][i][0];});
    var sel=[];boxes.forEach(function(b,i){if(b.checked)sel.push(i);});var R=fixScore(who,sel);var s=svgOf(h,620,200,'고른 고정값의 점수');bg(s,620,200);
    [['고른 개수',sel.length+' / 3',sel.length===3],['다른 두 사람과 다른가',R.uniq+' / '+sel.length,R.uniq===sel.length&&sel.length>0],['장면이 바뀌어도 남는가',R.stab+' / '+sel.length,R.stab===sel.length&&sel.length>0],['서로 다른 축(모양·색·장식)',R.axes+'가지',R.axes>=2]].forEach(function(r,i){var y=30+i*40;el('rect',{x:30,y:y-18,width:560,height:32,rx:8,fill:r[2]?'#eaf6ee':'#fdecea'},s);ktxt(s,46,y+3,r[0],{size:13,fill:C.ink});ktxt(s,574,y+3,r[1],{size:14,anchor:'end',fill:r[2]?C.green:C.red,weight:'bold'});});
    out(h).innerHTML=NAME[who]+'의 고정값: '+(sel.map(function(i){return CANDS[who][i][0];}).join(' · ')||'아직 없음')+' — '+verdict(R.good,R.good?'세 줄만 지키면 옷과 장면이 바뀌어도 '+NAME[who]+'로 읽힌다':'다른 사람도 가진 특징이나 장면마다 바뀌는 옷은 고정값으로 약하다');}
  allIn(h,draw);draw();};

/* ---------- 3부 4단계: 누적 설명력 ---------- */
var EIG=[3.1,1.9,1.2,0.7,0.5,0.3,0.2,0.1];
P.p3_cum=function(h){function draw(){var k=rv(h,'k');var tot=EIG.reduce(function(a,b){return a+b;},0),cum=EIG.slice(0,k).reduce(function(a,b){return a+b;},0);var s=svgOf(h,620,290,'축마다 설명하는 양과 누적 설명력');bg(s,620,290);
    EIG.forEach(function(e,i){var x=50+i*64,hh=e/3.1*180;el('rect',{x:x,y:220-hh,width:44,height:hh,fill:i<k?C.navy:'#d5dbe2'},s);ktxt(s,x+22,240,'축'+(i+1),{size:12,anchor:'middle'});ktxt(s,x+22,214-hh,f2(e,1),{size:12,anchor:'middle',fill:C.ink});});
    out(h).innerHTML='남긴 축 '+k+'개의 누적 설명력 = '+EIG.slice(0,k).map(function(e){return f2(e,1);}).join(' + ')+' ÷ '+f2(tot,1)+' = <b>'+f2(cum/tot*100,1)+'%</b> — '+verdict(cum/tot>=0.75,cum/tot>=0.75?'이 정도면 대부분의 차이를 담는다':'아직 버린 차이가 많다');}
  allIn(h,draw);draw();};

/* ---------- 4부: 머리 모양 보간 ---------- */
var HA={bob:{L:0.2,B:0.8,V:0.5,T:0},pony:{L:1.0,B:0.3,V:0.3,T:1},twin:{L:0.8,B:0.6,V:0.4,T:2},wave:{L:0.7,B:0.5,V:0.9,T:0}};
function hairHead(s,cx,cy,k,p,col){col=col||'#c9a77a';var len=40+p.L*110,wid=34+p.V*26;
  if(p.T<0.5){el('path',{d:'M'+P2(cx-wid,cy-6)+' Q'+P2(cx-wid-6,cy+len*0.6)+' '+P2(cx-wid*0.7,cy+len)+' L'+P2(cx+wid*0.7,cy+len)+' Q'+P2(cx+wid+6,cy+len*0.6)+' '+P2(cx+wid,cy-6)+'Z',fill:col},s);}
  else if(p.T<1.5){el('path',{d:'M'+P2(cx+10,cy-38)+' Q'+P2(cx+60,cy-20)+' '+P2(cx+46+p.V*10,cy+len*0.7)+' L'+P2(cx+30,cy+len*0.7)+' Q'+P2(cx+40,cy)+' '+P2(cx,cy-34)+'Z',fill:col},s);}
  else{[-1,1].forEach(function(sg){el('path',{d:'M'+P2(cx+sg*26,cy-24)+' Q'+P2(cx+sg*(54+p.V*14),cy+len*0.4)+' '+P2(cx+sg*44,cy+len*0.8)+' L'+P2(cx+sg*32,cy+len*0.8)+' Q'+P2(cx+sg*38,cy)+' '+P2(cx+sg*18,cy-24)+'Z',fill:col},s);});}
  el('circle',{cx:cx,cy:cy,r:32,fill:'#f7e2d6'},s);el('path',{d:'M'+P2(cx-34,cy-4)+' Q'+P2(cx,cy-60)+' '+P2(cx+34,cy-4)+' L'+P2(cx+30,cy-4-(1-p.B)*20)+' Q'+P2(cx,cy-30-(1-p.B)*14)+' '+P2(cx-30,cy-4-(1-p.B)*20)+'Z',fill:col},s);
  el('path',{d:'M'+P2(cx-30,cy-14)+' Q'+P2(cx,cy-46)+' '+P2(cx+30,cy-14),fill:'none',stroke:'#fff','stroke-width':6,'stroke-linecap':'round'},s);el('circle',{cx:cx+33,cy:cy-10,r:6,fill:'#fff',stroke:'#ddd'},s);
  el('circle',{cx:cx-10,cy:cy+4,r:3.4,fill:'#b8721e'},s);el('circle',{cx:cx+10,cy:cy+4,r:3.4,fill:'#b8721e'},s);pth(s,'M'+P2(cx-7,cy+16)+' Q'+P2(cx,cy+20)+' '+P2(cx+7,cy+16),{stroke:'#8a3442',w:2});}
function lerpH(a,b,t){return {L:lerp(a.L,b.L,t),B:lerp(a.B,b.B,t),V:lerp(a.V,b.V,t),T:lerp(a.T,b.T,t)};}
P.p4_lerp=function(h){function draw(){var a=HA[rv(h,'a')],b=HA[rv(h,'b')],t=rv(h,'t');var m=lerpH(a,b,t);var s=svgOf(h,640,300,'두 머리 모양 사이를 한 걸음씩 잇기');bg(s,640,300);
    hairHead(s,100,110,1,a);lab(s,100,280,'A');hairHead(s,320,110,1,m);lab(s,320,280,'t = '+f2(t,2));hairHead(s,540,110,1,b);lab(s,540,280,'B');
    out(h).innerHTML='섞은 값 = A + t × (B − A). 머리 길이 = '+f2(a.L,2)+' + '+f2(t,2)+' × ('+num(b.L)+' − '+num(a.L)+') = <b>'+f2(m.L,2)+'</b> · 앞머리 '+f2(m.B,2)+' · 숱 '+f2(m.V,2)+'. 얼굴·머리띠·왼쪽 리본은 그대로입니다.';}
  allIn(h,draw);draw();};
P.p4_axis=function(h){function draw(){var ax=rv(h,'ax'),v=rv(h,'v'),bmode=rv(h,'b9');var s=svgOf(h,640,260,'한 축만 움직인 아홉 장과 마구 바꾼 아홉 장');bg(s,640,260);var r=rng(3),changed=0;
    for(var i=0;i<9;i++){var p={L:0.6,B:0.5,V:0.5,T:0},col='#c9a77a';var vv=(i/8)*v;if(bmode){p={L:r(),B:r(),V:r(),T:Math.floor(r()*3)};col=['#c9a77a','#8a6a4a','#d9b98a'][Math.floor(r()*3)];}else{p[ax]=ax==='T'?Math.round(vv*2):vv;}
      var g=el('g',{transform:'translate('+(30+i*66)+',50) scale(0.45)'},s);hairHead(g,60,90,1,p,col);}
    changed=bmode?5:1;out(h).innerHTML='한 번에 바뀐 축: <b>'+changed+'개</b>'+(bmode?' (길이·앞머리·숱·묶음·색까지 마구 바뀜)':' ('+{L:'머리 길이',B:'앞머리',V:'숱',T:'묶음 방식'}[ax]+'만)')+' — '+verdict(changed===1,changed===1?'비교표로 쓸 수 있다: 차이가 한 원인에서만 나온다':'무엇 때문에 달라 보이는지 가릴 수 없다');}
  allIn(h,draw);draw();};

/* ---------- 4부: 표정 축 ---------- */
var EX={neutral:[0,0,1,0,0],joy:[0,0.1,0.6,0.9,0.3],sad:[0.8,0,0.7,-0.6,0],angry:[-0.8,-0.1,0.9,-0.4,0.1],surprise:[0,0.6,1.3,0,0.8]};
var EXN={neutral:'무표정',joy:'기쁨',sad:'슬픔',angry:'화',surprise:'놀람'};
function miniFace(s,cx,cy,r,p){var tilt=p[0],bh=p[1],op=p[2],mc=p[3],mo=p[4];el('circle',{cx:cx,cy:cy,r:r,fill:'#f7e2d6',stroke:'#e3c8b8'},s);
  [-1,1].forEach(function(sg){var ex=cx+sg*r*0.38,ey=cy-r*0.05;var ix=cx+sg*r*0.15,ox=cx+sg*r*0.62,by=ey-r*0.32-bh*r*0.2;ln(s,ix,by-tilt*r*0.14,ox,by+tilt*r*0.14,{stroke:'#5a4030',w:r*0.07});
    el('ellipse',{cx:ex,cy:ey,rx:r*0.12,ry:Math.max(0.6,r*0.13*op),fill:'#3a2a20'},s);});
  var my=cy+r*0.45;el('path',{d:'M'+P2(cx-r*0.28,my-mc*r*0.1)+' Q'+P2(cx,my+mc*r*0.22+mo*r*0.3)+' '+P2(cx+r*0.28,my-mc*r*0.1)+(mo>0.15?' Q'+P2(cx,my+mc*r*0.05-mo*r*0.05)+' '+P2(cx-r*0.28,my-mc*r*0.1):''),fill:mo>0.15?'#8a3442':'none',stroke:'#8a3442','stroke-width':r*0.06},s);}
function lerpE(a,b,t){return a.map(function(v,i){return lerp(v,b[i],t);});}
P.p4_expr=function(h){function draw(){var to=rv(h,'to'),t=rv(h,'t');var s=svgOf(h,640,250,'무표정에서 한 감정까지 같은 방향으로 이동');bg(s,640,250);
    for(var i=0;i<5;i++){var tt=i/4;miniFace(s,70+i*125,80,46,lerpE(EX.neutral,EX[to],tt));lab(s,70+i*125,150,f2(tt,2),{size:12,fill:C.muted});}
    var cur=lerpE(EX.neutral,EX[to],t);el('rect',{x:20,y:170,width:600,height:8,rx:4,fill:'#eef1f4'},s);el('circle',{cx:20+600*t,cy:174,r:9,fill:C.orange},s);
    out(h).innerHTML='무표정 → '+EXN[to]+', t = '+f2(t,2)+' · 눈썹 기울기 '+num(cur[0])+' · 입꼬리 '+num(cur[3])+' · 입 벌림 '+f2(cur[4],2)+'. 다섯 값이 모두 같은 비율 t로 움직이니 얼굴이 따로 놀지 않습니다.';}
  allIn(h,draw);draw();};
P.p4_steps=function(h){function draw(){var n=rv(h,'n'),un=rv(h,'uneven');var ts=[];for(var i=0;i<n;i++)ts.push(i/(n-1));if(un){ts=ts.map(function(t,i){return i===0||i===n-1?t:Math.pow(t,0.4);});}
    var s=svgOf(h,640,220,'단계 수와 간격');bg(s,640,220);var mx=0;ts.forEach(function(t,i){if(i)mx=Math.max(mx,t-ts[i-1]);var x=40+i*(560/(n-1));miniFace(s,x,80,Math.min(30,260/n),lerpE(EX.neutral,EX.surprise,t));lab(s,x,150,f2(t,2),{size:11,fill:C.muted});});
    var step=1/(n-1);out(h).innerHTML='고른 간격 = (끝 − 처음) ÷ (단계 수 − 1) = 1 ÷ '+(n-1)+' = <b>'+f2(step,3)+'</b> · 가장 큰 한 걸음 '+f2(mx,3)+' — '+verdict(!un,!un?'단마다 같은 양씩 바뀐다':'첫 걸음이 크게 뛰어 단계가 고르지 않다');}
  allIn(h,draw);draw();};

/* ---------- 5부: 연관 규칙 ---------- */
var TX=[['앞치마','먼지떨이','머리띠','긴 드레스'],['앞치마','찻잔','머리띠','긴 드레스'],['앞치마','먼지떨이','머리띠'],['앞치마','찻잔','긴 드레스'],['우비','우산','장화'],['우비','장화'],['우산','장화','모자'],['우비','우산'],['조끼','이름표','스캐너','모자'],['조끼','이름표','스캐너'],['조끼','이름표','모자'],['앞치마','이름표','스캐너']];
var ITEMS5=['앞치마','머리띠','먼지떨이','찻잔','긴 드레스','우비','우산','장화','모자','조끼','이름표','스캐너'];
function sup(arr){return TX.filter(function(t){return arr.every(function(x){return t.indexOf(x)>=0;});}).length/TX.length;}
function txTable(s,hl){TX.forEach(function(t,i){var y=24+i*22;var on=hl(t);el('rect',{x:20,y:y-15,width:350,height:20,rx:4,fill:on?'#fff4e8':'#fff',stroke:on?C.orange:'#e3e8ee'},s);ktxt(s,28,y,'요청서 '+(i+1),{size:11,fill:C.muted});ktxt(s,90,y,t.join(' · '),{size:12,fill:C.ink});});}
P.p5_sup=function(h){function draw(){var a=rv(h,'a');var s=svgOf(h,640,300,'요청서 12장에서 한 소품이 나온 횟수');bg(s,640,300);txTable(s,function(t){return t.indexOf(a)>=0;});var n=Math.round(sup([a])*12);
    lab(s,510,90,a,{size:16});lab(s,510,130,n+' / 12',{size:24,fill:C.navy});lab(s,510,160,'지지도 = '+f2(n/12,2),{size:14,fill:C.orange});
    out(h).innerHTML='지지도 = 그 소품이 들어간 요청서 수 ÷ 전체 요청서 수 = '+n+' ÷ 12 = <b>'+f2(n/12,2)+'</b>';}
  allIn(h,draw);draw();};
P.p5_conf=function(h){function draw(){var a=rv(h,'a'),b=rv(h,'b');var s=svgOf(h,640,300,'A가 있는 요청서 가운데 B도 있는 비율');bg(s,640,300);txTable(s,function(t){return t.indexOf(a)>=0;});
    TX.forEach(function(t,i){if(t.indexOf(a)>=0&&t.indexOf(b)>=0)ktxt(s,378,24+i*22,'✔',{size:13,fill:C.green,weight:'bold'});});var sa=sup([a]),sab=sup([a,b]);var cf=sa?sab/sa:0;
    lab(s,510,90,a+' → '+b,{size:15});lab(s,510,130,Math.round(sab*12)+' / '+Math.round(sa*12),{size:24,fill:C.navy});lab(s,510,160,'신뢰도 = '+f2(cf,2),{size:14,fill:C.orange});
    out(h).innerHTML='신뢰도 = (둘 다 있는 요청서) ÷ (A가 있는 요청서) = '+Math.round(sab*12)+' ÷ '+Math.round(sa*12)+' = <b>'+f2(cf,2)+'</b> — "'+a+'"를 적으면 "'+b+'"도 따라올 가능성';}
  allIn(h,draw);draw();};
P.p5_lift=function(h){function draw(){var a=rv(h,'a'),b=rv(h,'b');var sa=sup([a]),sb=sup([b]),sab=sup([a,b]);var cf=sa?sab/sa:0,lf=sb?cf/sb:0;var s=svgOf(h,640,220,'향상도 — 우연보다 몇 배 더 같이 나오나');bg(s,640,220);
    var bars=[['B가 그냥 나올 비율(지지도)',sb,C.blue],['A가 있을 때 B가 나올 비율(신뢰도)',cf,C.orange]];bars.forEach(function(r,i){var y=50+i*60;ktxt(s,30,y,r[0],{size:13,fill:C.ink});el('rect',{x:30,y:y+8,width:400,height:18,fill:'#eef1f4'},s);el('rect',{x:30,y:y+8,width:400*r[1],height:18,fill:r[2]},s);ktxt(s,440,y+22,f2(r[1],2),{size:13,fill:r[2],weight:'bold'});});
    lab(s,550,90,'향상도',{size:13,fill:C.muted});lab(s,550,124,f2(lf,2),{size:26,fill:lf>1?C.green:C.red});
    out(h).innerHTML='향상도 = 신뢰도 ÷ B의 지지도 = '+f2(cf,2)+' ÷ '+f2(sb,2)+' = <b>'+f2(lf,2)+'</b> — '+(lf>1.05?verdict(true,'1보다 크다: 우연보다 자주 붙어 다니는 묶음'):lf<0.95?verdict(false,'1보다 작다: 오히려 서로 피한다'):'1에 가깝다: 서로 상관없다');}
  allIn(h,draw);draw();};
var NOUN={'메이드':'앞치마','비 오는 날':'우비','편의점 알바':'조끼'};
P.p5_drag=function(h){function draw(){var nn=rv(h,'noun'),spell=rv(h,'spell');var a=NOUN[nn];var s=svgOf(h,640,240,'낱말 하나가 함께 끌고 오는 소품');bg(s,640,240);
    var dr=ITEMS5.filter(function(b){return b!==a&&sup([a])>0&&sup([a,b])/sup([a])>=0.5;});var cx=120,cy=120;el('circle',{cx:cx,cy:cy,r:44,fill:C.navy},s);lab(s,cx,cy+5,nn,{fill:'#fff',size:14});
    var list=spell?[]:dr;list.forEach(function(b,i){var x=330+(i%2)*160,y=50+Math.floor(i/2)*60;arrow(s,cx+46,cy,x-60,y,{stroke:'#c9d2dc',w:1.6});el('rect',{x:x-58,y:y-18,width:136,height:32,rx:16,fill:'#fff4e8',stroke:C.orange},s);lab(s,x+10,y+3,b+' '+f2(sup([a,b])/sup([a]),2),{size:12.5,fill:C.orange});});
    if(spell)lab(s,420,120,'재료·색·모양을 직접 적으면 따라오는 것이 없다',{size:13,fill:C.green});
    out(h).innerHTML=spell?verdict(true,'옷을 낱말 하나 대신 재료·색·길이로 적었습니다 — 묶음 소품이 끼어들 틈이 없습니다.'):'"'+nn+'"(대표 소품 '+a+')를 적으면 신뢰도 0.5 이상으로 따라오는 소품: <b>'+(dr.join(', ')||'없음')+'</b>';}
  allIn(h,draw);draw();};

/* ---------- 6부: 튀는 컷 ---------- */
function haruIcon(s,cx,cy,o){o=o||{};var hair='#e86fa0';el('circle',{cx:cx,cy:cy,r:20,fill:'#f7e2d6'},s);el('path',{d:'M'+P2(cx-22,cy+2)+' Q'+P2(cx,cy-34)+' '+P2(cx+22,cy+2)+' L'+P2(cx+24,cy+30)+' L'+P2(cx-24,cy+30)+'Z',fill:hair,opacity:0.92},s);el('circle',{cx:cx,cy:cy+4,r:15,fill:'#f7e2d6'},s);
  (o.buns===1?[[cx+12,cy-20]]:[[cx-12,cy-20],[cx+12,cy-20]]).forEach(function(b){el('circle',{cx:b[0],cy:b[1],r:7,fill:hair},s);});el('rect',{x:cx-2+(o.streak?10:0),y:cy-16,width:4,height:12,fill:'#2b3a7a'},s);
  el('rect',{x:cx-20,y:cy+24,width:40,height:16,rx:6,fill:o.coat||'#222'},s);el('circle',{cx:cx-6,cy:cy+4,r:2,fill:'#2458d6'},s);el('circle',{cx:cx+6,cy:cy+4,r:2,fill:'#2458d6'},s);}
P.p6_six=function(h){function draw(){var bad=+rv(h,'cut'),kind=rv(h,'kind');var s=svgOf(h,640,250,'여섯 컷의 고정값 점검');bg(s,640,250);
    for(var i=1;i<=6;i++){var x=60+(i-1)*100;var o={};if(i===bad){if(kind==='buns')o.buns=1;if(kind==='streak')o.streak=1;if(kind==='coat')o.coat='#c9302c';}frame(s,x-44,30,88,110,{rx:8,stroke:i===bad&&bad?C.red:'#c9d2dc'});haruIcon(s,x,78,o);lab(s,x,160,i+'컷',{size:12});
      var miss=(o.buns?1:0)+(o.streak?1:0)+(o.coat?1:0);ktxt(s,x,182,miss?'어긋남 '+miss:'맞음',{size:12,anchor:'middle',fill:miss?C.red:C.green,weight:'bold'});}
    out(h).innerHTML=bad?'점검표(번 두 개 · 앞머리 가운데 줄 · 검은 후드)를 컷마다 대어 보면 <b>'+bad+'컷</b>만 어긋납니다 — 다섯 컷이 이루는 무리에서 벗어난 튀는 컷입니다.':'여섯 컷 모두 점검표 세 줄과 맞습니다.';}
  allIn(h,draw);draw();};
var D8=[0.1,0.12,0.1,0.08,0.1,0.1,0.1,0.5];
P.p6_z=function(h){function draw(){var d8=rv(h,'d8'),th=rv(h,'th');var D=D8.slice();D[7]=d8;var mean=D.reduce(function(a,b){return a+b;},0)/D.length;var s=svgOf(h,640,250,'컷마다 중심에서 떨어진 거리와 튀는 정도');bg(s,640,250);
    D.forEach(function(d,i){var r=d/mean,x=50+i*72,hh=Math.min(170,r*45);var flag=r>th;el('rect',{x:x,y:200-hh,width:44,height:hh,fill:flag?C.red:C.navy},s);ktxt(s,x+22,218,(i+1)+'컷',{size:12,anchor:'middle'});ktxt(s,x+22,194-hh,f2(r,2),{size:12,anchor:'middle',fill:flag?C.red:C.ink,weight:'bold'});});
    var ty=200-th*45;ln(s,40,ty,620,ty,{stroke:C.orange,w:2,dash:'6 4'});ktxt(s,620,ty-6,'기준 '+f2(th,1),{size:12,anchor:'end',fill:C.orange});
    var fl=D.filter(function(d){return d/mean>th;}).length;out(h).innerHTML='평균 거리 = '+D.map(function(v){return f2(v,2);}).join(' + ')+' ÷ 8 = <b>'+f2(mean,3)+'</b> · 튀는 정도 = 거리 ÷ 평균 거리 · 기준 '+f2(th,1)+'을 넘은 컷 <b>'+fl+'개</b>';}
  allIn(h,draw);draw();};
function mini(seed,noise,shift){var r=rng(seed),g=[];for(var y=0;y<8;y++)for(var x=0;x<8;x++){var base=((x-3.5)*(x-3.5)+(y-2.5)*(y-2.5)<9)?200:60;if(y>5)base=120;g.push(base);}var r2=rng(99),o=[];for(var i=0;i<64;i++){var sx=(i%8+shift)%8,sy=Math.floor(i/8);o.push(clamp(g[sy*8+sx]+(r2()-0.5)*noise*2,0,255));}return o;}
function ahash(g){var m=g.reduce(function(a,b){return a+b;},0)/64;return g.map(function(v){return v>m?1:0;});}
P.p6_hash=function(h){function draw(){var nz=rv(h,'noise'),sh=rv(h,'shift')?1:0;var A=mini(1,0,0),Bg=mini(1,nz,sh);var ha=ahash(A),hb=ahash(Bg);var dd=ha.filter(function(v,i){return v!==hb[i];}).length;
    var s=svgOf(h,640,250,'작게 줄인 두 그림과 64자리 지문 비교');bg(s,640,250);[[A,ha,40,'원래 컷'],[Bg,hb,340,'의심 컷']].forEach(function(q){q[0].forEach(function(v,i){el('rect',{x:q[2]+(i%8)*16,y:30+Math.floor(i/8)*16,width:15,height:15,fill:'rgb('+v+','+v+','+v+')'},s);el('rect',{x:q[2]+150+(i%8)*12,y:40+Math.floor(i/8)*12,width:11,height:11,fill:q[1][i]?'#16212b':'#fff',stroke:'#d5dbe2'},s);});lab(s,q[2]+120,190,q[3],{size:13});});
    out(h).innerHTML='지문(평균보다 밝으면 1) 64자리 가운데 다른 자리 = <b>'+dd+'</b> — '+verdict(dd>6,dd<=6?'6 이하: 같은 그림을 두 번 쓴 중복 컷으로 본다':'7 이상: 서로 다른 그림')+' (기준 6은 예시값)';}
  allIn(h,draw);draw();};
P.p6_intent=function(h){function draw(){var q=['story','mention','repeat','fixedok'].map(function(n){return rv(h,n);});var sc=q.filter(Boolean).length;var s=svgOf(h,640,170,'튀는 컷 — 실수인가 연출인가');bg(s,640,170);
    ['이야기 안에 바뀐 까닭이 있다','앞뒤 컷이 그 변화를 알아챈다','다음 컷에서도 바뀐 채 이어진다','바뀐 것 말고 고정값은 모두 맞다'].forEach(function(t,i){var y=30+i*32;el('rect',{x:30,y:y-18,width:380,height:26,rx:6,fill:q[i]?'#eaf6ee':'#f2f6fa'},s);ktxt(s,44,y,(q[i]?'✔ ':'· ')+t,{size:13,fill:q[i]?C.green:C.muted});});
    lab(s,530,80,sc>=3?'연출':'실수',{size:30,fill:sc>=3?C.green:C.red});lab(s,530,115,sc+' / 4',{size:14,fill:C.muted});
    out(h).innerHTML=sc>=3?verdict(true,'의도된 변화 — 살려 두되 다음 컷의 고정값에 그 변화를 적는다'):verdict(false,'실수 — 그 컷만 고정값을 다시 적어 고친다');}
  allIn(h,draw);draw();};

/* ---------- 7부: 밀도와 빈 곳 ---------- */
var MAPPTS=(function(){var r=rng(21),p=[];[[0.55,0.7,'haru'],[0.08,0.3,'sia'],[0.8,0.55,'moa']].forEach(function(c){p.push([c[0],c[1],c[2]]);for(var i=0;i<8;i++)p.push([clamp(c[0]+(r()-0.5)*0.22,0,1),clamp(c[1]+(r()-0.5)*0.22,0,1),'staff']);});return p;})();
var BW=0.1;
function dens(x,y){return MAPPTS.reduce(function(s,p){var d2=(p[0]-x)*(p[0]-x)+(p[1]-y)*(p[1]-y);return s+Math.exp(-d2/(2*BW*BW));},0);}
var CENTER=[0.48,0.52],RMAX=0.45;
function fitOf(x,y){var dmin=Math.min(dist([x,y],FEAT.haru),dist([x,y],FEAT.sia),dist([x,y],FEAT.moa));var dc=dist([x,y],CENTER);var de=dens(x,y);return {dmin:dmin,dc:dc,de:de,rare:de<0.5,apart:dmin>=0.25,inside:dc<=RMAX};}
function heat(s,m,w,hgt){var n=24;for(var i=0;i<n;i++)for(var j=0;j<n;j++){var x=(i+0.5)/n,y=(j+0.5)/n,d=dens(x,y);var t=clamp(d/4,0,1);var q=m([i/n,(j+1)/n]);el('rect',{x:q[0],y:q[1],width:w/n+0.5,height:hgt/n+0.5,fill:mix('#ffffff','#e8731a',t)},s);}}
P.p7_density=function(h){function draw(){var x=rv(h,'x'),y=rv(h,'y');var s=svgOf(h,640,330,'지도 위 밀도와 새 인물 자리');bg(s,640,330);var m=mapXY(70,20,260,260);heat(s,m,260,260);axes(s,70,20,260,260,'머리색 밝기','머리 실루엣 크기',1);
    MAPPTS.forEach(function(p){var q=m(p);el('circle',{cx:q[0],cy:q[1],r:p[2]==='staff'?3:8,fill:COL[p[2]],stroke:'#fff'},s);});var q=m([x,y]);el('circle',{cx:q[0],cy:q[1],r:10,fill:'none',stroke:COL.noeul,'stroke-width':3},s);lab(s,q[0],q[1]-14,'노을 자리',{size:11,fill:COL.noeul});
    var F=fitOf(x,y);lab(s,480,70,'이 자리의 밀도',{size:13,fill:C.muted});lab(s,480,104,f2(F.de,3),{size:26,fill:F.rare?C.green:C.red});ktxt(s,480,132,F.rare?'드문 곳 (0.5 미만)':'빽빽한 곳',{size:13,anchor:'middle',fill:F.rare?C.green:C.red,weight:'bold'});
    out(h).innerHTML='밀도 = 지도 위 모든 인물에서 받는 점수의 합, 점수 = e^(−거리² ÷ (2 × 폭²)), 폭 '+f2(BW,2)+' · 지금 자리 ('+f2(x,2)+', '+f2(y,2)+')의 밀도 <b>'+f2(F.de,3)+'</b>. 생성 모델은 원래 빽빽한 곳에서 그림을 뽑습니다. 드문 곳을 고르는 것은 <b>사람의 설계 결정</b>입니다.';}
  allIn(h,draw);draw();};
P.p7_ad=function(h){function draw(){var x=rv(h,'x'),y=rv(h,'y');var br=x<0.3?'어두운':x<0.7?'중간 밝기의':'밝은',hue=rv(h,'hue'),sz=y<0.35?'짧고 작은':y<0.65?'어깨 길이의':'길고 풍성한';var extra=rv(h,'extra');
    var ko='모집: 머리색은 '+br+' '+hue+', 머리 실루엣은 '+sz+' 사람. 고정 장식: '+extra+'.';var en='Hair: '+({'어두운':'dark','중간 밝기의':'medium-bright','밝은':'bright'}[br])+' '+({'구리빛 주황':'copper-orange','파랑':'blue','초록':'green','은빛':'silver'}[hue])+', '+({'짧고 작은':'short and compact','어깨 길이의':'shoulder-length','길고 풍성한':'long and voluminous'}[sz])+'. Fixed accessory: '+({'오른쪽 귀 금귀걸이 하나':'ONE gold hoop on the RIGHT ear','큰 안경':'large round glasses','빨간 머리끈':'a red hair tie'}[extra])+'.';
    var s=svgOf(h,640,140,'좌표를 모집 공고로');bg(s,640,140);el('rect',{x:20,y:20,width:600,height:100,rx:12,fill:'#fff7ec',stroke:C.orange},s);wtxt(s,40,52,ko,44,22,{size:14,fill:C.ink});
    var F=fitOf(x,y);out(h).innerHTML='<div class="promptbox" style="margin:0"><b>프롬프트 조각</b><pre>'+en+'</pre></div>'+(F.rare?verdict(true,'드문 곳의 좌표로 쓴 공고입니다'):verdict(false,'빽빽한 곳 — 하루·시아·모아와 닮은 사람이 나오기 쉽습니다'));}
  allIn(h,draw);draw();};
var ORDER=['공고','실루엣','고정값 셋','설정 시트','표정 시트','첫 출근 콘티'];
P.p7_order=function(h){var seq=[];var c=ctl(h);c.innerHTML=ORDER.slice().sort().map(function(o){return '<button type="button" data-o="'+o+'">'+o+'</button>';}).join('')+'<button type="button" data-o="__reset">다시</button>';
  c.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var o=b.dataset.o;if(o==='__reset')seq=[];else if(seq.indexOf(o)<0)seq.push(o);draw();});});
  function draw(){var s=svgOf(h,640,130,'새 인물을 만드는 순서');bg(s,640,130);seq.forEach(function(o,i){var ok=ORDER[i]===o;el('rect',{x:20+i*102,y:40,width:94,height:40,rx:8,fill:ok?'#eaf6ee':'#fdecea',stroke:ok?C.green:C.red},s);lab(s,67+i*102,64,o,{size:12,fill:ok?C.green:C.red});});
    var good=seq.length===6&&seq.every(function(o,i){return ORDER[i]===o;});out(h).innerHTML=seq.length?(good?verdict(true,'순서대로: 무엇이 비었는지(공고) → 멀리서 보이는 모양(실루엣) → 지킬 것(고정값) → 그림으로 굳히기'):'지금까지: '+seq.join(' → ')+(seq.some(function(o,i){return ORDER[i]!==o;})?' — '+verdict(false,'앞 단계 없이 뒤 단계를 하면 다시 그리게 된다'):'')):'단추를 눌러 순서를 쌓아 보세요.';}
  draw();};
P.p7_fit=function(h){function draw(){var x=rv(h,'x'),y=rv(h,'y');var s=svgOf(h,640,330,'겹치지 않되 시리즈 밖으로 튀지 않는 자리');bg(s,640,330);var m=mapXY(70,20,260,260);axes(s,70,20,260,260,'머리색 밝기','머리 실루엣 크기');
    var c=m(CENTER);el('circle',{cx:c[0],cy:c[1],r:RMAX*260,fill:'#eaf6ee',stroke:C.green,'stroke-dasharray':'6 4'},s);['haru','sia','moa'].forEach(function(k){var q=m(FEAT[k]);el('circle',{cx:q[0],cy:q[1],r:0.25*260,fill:'rgba(201,48,44,0.08)',stroke:'rgba(201,48,44,0.4)'},s);el('circle',{cx:q[0],cy:q[1],r:8,fill:COL[k]},s);lab(s,q[0],q[1]-12,NAME[k],{size:11});});
    var q=m([x,y]);el('circle',{cx:q[0],cy:q[1],r:10,fill:COL.noeul,stroke:'#fff','stroke-width':2},s);var F=fitOf(x,y);
    [['가장 가까운 사람과 거리',f2(F.dmin,2)+' (0.25 이상)',F.apart],['시리즈 중심과 거리',f2(F.dc,2)+' ('+f2(RMAX,2)+' 이하)',F.inside]].forEach(function(r,i){var yy=90+i*50;el('rect',{x:370,y:yy-20,width:250,height:34,rx:8,fill:r[2]?'#eaf6ee':'#fdecea'},s);ktxt(s,382,yy+2,r[0],{size:12,fill:C.ink});ktxt(s,610,yy+2,r[1],{size:12,anchor:'end',fill:r[2]?C.green:C.red,weight:'bold'});});
    out(h).innerHTML=(F.apart&&F.inside)?verdict(true,'합격 — 셋과 겹치지 않으면서 같은 연구실 사람으로 읽히는 자리'):(!F.apart?verdict(false,'셋 가운데 한 사람과 너무 가깝다(구별 안 됨)'):verdict(false,'시리즈 바깥 — 6부 기준으로 튀는 인물이 된다'));}
  allIn(h,draw);draw();};
/* ===================== 3차원 캐릭터 특징 공간 (07편부터 이어 쓰는 공통 부품) =====================
   세 축: x = 머리색 밝기(오른쪽), y = 머리 실루엣 크기(위), z = 대표색 따뜻함(안쪽). 모든 값은 0~1의 예시값.
   부품: SP_PTS(점 자료) · spPCA(주성분) · spKeep(누를 면의 남은 퍼짐) · spAcc(누른 뒤 무리 맞히기) · space3d(그리기 엔진) */
var SP_AX=['머리색 밝기','머리 실루엣 크기','대표색 따뜻함'];
var SP_C={haru:[0.55,0.7,0.45],sia:[0.08,0.3,0.15],moa:[0.8,0.55,0.85],noeul:[0.62,0.12,0.95]};
var SP_PTS=(function(){var r=rng(7),p=[];['haru','sia','moa'].forEach(function(k){var c=SP_C[k];p.push({p:c.slice(),g:k,main:1});
  for(var i=0;i<6;i++)p.push({p:c.map(function(v){return clamp(v+(r()-0.5)*0.2,0.02,0.98);}),g:k});});
  p.push({p:[0.68,0.62,0.85],g:'moa',odd:1});return p;})();
/* 점 하나 = 그림 한 장 (SP_PTS와 같은 순서). 좌표는 설명용 예시값 */
var SP_IMG=['g1_wall_haru','s2_3_pose','g2_sheet','g2_book','g2_plush','s5_4_store','g5_grass',
 'g1_wall_sia','s3_3_front','s3_4_bench','g3_sofa','g3_rain','g3_coat','g3_office',
 'g1_wall_moa','g4_pat','g4_hoodie2','g4_expect','g5_knight','g5_window','s5_3_winter','g4_snake'];
SP_PTS.forEach(function(q,i){q.img=SP_IMG[i];});
var SP_PILE=(function(){var r=rng(11);return SP_PTS.map(function(){return [0.35+r()*0.3,0.02+r()*0.16,0.35+r()*0.3];});})();
function d3(a,b){return Math.sqrt((a[0]-b[0])*(a[0]-b[0])+(a[1]-b[1])*(a[1]-b[1])+(a[2]-b[2])*(a[2]-b[2]));}
function d2(a,b){return Math.sqrt((a[0]-b[0])*(a[0]-b[0])+(a[1]-b[1])*(a[1]-b[1]));}
function spMean(P){var m=[0,0,0];P.forEach(function(q){for(var i=0;i<3;i++)m[i]+=q.p[i]/P.length;});return m;}
function spCov(P){var m=spMean(P),C=[[0,0,0],[0,0,0],[0,0,0]];P.forEach(function(q){for(var i=0;i<3;i++)for(var j=0;j<3;j++)C[i][j]+=(q.p[i]-m[i])*(q.p[j]-m[j])/P.length;});return C;}
/* 3×3 대칭 행렬의 고유값·고유벡터 (야코비 회전) — 큰 순서로 */
function spPCA(P){var A=spCov(P).map(function(r){return r.slice();}),V=[[1,0,0],[0,1,0],[0,0,1]];
  for(var sweep=0;sweep<40;sweep++){for(var p=0;p<2;p++)for(var q=p+1;q<3;q++){if(Math.abs(A[p][q])<1e-12)continue;var th=0.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(th),s=Math.sin(th);
    for(var k=0;k<3;k++){var akp=A[k][p],akq=A[k][q];A[k][p]=c*akp-s*akq;A[k][q]=s*akp+c*akq;}
    for(k=0;k<3;k++){var apk=A[p][k],aqk=A[q][k];A[p][k]=c*apk-s*aqk;A[q][k]=s*apk+c*aqk;}
    for(k=0;k<3;k++){var vkp=V[k][p],vkq=V[k][q];V[k][p]=c*vkp-s*vkq;V[k][q]=s*vkp+c*vkq;}}}
  var E=[0,1,2].map(function(i){return {val:A[i][i],vec:[V[0][i],V[1][i],V[2][i]]};});E.sort(function(a,b){return b.val-a.val;});return {mean:spMean(P),E:E,tot:E[0].val+E[1].val+E[2].val};}
/* 누를 면 고르기: pca = 가장 넓게 퍼진 두 방향, color = 대표색 축 버리기, thin = 가장 좁은 두 방향 */
function spPlane(P,mode){var R=spPCA(P);if(mode==='pca')return [R.E[0].vec,R.E[1].vec];if(mode==='thin')return [R.E[1].vec,R.E[2].vec];return [[1,0,0],[0,1,0]];}
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function spProj(p,m,B){var v=[p[0]-m[0],p[1]-m[1],p[2]-m[2]],a=dot(v,B[0]),b=dot(v,B[1]);return [m[0]+a*B[0][0]+b*B[1][0],m[1]+a*B[0][1]+b*B[1][1],m[2]+a*B[0][2]+b*B[1][2]];}
function spKeep(P,mode){var R=spPCA(P),B=spPlane(P,mode),C=spCov(P);var kept=B.reduce(function(s,u){var Cu=[dot(C[0],u),dot(C[1],u),dot(C[2],u)];return s+dot(u,Cu);},0);return kept/R.tot;}
/* 누른 뒤에도 무리가 갈리나: 각 점을 가장 가까운 무리 중심(같이 누른 중심)에 붙였을 때 맞는 수 */
function spAcc(P,mode){var m=spMean(P),B=spPlane(P,mode),G={};['haru','sia','moa'].forEach(function(k){var g=P.filter(function(q){return q.g===k;});G[k]=spProj(spMean(g),m,B);});
  return P.filter(function(q){var x=spProj(q.p,m,B),best=null,bd=9;for(var k in G){var dd=d3(x,G[k]);if(dd<bd){bd=dd;best=k;}}return best===q.g;}).length;}
/* 3차원 k-평균 한 걸음 */
var SP_START=[[0.3,0.9,0.5],[0.2,0.15,0.5],[0.95,0.4,0.5]];
function spAssign(P,cs){return P.map(function(q){var b=0,bd=9;cs.forEach(function(c,i){var dd=d3(q.p,c);if(dd<bd){bd=dd;b=i;}});return b;});}
function spMeans(P,a,cs){return cs.map(function(c,i){var g=P.filter(function(q,j){return a[j]===i;});return g.length?spMean(g):c;});}
function spInertia(P,cs,a){return P.reduce(function(s,q,i){var dd=d3(q.p,cs[a[i]]);return s+dd*dd;},0);}
function spRun(n){var cs=SP_START.map(function(c){return c.slice();}),a=spAssign(SP_PTS,cs);for(var i=0;i<n;i++){cs=spMeans(SP_PTS,a,cs);a=spAssign(SP_PTS,cs);}return {cs:cs,a:a,J:spInertia(SP_PTS,cs,a)};}

/* ---------- 그리기 엔진 ---------- */
var SP_VIEW={front:[0,0],side:[-90,0],top:[0,89],tilt:[-35,22]};
function space3d(h,opt){var narrow=(h.clientWidth||640)<520,W=narrow?400:640,H=narrow?440:440;h.innerHTML='';
  var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: '+opt.label,tabindex:0},h);var g=el('g',{},s);
  var st={yaw:rad(SP_VIEW.tilt[0]),pitch:rad(SP_VIEW.tilt[1])},S=Math.min(W,H)*(narrow?0.62:0.6),cx=W*0.5,cy=H*0.54;
  function pr(p){var x=p[0]-0.5,y=p[1]-0.5,z=p[2]-0.5,cyw=Math.cos(st.yaw),syw=Math.sin(st.yaw),cp=Math.cos(st.pitch),sp=Math.sin(st.pitch);
    var rx=x*cyw-z*syw,rz=x*syw+z*cyw,ry=y*cp-rz*sp,rd=y*sp+rz*cp;var f=3/(3+rd);return [cx+rx*S*f,cy-ry*S*f,rd,f];}
  var api={g:g,pr:pr,W:W,H:H,
    line:function(a,b,o){o=o||{};var A=pr(a),B=pr(b);return el('line',{x1:A[0],y1:A[1],x2:B[0],y2:B[1],stroke:o.stroke||C.grid,'stroke-width':o.w||1,'stroke-dasharray':o.dash||null,opacity:o.op==null?1:o.op},g);},
    poly:function(ps,o){o=o||{};return el('polygon',{points:ps.map(function(p){var q=pr(p);return q[0].toFixed(1)+','+q[1].toFixed(1);}).join(' '),fill:o.fill||'none',stroke:o.stroke||'none','stroke-width':o.w||1,opacity:o.op==null?1:o.op},g);},
    text:function(p,t,o){var q=pr(p);return ktxt(g,q[0]+(o&&o.dx||0),q[1]+(o&&o.dy||0),t,o);}};
  function frame(){var E=[[0,0,0],[1,0,0],[1,0,1],[0,0,1]];for(var i=1;i<4;i++){api.line([i/4,0,0],[i/4,0,1],{stroke:'#eef1f4'});api.line([0,0,i/4],[1,0,i/4],{stroke:'#eef1f4'});}
    api.poly(E,{stroke:'#d5dbe2'});[[0,1,0],[1,1,0],[1,1,1],[0,1,1]].forEach(function(t,i){api.line(E[i],t,{stroke:'#e3e8ee',dash:'3 4'});});api.poly([[0,1,0],[1,1,0],[1,1,1],[0,1,1]],{stroke:'#e3e8ee'});
    api.line([0,0,0],[1.08,0,0],{stroke:C.navy,w:2});api.line([0,0,0],[0,1.08,0],{stroke:C.navy,w:2});api.line([0,0,0],[0,0,1.08],{stroke:C.navy,w:2});
    var o=pr([0,0,0]),fs=narrow?13:12;[[[1.1,0,0],SP_AX[0]+' →','start'],[[0,1.12,0],'↑ '+SP_AX[1],'start'],[[0,0,1.12],SP_AX[2]+' →','middle']].forEach(function(t){var q=pr(t[0]);if(Math.hypot(q[0]-o[0],q[1]-o[1])>45)var qq=pr(t[0]),dx=t[1].charAt(0)==='↑'?-8:0;if(t[2]==='start')dx=Math.max(dx,6-qq[0]);api.text(t[0],t[1],{dx:dx,size:fs,fill:C.navy,weight:'bold',anchor:t[2]});});}
  function render(){while(g.firstChild)g.removeChild(g.firstChild);frame();var D=opt.draw(api)||[];
    D.forEach(function(d){var q=pr(d.p);if(d.drop){var f=pr([d.p[0],0,d.p[2]]);el('line',{x1:q[0],y1:q[1],x2:f[0],y2:f[1],stroke:'#aab4be','stroke-dasharray':'2 3'},g);el('ellipse',{cx:f[0],cy:f[1],rx:3.2*f[3],ry:1.6*f[3],fill:'#c3cbd3'},g);}d._q=q;});
    D.sort(function(a,b){return b._q[2]-a._q[2];}).forEach(function(d){var q=d._q,r=(d.r||6)*q[3];
      if(d.img){var w=(narrow?30:36)*q[3]*(d.k||1);el('rect',{x:q[0]-w/2-2.5,y:q[1]-w/2-2.5,width:w+5,height:w+5,rx:4,fill:d.fill,opacity:d.op==null?1:d.op},g);
        var im=el('image',{x:q[0]-w/2,y:q[1]-w/2,width:w,height:w,preserveAspectRatio:'xMidYMid slice',opacity:d.op==null?1:d.op},g);im.setAttributeNS('http://www.w3.org/1999/xlink','href','assets/thumb/'+d.img+'.webp');im.setAttribute('href','assets/thumb/'+d.img+'.webp');
        if(d.ring)el('rect',{x:q[0]-w/2-6,y:q[1]-w/2-6,width:w+12,height:w+12,rx:6,fill:'none',stroke:d.ring,'stroke-width':3},g);
        if(d.label)ktxt(g,q[0],q[1]-w/2-8,d.label,{size:12,anchor:'middle',fill:C.ink,weight:'bold'});return;}
      if(d.shape==='flag'){el('rect',{x:q[0]-r,y:q[1]-r,width:2*r,height:2*r,fill:'#fff',stroke:d.fill,'stroke-width':3,transform:'rotate(45 '+q[0]+' '+q[1]+')'},g);}
      else el('circle',{cx:q[0],cy:q[1],r:r,fill:d.fill,stroke:d.ring||'#fff','stroke-width':d.ring?3:1.5,opacity:d.op==null?1:d.op},g);
      if(d.label)ktxt(g,q[0],q[1]-r-5,d.label,{size:12,anchor:'middle',fill:C.ink,weight:'bold'});});
    if(opt.after)opt.after(api);}
  /* 돌리기: 끌기·손가락·화살표 키 */
  var drag=null;s.addEventListener('pointerdown',function(e){drag=[e.clientX,e.clientY];s.setPointerCapture&&s.setPointerCapture(e.pointerId);});
  s.addEventListener('pointermove',function(e){if(!drag)return;st.yaw-=(e.clientX-drag[0])*0.01;st.pitch=clamp(st.pitch+(e.clientY-drag[1])*0.01,rad(-10),rad(89));drag=[e.clientX,e.clientY];render();});
  ['pointerup','pointercancel','pointerleave'].forEach(function(n){s.addEventListener(n,function(){drag=null;});});
  s.addEventListener('keydown',function(e){var k={ArrowLeft:[0.1,0],ArrowRight:[-0.1,0],ArrowUp:[0,-0.1],ArrowDown:[0,0.1]}[e.key];if(!k)return;e.preventDefault();st.yaw+=k[0];st.pitch=clamp(st.pitch+k[1],rad(-10),rad(89));render();});
  function go(name){var t=SP_VIEW[name],y0=st.yaw,p0=st.pitch,y1=rad(t[0]),p1=rad(t[1]);var dy=Math.atan2(Math.sin(y1-y0),Math.cos(y1-y0));
    if(RM){st.yaw=y0+dy;st.pitch=p1;render();return;}var t0=null;function f(ts){if(t0==null)t0=ts;var u=clamp((ts-t0)/450,0,1),e=u*u*(3-2*u);st.yaw=y0+dy*e;st.pitch=lerp(p0,p1,e);render();if(u<1)requestAnimationFrame(f);}requestAnimationFrame(f);}
  var bar=document.createElement('span');bar.className='views';bar.innerHTML='보는 방향 <button type="button" data-view="tilt" class="on">비스듬히</button><button type="button" data-view="front">정면</button><button type="button" data-view="side">옆</button><button type="button" data-view="top">위</button>';
  ctl(h).insertBefore(bar,ctl(h).firstChild);var vb=bar.querySelectorAll('button');vb.forEach(function(b){b.addEventListener('click',function(){vb.forEach(function(x){x.classList.remove('on');});b.classList.add('on');go(b.dataset.view);});});
  api.render=render;render();return api;}

/* 1부: 그림 22장을 쏟아 놓고 → 특징을 재서 제자리에 놓고 → 이름표 없이 무리 짓고 → 무리로 모으기 */
P.p1_space=function(h){var c=ctl(h),it=0,cs=SP_START.map(function(x){return x.slice();}),a=spAssign(SP_PTS,cs),ph='pile',u=0,gt=0;
  function pos(i){var q=SP_PTS[i].p,b=lerp3(SP_PILE[i],q,u);return gt?lerp3(b,cs[a[i]],gt*0.55):b;}
  function lerp3(x,y,t){return [lerp(x[0],y[0],t),lerp(x[1],y[1],t),lerp(x[2],y[2],t)];}
  function anim(set,cb){if(RM){set(1);sp.render();cb&&cb();return;}var t0=null;function f(ts){if(t0==null)t0=ts;var k=clamp((ts-t0)/900,0,1),e=k*k*(3-2*k);set(e);sp.render();if(k<1)requestAnimationFrame(f);else cb&&cb();}requestAnimationFrame(f);}
  function placed(cb){if(ph!=='pile'){cb&&cb();return;}ph='moving';tell();anim(function(e){u=e;},function(){ph='placed';tell();cb&&cb();});}
  function tell(){var o=out(h);if(ph==='pile'||ph==='moving'){o.innerHTML=ph==='pile'?'그림 22장이 이름표 없이 한 더미로 쌓여 있습니다. 아직 아무 특징도 재지 않았습니다. <b>‘특징 재서 놓기’</b>를 눌러 보세요.':'그림마다 머리색 밝기·실루엣 크기·대표색 따뜻함을 재서 그 자리로 옮기는 중입니다…';return;}
    var nx=spMeans(SP_PTS,a,cs),moved=cs.some(function(x,i){return d3(x,nx[i])>1e-6;}),J=spInertia(SP_PTS,cs,a),n=[0,1,2].map(function(i){return a.filter(function(x){return x===i;}).length;});
    var hit=0;[0,1,2].forEach(function(i){var cnt={};SP_PTS.forEach(function(q,j){if(a[j]===i)cnt[q.g]=(cnt[q.g]||0)+1;});var mx=0;for(var k in cnt)mx=Math.max(mx,cnt[k]);hit+=mx;});
    o.innerHTML='반복 <b>'+it+'번</b> · 깃발까지 거리 제곱의 합 <b>'+f2(J,3)+'</b> · 무리 크기 '+n.join('·')+' · 실제 인물과 맞는 그림 <b>'+hit+'/'+SP_PTS.length+'</b><br>'+
      (gt?'무리마다 깃발 쪽으로 그림을 모아 보여 줍니다. 보기 좋게 당긴 것이고, 특징값은 그대로입니다.':moved?'아직 깃발이 움직입니다. ‘한 걸음’을 더 눌러 보세요.':'깃발이 더 움직이지 않습니다. 이름표 없이도 세 무리가 하루·시아·모아로 갈렸습니다. ‘무리로 모으기’를 눌러 보세요.')+
      (rv(h,'odd')?' 고리 친 그림은 정면에서 보면 하루와 모아 사이에 끼지만, 옆에서 보면 대표색 축에서 모아 쪽에 붙어 있습니다.':'');}
  var sp=space3d(h,{label:'그림 22장을 특징 세 개로 재서 공간에 놓고 무리 짓기',draw:function(){var dot=rv(h,'dot'),odd=rv(h,'odd'),pile=ph==='pile'||ph==='moving';
    var D=SP_PTS.map(function(q,i){var col=pile?'#c3cbd3':KM_COL[a[i]];return {p:pos(i),img:dot?null:q.img,fill:col,r:q.main?8:5.5,drop:!pile||u>0.5,ring:odd&&q.odd?C.red:null};});
    if(!pile&&!gt)cs.forEach(function(x,i){D.push({p:x,fill:KM_COL[i],shape:'flag',r:8});});return D;}});
  c.querySelectorAll('[data-a]').forEach(function(b){b.addEventListener('click',function(){var A=b.dataset.a;
    if(A==='place')placed();
    if(A==='step'){if(gt){gt=0;}placed(function(){cs=spMeans(SP_PTS,a,cs);a=spAssign(SP_PTS,cs);it++;sp.render();tell();});}
    if(A==='group')placed(function(){for(var i=0;i<20;i++){cs=spMeans(SP_PTS,a,cs);a=spAssign(SP_PTS,cs);}it=Math.max(it,2);anim(function(e){gt=e;},tell);});
    if(A==='reset'){gt=0;u=0;ph='pile';it=0;cs=SP_START.map(function(x){return x.slice();});a=spAssign(SP_PTS,cs);sp.render();tell();}});});
  allIn(h,function(){sp.render();tell();});sp.render();tell();};

/* 3부: 세 축을 두 축으로 누르기 — 어느 면에 누르나 */
P.p3_space=function(h){var R=spPCA(SP_PTS);
  var sp=space3d(h,{label:'점구름을 한 면 위로 눌러 두 축으로 줄이기',draw:function(api){var t=rv(h,'t')/100,mode=rv(h,'mode'),B=spPlane(SP_PTS,mode),m=R.mean,k=0.55;
    var Q=[[-1,-1],[1,-1],[1,1],[-1,1]].map(function(u){return [m[0]+k*(u[0]*B[0][0]+u[1]*B[1][0]),m[1]+k*(u[0]*B[0][1]+u[1]*B[1][1]),m[2]+k*(u[0]*B[0][2]+u[1]*B[1][2])];});
    api.poly(Q,{fill:mode==='pca'?'rgba(15,143,132,0.12)':mode==='thin'?'rgba(201,48,44,0.10)':'rgba(36,88,214,0.10)',stroke:mode==='pca'?C.teal:mode==='thin'?C.red:C.blue,w:1.5});
    return SP_PTS.map(function(q){var x=spProj(q.p,m,B),p=[lerp(q.p[0],x[0],t),lerp(q.p[1],x[1],t),lerp(q.p[2],x[2],t)];if(t>0&&t<1)api.line(q.p,p,{stroke:'#c3cbd3',dash:'2 3'});return {p:p,img:rv(h,'dot')?null:q.img,fill:COL[q.g],r:q.main?8:5.5,drop:t<0.5,label:q.main&&t<0.05?NAME[q.g]:null};});}});
  function tell(){var mode=rv(h,'mode'),keep=spKeep(SP_PTS,mode),acc=spAcc(SP_PTS,mode),nm={pca:'가장 넓게 퍼진 면',color:'대표색 축을 버린 면(정면 지도)',thin:'가장 좁게 퍼진 면'}[mode];
    out(h).innerHTML='누를 면: <b>'+nm+'</b> · 남는 퍼짐 <b>'+f2(keep*100,0)+'%</b> · 잃는 퍼짐 '+f2((1-keep)*100,0)+'% · 다 누른 뒤 무리를 맞히는 그림 <b>'+acc+'/'+SP_PTS.length+'</b><br>'+
      (mode==='pca'?'세 축 가운데 하나를 버렸는데도 퍼짐 대부분이 남습니다. 3부에서 찾는 ‘가장 넓게 퍼진 축’이 바로 이 면의 두 방향입니다.':mode==='thin'?'좁은 쪽을 남기면 점들이 한데 뭉칩니다. 축 개수가 같아도 어느 방향을 남기느냐가 결과를 가릅니다.':'흔히 쓰는 정면 지도도 꽤 남기지만, 가장 넓은 면보다는 덜 남깁니다. 정면에서 겹쳐 보이던 점이 생기는 까닭입니다.');}
  sp.render();tell();allIn(h,function(){sp.render();tell();});};
/* ===================== 8부 실전 연습장 ===================== */
function practice(){var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'sort');
  stSort();stPress();stFix();stHire();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
/* 무리 짓기대: 중심 셋을 직접 옮겨 무리 안 거리 합을 줄인다 */
var J_GOOD=0.13,J_BEST=0.105;
function stSort(){var S=document.getElementById('sort');if(!S)return;var q=function(n){return +S.querySelector('[name='+n+']').value;};var touched=false,M=[false,false,false];
  function upd(e){if(e)touched=true;var cs=[[q('c1x'),q('c1y')],[q('c2x'),q('c2y')],[q('c3x'),q('c3y')]];var a=assign(KM_PTS,cs),J=inertia(KM_PTS,cs,a);var n=[0,1,2].map(function(i){return a.filter(function(x){return x===i;}).length;});
    var even=n.every(function(v){return v===6;});if(touched){if(J<=J_GOOD)M[0]=true;if(even&&J<=J_GOOD)M[1]=true;if(J<=J_BEST)M[2]=true;}
    board(S.querySelector('.board'),[['무리 안 거리 합',f2(J,3),J<=J_GOOD],['무리 크기',n.join(' · '),even],['기준',f2(J_GOOD,2)+' 이하',J<=J_GOOD]]);
    var s=sv(S,'.g1',420,330,'점 18개와 내가 놓은 중심 셋');var m=mapXY(60,20,280,280);axes(s,60,20,280,280,'머리색 밝기','실루엣 크기');
    KM_PTS.forEach(function(p,i){var c=m(p);el('circle',{cx:c[0],cy:c[1],r:6,fill:KM_COL[a[i]]},s);});cs.forEach(function(c,i){var p=m(c);el('rect',{x:p[0]-8,y:p[1]-8,width:16,height:16,fill:'#fff',stroke:KM_COL[i],'stroke-width':3,transform:'rotate(45 '+p[0]+' '+p[1]+')'},s);});
    var s2=sv(S,'.g2',300,330,'무리마다 평균 자리');var mm=means(KM_PTS,a,3,cs);mm.forEach(function(c,i){ktxt(s2,20,50+i*40,'무리 '+(i+1)+' 평균: ('+f2(c[0],2)+', '+f2(c[1],2)+')',{size:13,fill:KM_COL[i],weight:'bold'});});ktxt(s2,20,190,'힌트: 중심을 무리 평균 자리로 옮기면',{size:12});ktxt(s2,20,208,'거리 합이 줄어듭니다(1부 2단계).',{size:12});
    missions(S.querySelector('.missions'),M,touched);
    say(S.querySelector('.talk'),[['doctor','e10','박사','무리 안 거리 합 '+f2(J,3)+'. 가장 좋은 값은 약 0.100이다.'],['sia','e10','시아',even?'세 무리가 6장씩 고르게 나뉘었어요.':'한 무리에 점이 몰렸어요. 중심 하나를 빈 곳으로 옮겨 봐요.'],['fruitfly','e09','초파리','라벨 없이, 거리만으로 나누는 거야.']]);}
  wire(S,upd);upd();}
/* 압축 작업대: 정해진 점 개수 안에서 오차를 줄인다 */
function stPress(){var S=document.getElementById('press');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']').value;};var touched=false,M=[false,false,false],used={};
  function upd(e){if(e)touched=true;var bud=+q('budget'),n=+q('n'),me=q('method');var idx=me==='smart'?keepSmart(n):keepUniform(n);var err=polyErr(idx);var lim=bud<=8?0.04:0.025;var ok=n<=bud&&err<=lim;
    if(touched){used[me]=1;if(bud===12&&ok)M[0]=true;if(bud===8&&ok)M[1]=true;if(Object.keys(used).length===2)M[2]=true;}
    board(S.querySelector('.board'),[['남긴 점',n+' / 예산 '+bud,n<=bud],['복원 오차',f2(err,3)+' (기준 '+f2(lim,3)+' 이하)',err<=lim],['방법',me==='smart'?'튀어나온 곳 먼저':'고르게',true]]);
    var s=sv(S,'.g1',420,330,'원래 외곽선과 남긴 점으로 다시 이은 선');drawOutline(s,210,160,95,idx,me==='smart'?C.orange:C.blue,'');
    var s2=sv(S,'.g2',300,330,'오차 비교');[4,6,8,10,12,16,24].forEach(function(k,i){var eu=polyErr(keepUniform(k)),em=polyErr(keepSmart(k));var y=40+i*36;ktxt(s2,14,y,'점 '+k,{size:12});el('rect',{x:60,y:y-11,width:Math.min(220,eu*2000),height:8,fill:C.blue},s2);el('rect',{x:60,y:y-1,width:Math.min(220,em*2000),height:8,fill:C.orange},s2);});ktxt(s2,14,300,'파랑 = 고르게 · 주황 = 튀어나온 곳 먼저',{size:12});
    missions(S.querySelector('.missions'),M,touched);
    say(S.querySelector('.talk'),[['doctor','e10','박사','점 '+n+'개, 오차 '+f2(err,3)+'.'],['haru','e10','하루',err<=lim?'번 두 개가 살아 있어요!':'번이 뭉개졌어요. 남길 점을 바꿔 봐요.'],['fruitfly','e09','초파리','예산이 빠듯할수록 어느 점을 남기느냐가 전부야(2부 2단계).']]);}
  wire(S,upd);upd();}
/* 고정값 저울 */
function stFix(){var S=document.getElementById('fix');if(!S)return;var touched=false,M=[false,false,false];
  function upd(e){if(e)touched=true;var who=S.querySelector('[name=who]').value;var boxes=S.querySelectorAll('.ctl-me input[type=checkbox]');boxes.forEach(function(b,i){b.parentNode.lastChild.textContent=' '+CANDS[who][i][0];});
    var sel=[];boxes.forEach(function(b,i){if(b.checked)sel.push(i);});var R=fixScore(who,sel);if(touched&&R.good)M[{sia:0,haru:1,moa:2}[who]]=true;
    board(S.querySelector('.board'),[['고른 개수',sel.length+' / 3',sel.length===3],['다른 두 사람과 다름',R.uniq+' / '+sel.length,sel.length>0&&R.uniq===sel.length],['장면이 바뀌어도 남음',R.stab+' / '+sel.length,sel.length>0&&R.stab===sel.length]]);
    var s=sv(S,'.g1',420,200,'고른 고정값');sel.forEach(function(i,k){var c=CANDS[who][i];el('rect',{x:20,y:20+k*50,width:380,height:38,rx:8,fill:c[2]&&c[3]?'#eaf6ee':'#fdecea'},s);ktxt(s,34,44+k*50,c[0],{size:14,fill:C.ink,weight:'bold'});ktxt(s,390,44+k*50,(c[2]?'다름':'겹침')+' · '+(c[3]?'남음':'바뀜'),{size:12,anchor:'end',fill:c[2]&&c[3]?C.green:C.red});});
    var s2=sv(S,'.g2',300,200,'인물');el('circle',{cx:150,cy:90,r:50,fill:COL[who]},s2);lab(s2,150,170,NAME[who],{size:16});
    missions(S.querySelector('.missions'),M,touched);
    say(S.querySelector('.talk'),[['doctor','e10','박사',NAME[who]+'의 고정값 셋을 골라라. 다른 사람도 가진 것, 옷처럼 바뀌는 것은 약하다.'],['moa','e10','모아',R.good?'이 세 줄이면 어떤 장면에서도 '+NAME[who]+'예요!':'빨간 줄을 바꿔 봐요.']]);}
  wire(S,upd);upd();}
/* 알바 모집 데스크 */
function stHire(){var S=document.getElementById('hire');if(!S)return;var touched=false,M=[false,false,false],spots=[];
  function upd(e){if(e)touched=true;var x=+S.querySelector('[name=x]').value,y=+S.querySelector('[name=y]').value,hue=S.querySelector('[name=hue]').value,ex=S.querySelector('[name=extra]').value;var F=fitOf(x,y);var pass=F.rare&&F.apart&&F.inside;
    if(touched&&pass){M[0]=true;if(hue!=='none'&&ex!=='none')M[1]=true;if(!spots.some(function(p){return dist(p,[x,y])<0.15;}))spots.push([x,y]);if(spots.length>=2)M[2]=true;}
    board(S.querySelector('.board'),[['밀도(드문 곳)',f2(F.de,3)+' (0.5 미만)',F.rare],['가장 가까운 사람과 거리',f2(F.dmin,2)+' (0.25 이상)',F.apart],['시리즈 중심과 거리',f2(F.dc,2)+' (0.45 이하)',F.inside]]);
    var s=sv(S,'.g1',420,330,'밀도 지도 위 새 인물 자리');var m=mapXY(60,20,280,280);heat(s,m,280,280);axes(s,60,20,280,280,'머리색 밝기','실루엣 크기',1);MAPPTS.forEach(function(p){var c=m(p);el('circle',{cx:c[0],cy:c[1],r:p[2]==='staff'?3:8,fill:COL[p[2]],stroke:'#fff'},s);});
    spots.forEach(function(p){var c=m(p);el('circle',{cx:c[0],cy:c[1],r:6,fill:'none',stroke:C.green,'stroke-width':2},s);});var c=m([x,y]);el('circle',{cx:c[0],cy:c[1],r:10,fill:pass?C.green:C.red,stroke:'#fff','stroke-width':2},s);
    var pre=S.querySelector('.g2pre');var HUE={none:'',copper:'copper-orange',blue:'deep blue',green:'moss green',silver:'silver'},EXT={none:'',hoop:'ONE gold hoop earring on the RIGHT ear',glasses:'large round glasses',tie:'a red hair tie'};
    var size=y<0.35?'short, compact':y<0.65?'shoulder-length':'long, voluminous',bright=x<0.3?'dark':x<0.7?'medium-bright':'bright';
    pre.textContent='One-day part-timer (adult woman in her twenties). Hair: '+bright+(HUE[hue]?' '+HUE[hue]:'')+', '+size+'.'+(EXT[ex]?' Fixed accessory: '+EXT[ex]+'.':'')+' Must not look like Haru, Sia or Moa.';
    missions(S.querySelector('.missions'),M,touched);
    say(S.querySelector('.talk'),[['doctor','e10','박사',pass?'합격 자리다. 이 좌표를 공고 문장으로 옮겨라.':'아직이다. 빨간 줄을 보고 자리를 옮겨라.'],['noeul','e09','노을',pass?'여기라면 셋과 안 겹치면서 같은 연구실 사람 같아요!':'여기선 누군가랑 너무 닮았거나, 연구실 사람 같지 않아요.']]);}
  wire(S,upd);upd();}
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='개념 찾기 (예: 군집, 압축, 고정값)';inp.setAttribute('aria-label','지식 색인 검색');
  var TY={Concept:'개념',Method:'방법',Analogy:'비유',Application:'쓰임',OpenQuestion:'열린 질문'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+n.definition.ko).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?m.label.ko:'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+n.label.ko+'</b><span class="muted">'+n.label.en+'</span><div>'+n.definition.ko+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">이웃: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">설명 보러 가기 →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='실험을 불러오지 못했습니다.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();practice();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();
