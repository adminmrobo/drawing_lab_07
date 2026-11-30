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
function space3d(h,opt){var AX=opt.axes||SP_AX;var narrow=(h.clientWidth||640)<520,W=narrow?400:640,H=narrow?440:440;h.innerHTML='';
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
    var o=pr([0,0,0]),fs=narrow?13:12;[[[1.1,0,0],AX[0]+' →','start'],[[0,1.12,0],'↑ '+AX[1],'start'],[[0,0,1.12],AX[2]+' →','middle']].forEach(function(t){var q=pr(t[0]);if(Math.hypot(q[0]-o[0],q[1]-o[1])<=45)return;var dx=t[1].charAt(0)==='↑'?-8:0;if(t[2]==='start')dx=Math.max(dx,6-q[0]);api.text(t[0],t[1],{dx:dx,size:fs,fill:C.navy,weight:'bold',anchor:t[2]});});}
  function render(){while(g.firstChild)g.removeChild(g.firstChild);frame();var D=opt.draw(api)||[];
    D.forEach(function(d){var q=pr(d.p);if(d.drop){var f=pr([d.p[0],0,d.p[2]]);el('line',{x1:q[0],y1:q[1],x2:f[0],y2:f[1],stroke:'#aab4be','stroke-dasharray':'2 3'},g);el('ellipse',{cx:f[0],cy:f[1],rx:3.2*f[3],ry:1.6*f[3],fill:'#c3cbd3'},g);}d._q=q;});
    D.sort(function(a,b){return b._q[2]-a._q[2];}).forEach(function(d){var q=d._q,r=(d.r||6)*q[3];
      if(d.img){var w=(narrow?30:36)*q[3]*(d.k||1);el('rect',{x:q[0]-w/2-2.5,y:q[1]-w/2-2.5,width:w+5,height:w+5,rx:4,fill:d.fill,opacity:d.op==null?1:d.op},g);
        var im=el('image',{x:q[0]-w/2,y:q[1]-w/2,width:w,height:w,preserveAspectRatio:'xMidYMid slice',opacity:d.op==null?1:d.op},g);var src=d.img.indexOf('engine/')===0?'assets/'+d.img+'.webp':'assets/thumb/'+d.img+'.webp';im.setAttribute('href',src);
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

/* 1부: 얼굴 엔진이 배운 지도 — 아이콘 91장을 쏟아 놓고 → 엔진이 잰 숫자로 제자리에 놓고 → 이름표 없이 무리 짓고 → 무리 평균 얼굴 보기 */
var EP=ENG.codes.map(function(z){return ENG_3D.to(z);});
var EP_PILE=(function(){var r=rng(11);return EP.map(function(){return [0.3+r()*0.4,0.02+r()*0.16,0.3+r()*0.4];});})();
var EP_K=7,EP_START=engKM(3,EP_K).start.map(function(c){return ENG_3D.to(c);});
function epAssign(cs){return EP.map(function(p){var b=0,bd=9;cs.forEach(function(c,i){var d=d3(p,c);if(d<bd){bd=d;b=i;}});return b;});}
function epMeans(a,cs){return cs.map(function(c,i){var g=EP.filter(function(p,j){return a[j]===i;});if(!g.length)return c;return [0,1,2].map(function(t){return g.reduce(function(s,p){return s+p[t];},0)/g.length;});});}
function epJ(a,cs){return EP.reduce(function(s,p,i){var d=d3(p,cs[a[i]]);return s+d*d;},0);}
var EP_COL=['#2458d6','#e8590c','#0f8f84','#9c36b5','#c9302c','#b08900','#5c6b7a'];
P.p1_space=function(h){var c=ctl(h),it=0,cs=EP_START.map(function(x){return x.slice();}),a=epAssign(cs),ph='pile',u=0,gt=0;
  function lerp3(x,y,t){return [lerp(x[0],y[0],t),lerp(x[1],y[1],t),lerp(x[2],y[2],t)];}
  function pos(i){var b=lerp3(EP_PILE[i],EP[i],u);return gt?lerp3(b,cs[a[i]],gt*0.6):b;}
  function anim(set,cb){if(RM){set(1);sp.render();cb&&cb();return;}var t0=null;function f(ts){if(t0==null)t0=ts;var k=clamp((ts-t0)/900,0,1),e=k*k*(3-2*k);set(e);sp.render();if(k<1)requestAnimationFrame(f);else cb&&cb();}requestAnimationFrame(f);}
  function placed(cb){if(ph!=='pile'){cb&&cb();return;}ph='moving';tell();anim(function(e){u=e;},function(){ph='placed';tell();cb&&cb();});}
  function tell(){var o=out(h);if(ph!=='placed'){o.innerHTML=ph==='pile'?'표정 그림 91장이 이름표 없이 한 더미로 쌓여 있습니다. <b>‘엔진으로 재서 놓기’</b>를 눌러 보세요.':'엔진이 그림마다 숫자 세 개(축 1·2·3)를 재서 그 자리로 옮기는 중입니다…';return;}
    var nx=epMeans(a,cs),moved=cs.some(function(x,i){return d3(x,nx[i])>1e-9;}),n=[];for(var q=0;q<EP_K;q++)n.push(a.filter(function(x){return x===q;}).length);
    o.innerHTML='반복 <b>'+it+'번</b> · 깃발까지 거리 제곱의 합 <b>'+f2(epJ(a,cs),3)+'</b> · 무리 크기 '+n.join('·')+' · 실제 인물과 맞는 그림 <b>'+engHit(a,EP_K)+'/'+ENG.n+'</b><br>'+
      (gt?'무리마다 깃발 쪽으로 그림을 모아 보여 줍니다. 보기 좋게 당긴 것이고, 엔진이 잰 숫자는 그대로입니다.':moved?'아직 깃발이 움직입니다. ‘한 걸음’을 더 눌러 보세요.':'깃발이 멈췄습니다. 축 세 개만으로도 그림 대부분이 인물별로 모였습니다. 같은 메이드복을 입은 시아와 모아가 서로 섞이는 것이 보입니다. 아래 ‘엔진실’에서 축을 늘려 보세요.');}
  var sp=space3d(h,{label:'얼굴 엔진이 배운 세 축 공간에 표정 그림 91장 놓기',axes:['축 1 (사람 얼굴 ↔ 기계 얼굴)','축 2 (차가운 색 ↔ 주황색)','축 3 (밝은 갈색 ↔ 짙은 색)'],draw:function(){var dot=rv(h,'dot'),pile=ph!=='placed';
    var D=EP.map(function(p,i){return {p:pos(i),img:dot?null:'engine/'+ENG.name[i],k:0.8,fill:pile?'#c3cbd3':EP_COL[a[i]],r:5,drop:!pile||u>0.5};});
    if(!pile&&!gt)cs.forEach(function(x,i){D.push({p:x,fill:EP_COL[i],shape:'flag',r:8});});return D;}});
  c.querySelectorAll('[data-a]').forEach(function(b){b.addEventListener('click',function(){var A=b.dataset.a;
    if(A==='place')placed();
    if(A==='step'){gt=0;placed(function(){cs=epMeans(a,cs);a=epAssign(cs);it++;sp.render();tell();});}
    if(A==='group')placed(function(){for(var i=0;i<50;i++){cs=epMeans(a,cs);a=epAssign(cs);}it=Math.max(it,1);anim(function(e){gt=e;},tell);});
    if(A==='reset'){gt=0;u=0;ph='pile';it=0;cs=EP_START.map(function(x){return x.slice();});a=epAssign(cs);sp.render();tell();}});});
  allIn(h,function(){sp.render();tell();});sp.render();tell();};

/* 1부 엔진실: 이름표 없이 무리 짓고, 무리마다 평균 얼굴을 엔진으로 그린다 */
P.p1_engine=function(h){var s=null;function draw(){var k=+rv(h,'k'),dim=+rv(h,'dim'),R=engKM(dim,k),nar=(h.clientWidth||640)<520,W=nar?360:640,cols=Math.min(k,nar?3:5),rows=Math.ceil(k/cols),cw=W/cols,H=rows*170+10;
    h.innerHTML='';s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: 무리마다 엔진이 그린 평균 얼굴'},h);
    for(var q=0;q<k;q++){var x=(q%cols)*cw+cw/2,y=Math.floor(q/cols)*170+10,z=engCenter(R.a,q),mem=[];R.a.forEach(function(v,j){if(v===q)mem.push(j);});
      if(z){var im=el('image',{x:x-50,y:y,width:100,height:100},s);im.setAttribute('href',engURL(z,ENG.K));el('rect',{x:x-50,y:y,width:100,height:100,fill:'none',stroke:EP_COL[q%7],'stroke-width':3,rx:6},s);}
      ktxt(s,x,y+118,'그림 '+mem.length+'장',{size:13,anchor:'middle',weight:'bold',fill:C.ink});
      mem.slice(0,5).forEach(function(j,t){var m=el('image',{x:x-50+t*20,y:y+126,width:20,height:20},s);m.setAttribute('href','assets/engine/'+ENG.name[j]+'.webp');});}
    out(h).innerHTML='축 <b>'+dim+'개</b>로 무리 <b>'+k+'개</b> · 실제 인물과 맞는 그림 <b>'+R.hit+'/'+ENG.n+'</b> · 반복 '+R.it+'번<br>'+
      '네모 안의 얼굴은 원래 그림이 아닙니다. 무리에 든 그림들의 숫자를 평균 내어 엔진이 <b>새로 그린</b> 평균 얼굴입니다. 아래 작은 그림은 그 무리에 든 그림 몇 장입니다.'+
      (dim===24?' 축을 다 쓰면 오히려 덜 맞습니다. 뒤쪽 축에는 표정 같은 작은 차이가 섞여 인물 구별을 흐리기 때문입니다.':'');}
  allIn(h,draw);draw();};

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
