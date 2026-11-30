# -*- coding: utf-8 -*-
"""본문 '숫자로 한 번 해 보기'·퀴즈 숫자, 실험 데이터에서 나온 숫자(Node로 js_panels.js 계산), 평가 점수를 검산한다. python3 build/check_numbers.py"""
import sys, os, math, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6
from content_c import P7
from content_make import MAKE
from make_requests import ITEMS
HERE = os.path.dirname(os.path.abspath(__file__))
ok = True
def chk(name, got, want, tol=0.01):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    print(("OK " if good else "XX "), name, round(got, 4), "기대", want)
d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
H, Si, M = (0.55, 0.7), (0.08, 0.3), (0.8, 0.55)
# 1부
chk("1-1 하루↔모아", d(H, M), 0.29); chk("1-1 하루↔시아", d(H, Si), 0.62); chk("1-1 가발 하루↔모아", d((0.9, 0.7), (0.9, 0.55)), 0.15); chk("1-1 퀴즈", math.hypot(0.3, 0.4), 0.5)
chk("1-2 가로 평균", (0.2 + 0.4 + 0.3) / 3, 0.3); chk("1-2 세로 평균", (0.4 + 0.6 + 0.8) / 3, 0.6); chk("1-2 퀴즈", (0.1 + 0.3) / 2, 0.2)
chk("1-3 퀴즈", 45 / 50, 0.9)
hue = lambda a, b: min(abs(a - b), 360 - abs(a - b))
chk("1-4 330·35", hue(330, 35), 65, 0); chk("1-4 330·220", hue(330, 220), 110, 0); chk("1-4 220·35", hue(220, 35), 175, 0); chk("1-4 퀴즈", hue(10, 350), 20, 0)
# 2부
chk("2-1 12/72", 12 / 72, 0.17); chk("2-1 24/72", 24 / 72, 0.33); chk("2-1 퀴즈", 18 / 72, 0.25)
chk("2-3 26", 13 * 2, 26, 0); chk("2-3 786432", 512 * 512 * 3, 786432, 0); chk("2-3 3만", 786432 / 26, 30247, 1); chk("2-3 퀴즈", 15 * 2, 30, 0)
chk("2-4 예", 30 / 600, 0.05); chk("2-4 퀴즈", 20 / 400, 0.05)
# 3부
chk("3-2 분산", (4 + 0 + 4) / 3, 2.67); chk("3-2 분산2", (1 + 0 + 1) / 3, 0.67); chk("3-2 퀴즈", (1 + 1 + 1 + 1) / 4, 1)
EIG = [3.1, 1.9, 1.2, 0.7, 0.5, 0.3, 0.2, 0.1]
chk("3-4 합", sum(EIG), 8.0); chk("3-4 둘", sum(EIG[:2]) / 8, 0.625, 0.0005); chk("3-4 셋", sum(EIG[:3]) / 8, 0.775, 0.0005); chk("3-4 넷", sum(EIG[:4]) / 8, 0.863, 0.001); chk("3-4 퀴즈", (4 + 2) / 8, 0.75)
# 4부
chk("4-1 0.5", 0.2 + 0.5 * 0.8, 0.6); chk("4-1 0.25", 0.2 + 0.25 * 0.8, 0.4); chk("4-1 앞머리", 0.8 + 0.5 * (-0.5), 0.55); chk("4-1 퀴즈", 0.4 + 0.25 * 0.4, 0.5)
chk("4-3 퀴즈", 1 + 0.5 * 0.3, 1.15)
chk("4-4 다섯", 1 / 4, 0.25); chk("4-4 넷", 1 / 3, 0.333, 0.001); chk("4-4 고르지 않은 1", (1 / 3) ** 0.4, 0.64); chk("4-4 고르지 않은 2", (2 / 3) ** 0.4, 0.85); chk("4-4 퀴즈", 1 / 5, 0.2)
# 5부 — 요청서 12장 (js_panels.js TX와 같은 표)
TX = [["앞치마", "먼지떨이", "머리띠", "긴 드레스"], ["앞치마", "찻잔", "머리띠", "긴 드레스"], ["앞치마", "먼지떨이", "머리띠"], ["앞치마", "찻잔", "긴 드레스"], ["우비", "우산", "장화"], ["우비", "장화"], ["우산", "장화", "모자"], ["우비", "우산"], ["조끼", "이름표", "스캐너", "모자"], ["조끼", "이름표", "스캐너"], ["조끼", "이름표", "모자"], ["앞치마", "이름표", "스캐너"]]
sup = lambda *a: sum(1 for t in TX if all(x in t for x in a)) / len(TX)
conf = lambda a, b: sup(a, b) / sup(a)
lift = lambda a, b: conf(a, b) / sup(b)
chk("5-1 앞치마", sup("앞치마"), 0.42); chk("5-1 이름표", sup("이름표"), 0.33); chk("5-1 앞치마·머리띠", sup("앞치마", "머리띠"), 0.25); chk("5-1 퀴즈", 6 / 20, 0.3)
chk("5-2 앞치마→머리띠", conf("앞치마", "머리띠"), 0.6); chk("5-2 머리띠→앞치마", conf("머리띠", "앞치마"), 1.0); chk("5-2 조끼→이름표", conf("조끼", "이름표"), 1.0); chk("5-2 퀴즈", 2 / 8, 0.25)
chk("5-3 앞치마→머리띠", lift("앞치마", "머리띠"), 2.4); chk("5-3 조끼→이름표", lift("조끼", "이름표"), 3.0); chk("5-3 앞치마→이름표", lift("앞치마", "이름표"), 0.6); chk("5-3 퀴즈", 0.5 / 0.25, 2)
# 6부
D8 = [0.1, 0.12, 0.1, 0.08, 0.1, 0.1, 0.1, 0.5]; mean = sum(D8) / 8
chk("6-2 평균", mean, 0.15); chk("6-2 8컷", 0.5 / mean, 3.33); chk("6-2 2컷", 0.12 / mean, 0.8); chk("6-2 퀴즈", 0.6 / 0.2, 3)
# 7부
chk("7-1 폭", math.exp(-0.5), 0.61); chk("7-1 두 폭", math.exp(-2), 0.14)
chk("7-4 노을↔모아", d((0.62, 0.12), M), 0.47); chk("7-4 노을↔중심", d((0.62, 0.12), (0.48, 0.52)), 0.42); chk("7-4 구석↔중심", d((0.98, 0.02), (0.48, 0.52)), 0.71)

# 실험 패널이 실제로 내는 숫자 (Node로 js_panels.js 계산)
js = r"""
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}function rad(d){return d*Math.PI/180;}function lerp(a,b,t){return a+(b-a)*t;}
var src=require('fs').readFileSync(process.argv[1],'utf8');eval(src.replace(/P\.[a-z0-9_]+=function/g,'var _x=function'));
function km(st,k){var cs=KM_START[st].slice(0,k).map(function(c){return c.slice();}),a=assign(KM_PTS,cs);for(var i=0;i<20;i++){cs=means(KM_PTS,a,k,cs);a=assign(KM_PTS,cs);}return [inertia(KM_PTS,cs,a),[0,1,2].map(function(i){return a.filter(function(x){return x===i;}).length;})];}
console.log(JSON.stringify({km_good:km('good',3),km_bad:km('bad',3),
 iou:[silIoU('haru','sia',{}),silIoU('haru','moa',{}),silIoU('sia','moa',{})],iou_plain_hm:silIoU('haru','moa',{plain:1}),iou_same:silIoU('haru','sia',{plain:1,same:1}),
 u8:polyErr(keepUniform(8)),s8:polyErr(keepSmart(8)),u12:polyErr(keepUniform(12)),s12:polyErr(keepSmart(12)),u24:polyErr(keepUniform(24)),
 g8:errGrid(keepUniform(8)).rate,g12:errGrid(keepUniform(12)).rate,g24:errGrid(keepUniform(24)).rate,
 acc_scene:acc([4,5,6,7]),acc_stable:acc([0,1,2,3]),best:bestAng(),var0:projVar(0),
 dens_noeul:dens(0.62,0.12),dens_mid:dens(0.3,0.5),dens_haru:dens(0.55,0.7),fit:fitOf(0.62,0.12)}));
"""
r = json.loads(subprocess.run(["node", "-e", js, os.path.join(HERE, "js_panels.js")], capture_output=True, text=True, check=True).stdout)
chk("1-2 좋은 시작 거리 합", r["km_good"][0], 0.100, 0.001); good = r["km_good"][1] == [6, 6, 6]; ok &= good; print("OK " if good else "XX ", "1-2 6·6·6", r["km_good"][1])
chk("1-2 나쁜 시작 거리 합", r["km_bad"][0], 0.566, 0.001); good = sorted(r["km_bad"][1]) == [2, 4, 12]; ok &= good; print("OK " if good else "XX ", "1-2 2·4·12", r["km_bad"][1])
chk("1-3 장식 있을 때 최대 겹침", max(r["iou"]), 0.83); chk("1-3 장식 없을 때 하루↔모아", r["iou_plain_hm"], 0.91); chk("1-3 모두 같게", r["iou_same"], 1.0)
chk("2-1 고르게 12", r["u12"], 0.033, 0.0006); chk("2-1 고르게 24", r["u24"], 0.014, 0.0006)
chk("2-2 고르게 8", r["u8"], 0.074, 0.0006); chk("2-2 먼저 8", r["s8"], 0.040, 0.0006)
chk("2-4 오차 8", r["g8"] * 100, 15.6, 0.06); chk("2-4 오차 12", r["g12"] * 100, 4.5, 0.06); chk("2-4 오차 24", r["g24"] * 100, 1.5, 0.06)
chk("3-1 바뀌는 특징만", r["acc_scene"], 0.42); chk("3-1 남는 특징만", r["acc_stable"], 1.0)
chk("3-2 최대 각도", r["best"][0], 29, 0); chk("3-2 최대 분산", r["best"][1], 0.80); chk("3-2 0° 분산(0.6대)", r["var0"], 0.62)
chk("7-1 노을 밀도", r["dens_noeul"], 0.004, 0.0006); chk("7-1 가운데 밀도", r["dens_mid"], 0.41); chk("7-1 하루 밀도", r["dens_haru"], 6.67)
good = r["fit"]["rare"] and r["fit"]["apart"] and r["fit"]["inside"]; ok &= good; print("OK " if good else "XX ", "7-4 노을 합격")

# 3D 지도 (js_space3d.js)
js3 = r"""
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}function rad(d){return d*Math.PI/180;}function lerp(a,b,t){return a+(b-a)*t;}var P={};var fs_=require('fs');eval(fs_.readFileSync(process.argv[2],'utf8')+fs_.readFileSync(process.argv[3],'utf8')+fs_.readFileSync(process.argv[1],'utf8'));
var k=['pca','color','thin'];console.log(JSON.stringify({keep:k.map(function(m){return spKeep(SP_PTS,m);}),acc:k.map(function(m){return spAcc(SP_PTS,m);}),J:[0,1,2].map(function(n){return spRun(n).J;}),n2:[0,1,2].map(function(i){return spRun(2).a.filter(function(x){return x===i;}).length;}),
 hit:SP_PTS.every(function(q,j){return ['haru','sia','moa'][spRun(5).a[j]]===q.g;}),odd:(function(o){function d2(a,b){return Math.hypot(a[0]-b[0],a[1]-b[1]);}function d3(a,b){return Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);}return [d2(o,SP_C.haru),d2(o,SP_C.moa),d3(o,SP_C.haru),d3(o,SP_C.moa)];})([0.68,0.62,0.85])}));
"""
r3 = json.loads(subprocess.run(["node", "-e", js3, os.path.join(HERE, "js_space3d.js"), os.path.join(HERE, "js_engine_data.js"), os.path.join(HERE, "js_engine.js")], capture_output=True, text=True, check=True).stdout)
chk("3D 가장 넓은 면 99%", round(r3["keep"][0] * 100), 99, 0); chk("3D 정면 지도 55%", round(r3["keep"][1] * 100), 55, 0); chk("3D 가장 좁은 면 10%", round(r3["keep"][2] * 100), 10, 0)
chk("3D 무리 맞힘 22·22·16", r3["acc"][0] * 10000 + r3["acc"][1] * 100 + r3["acc"][2], 222216, 0)
eng = r"""
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
var fs=require('fs');eval(fs.readFileSync(process.argv[1],'utf8')+fs.readFileSync(process.argv[2],'utf8'));
console.log(JSON.stringify({hit:[3,8,16,24].map(function(d){return engKM(d,7).hit;}),n:ENG.n,ev3:ENG.ev[0]+ENG.ev[1]+ENG.ev[2]}));
"""
re_ = json.loads(subprocess.run(["node", "-e", eng, os.path.join(HERE, "js_engine_data.js"), os.path.join(HERE, "js_engine.js")], capture_output=True, text=True, check=True).stdout)
good = re_["hit"] == [75, 79, 85, 76] and re_["n"] == 91; ok &= good; print("OK " if good else "XX ", "엔진 무리 맞힘 축3·8·16·24 = 75·79·85·76 / 91", re_["hit"])
# 평가 점수 합계가 박사의 말과 같은가
for P in (P1, P2, P3, P4, P5, P6, P7):
    J = P["judge"]; sa, sb = sum(J["a"][1]), sum(J["b"][1]); txt = J["result"][0][2]
    good = f"초파리 {sb} : 주판봇 {sa}" in txt; ok &= good
    print(("OK " if good else "XX "), P["no"], "부 평가", sb, ":", sa)
    for s in P["steps"]:
        q = s["quiz"]; good = 0 <= q[2] < len(q[1]); ok &= good
        if not good: print("XX 퀴즈 정답 번호", P["no"], s["id"])
        good = any(it["key"] == s["img"] for it in ITEMS); ok &= good
        if not good: print("XX 그림 키 없음", s["img"])
for no in range(1, 8):
    good = len(MAKE[no]) == 2; ok &= good
    print(("OK " if good else "XX "), no, "부 직접 만들기", len(MAKE[no]))
good = len(ITEMS) >= 74; ok &= good; print("OK " if good else "XX ", "그림 수", len(ITEMS), "(받은 그림 74장 이상)")
print("전체 통과" if ok else "검산 실패"); sys.exit(0 if ok else 1)
