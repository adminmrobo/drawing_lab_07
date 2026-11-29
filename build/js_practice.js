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
