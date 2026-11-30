/* ===================== 얼굴 엔진 — 비지도학습으로 실제로 그리기 =====================
   표정 아이콘 91장(7명 × 13장)을 이름표 없이 학습한 결과(ENG_RAW, build/make_engine.py가 만든다).
   주성분 분석 = 가장 단순한 오토인코더(선형): 그림 4800개 숫자 → 숫자 K개(줄이기) → 다시 그림(되살리기). */
var ENG=(function(R){function b64(s){var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u;}
  var D=R.N*R.N*3,m=b64(R.mean),q=new Int8Array(b64(R.comp).buffer),mean=new Float32Array(D),comp=new Float32Array(R.K*D),i,k;
  for(i=0;i<D;i++)mean[i]=m[i]/255;for(k=0;k<R.K;k++)for(i=0;i<D;i++)comp[k*D+i]=q[k*D+i]*R.sc[k];
  return {N:R.N,K:R.K,D:D,n:R.n,err:R.err,mean:mean,comp:comp,codes:R.codes,lab:R.lab,name:R.name,ev:R.ev};})(ENG_RAW);
var ENG_WHO=['doctor','fruitfly','haru','jupanbot','moa','noeul','sia'];
/* 되살리기: 숫자 z의 앞 k개로 그림을 만든다 */
function engDecode(z,k){var D=ENG.D,o=new Float32Array(D),i,j;k=Math.min(k==null?ENG.K:k,ENG.K,z.length);for(i=0;i<D;i++)o[i]=ENG.mean[i];
  for(j=0;j<k;j++){var c=z[j];if(!c)continue;var b=j*D;for(i=0;i<D;i++)o[i]+=c*ENG.comp[b+i];}return o;}
var ENG_CACHE={};
function engURL(z,k){var key=z.map(function(v){return v.toFixed(3);}).join(',')+'|'+k;if(ENG_CACHE[key])return ENG_CACHE[key];
  var px=engDecode(z,k),N=ENG.N,cv=document.createElement('canvas');cv.width=N;cv.height=N;var ctx=cv.getContext('2d'),im=ctx.createImageData(N,N);
  for(var p=0;p<N*N;p++){im.data[p*4]=clamp(px[p*3]*255,0,255);im.data[p*4+1]=clamp(px[p*3+1]*255,0,255);im.data[p*4+2]=clamp(px[p*3+2]*255,0,255);im.data[p*4+3]=255;}
  ctx.putImageData(im,0,0);var u=cv.toDataURL();if(Object.keys(ENG_CACHE).length>400)ENG_CACHE={};ENG_CACHE[key]=u;return u;}
/* 원래 그림(40×40)과 숫자 k개로 되살린 그림의 평균 차이(0~1). 학습 때 미리 재 둔 값 */
function engErr(i,k){return ENG.err[i][Math.min(k,ENG.K)];}
/* 3D 지도 좌표: 앞 세 축을 같은 배율로 0~1 안에 넣는다(거리 비율을 지키려고 배율은 하나만 쓴다) */
var ENG_3D=(function(){var lo=[9,9,9],hi=[-9,-9,-9];ENG.codes.forEach(function(z){for(var j=0;j<3;j++){lo[j]=Math.min(lo[j],z[j]);hi[j]=Math.max(hi[j],z[j]);}});
  var r=Math.max(hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]);return {lo:lo,hi:hi,r:r,to:function(z){return [0,1,2].map(function(j){return 0.5+(z[j]-(lo[j]+hi[j])/2)/r*0.9;});},
  from:function(p){return [0,1,2].map(function(j){return (p[j]-0.5)/0.9*r+(lo[j]+hi[j])/2;});}};})();
/* 이름표 없는 k-평균: 정해진 난수로 시작점을 여러 번 골라 보고 거리 합이 가장 작은 결과를 쓴다(이름표는 쓰지 않는다) */
function engSq(a,b){var s=0;for(var j=0;j<a.length;j++)s+=(a[j]-b[j])*(a[j]-b[j]);return s;}
function engStarts(dim,k,tries){var r=rng(5),Z=ENG.codes,out=[];for(var t=0;t<tries;t++){var pick=[];while(pick.length<k){var i=Math.floor(r()*Z.length);if(pick.indexOf(i)<0)pick.push(i);}out.push(pick.map(function(i){return Z[i].slice(0,dim);}));}return out;}
function engRun(dim,cs,max){var Z=ENG.codes.map(function(z){return z.slice(0,dim);});
  function asg(){return Z.map(function(z){var b=0,bd=1e9;cs.forEach(function(c,i){var d=engSq(z,c);if(d<bd){bd=d;b=i;}});return b;});}
  var a=asg(),it=0;while(it<(max==null?100:max)){var nc=cs.map(function(c,i){var g=Z.filter(function(z,j){return a[j]===i;});if(!g.length)return c;return c.map(function(v,j){return g.reduce(function(s,z){return s+z[j];},0)/g.length;});});
    var moved=nc.some(function(c,i){return engSq(c,cs[i])>1e-12;});cs=nc;a=asg();it++;if(!moved)break;}
  return {a:a,cs:cs,it:it,J:Z.reduce(function(s,z,i){return s+engSq(z,cs[a[i]]);},0)};}
function engKM(dim,k,tries){var best=null,bs=null;engStarts(dim,k,tries||60).forEach(function(st){var r=engRun(dim,st.map(function(c){return c.slice();}));if(!best||r.J<best.J){best=r;bs=st;}});best.start=bs;best.hit=engHit(best.a,k);return best;}
function engHit(a,k){var h=0;for(var c=0;c<k;c++){var cnt={};a.forEach(function(x,j){if(x===c)cnt[ENG.lab[j]]=(cnt[ENG.lab[j]]||0)+1;});var mx=0;for(var w in cnt)mx=Math.max(mx,cnt[w]);h+=mx;}return h;}
/* 무리 평균 얼굴: 무리에 든 그림들의 숫자 K개를 평균 내 되살린다 */
function engCenter(a,c){var g=ENG.codes.filter(function(z,j){return a[j]===c;});if(!g.length)return null;var o=[];for(var j=0;j<ENG.K;j++)o.push(g.reduce(function(s,z){return s+z[j];},0)/g.length);return o;}
