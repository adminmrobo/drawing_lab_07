# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 07 · 비지도학습 편 — 페이지 빌드.
python3 build/build.py 로 index.html, 01~07 페이지, practice/index.html 을 다시 만든다.
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6
from content_c import P7
from content_make import MAKE
from make_requests import PROMPTS, ITEM, ITEMS, ATTACH_OF
from img_notes import ALT, MAKE_RES, HELD
from ui import R, S, CB

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-11-30"
SITE = "https://adminmrobo.github.io/drawing_lab_07/"
PREV_SITE = "https://adminmrobo.github.io/drawing_lab_06/"
CONTI_SITE = "https://adminmrobo.github.io/drawing_lab_05/"
CLOTH_SITE = "https://adminmrobo.github.io/structure_first_drawing_lab_01/"
FIRST_SITE = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
REPO = "https://github.com/adminmrobo/drawing_lab_07"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "구조 먼저 그리기 연구실 07 · 비지도학습 편"
E = html.escape
PARTS = [P1, P2, P3, P4, P5, P6, P7]

CH = {
 "doctor": ("박사", "해설 · 감독. 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "모델(2부·1·5·6부) + 수식 상자 담당. 정수리 번 정확히 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "인턴1 · 모델(3부·1·5·6부). 흑발, 머리 장식 없음, 회색 눈"),
 "moa": ("모아", "인턴2 · 모델(4부·1·5·6부). 흰 프릴 머리띠 하나와 왼쪽 귀 위 흰 리본"),
 "noeul": ("노을", "일일 알바 · 모델(7부). 짧은 구리빛 울프컷, 오른쪽 귀 금귀걸이 하나, 초록 눈, 주근깨"),
 "jupanbot": ("주판봇", "화가 A. 이름표·낱말 하나로 서두른다 — 흔한 실수 담당"),
 "fruitfly": ("초파리 연구원", "화가 B. 라벨 없이 재 보자고 한다. \"이걸 눌러 봐\""),
 "x1": ("X1", "평가단. 읽히는지 본다"),
 "x2": ("X2", "평가단. 원리를 본다"),
 "x3": ("X3", "평가단. 자연스러움을 본다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "noeul": "noeul", "x1": "x", "x2": "x", "x3": "x"}

ABBR = [("비지도학습", "정답 이름표(라벨) 없이 데이터만 보고 그 안의 구조(무리, 핵심 축, 드문 곳)를 찾는 학습. 이름표를 주고 배우게 하는 지도학습과 짝을 이룬다"),
        ("특징", "그림이나 인물을 숫자로 적은 값. 이 편에서는 머리색 밝기, 머리 실루엣 크기 같은 예시 값"),
        ("거리", "두 점이 얼마나 떨어졌나. √((x₁ − x₂)² + (y₁ − y₂)²)"),
        ("군집화·k-평균", "가까운 것끼리 무리 짓기. k-평균은 중심 k개를 평균 자리로 옮기며 나눈다"),
        ("실루엣", "인물을 검게 칠했을 때의 모양. 겹침 비율 = 겹친 넓이 ÷ 합친 넓이"),
        ("오토인코더", "입력을 작게 줄였다가(인코더) 다시 되살리는(디코더) 모델. 되살린 것이 원래와 같은지로 배운다"),
        ("병목·잠재 공간", "오토인코더 가운데의 좁은 통로와, 그 안의 작은 숫자 묶음이 놓이는 공간"),
        ("복원 오차", "되살린 것과 원래 것의 차이"),
        ("차원 축소·주성분", "특징을 적은 축으로 줄이기. 주성분은 데이터가 가장 많이 퍼진 방향"),
        ("분산", "평균에서 떨어진 거리 제곱의 평균. 퍼짐의 크기"),
        ("외형 고정값", "옷·장면이 바뀌어도 지켜야 할 인물의 특징 몇 줄(개수·방향·'없음'까지)"),
        ("보간", "두 상태 사이를 비율 t로 잇기. 섞은 값 = A + t × (B − A)"),
        ("연관 규칙", "함께 나오는 것을 세는 규칙. 지지도·신뢰도·향상도"),
        ("이상치", "무리에서 동떨어진 점. 여러 컷에서는 고정값이 어긋난 '튀는 컷'"),
        ("평균 해시(지문)", "그림을 8×8로 줄여 평균보다 밝으면 1로 적은 64자리. 중복 그림 찾기에 쓴다"),
        ("밀도 추정", "점마다 작은 언덕을 쌓아 빽빽한 곳과 드문 곳을 재는 방법"),
        ("부분 수정(인페인팅)", "칠한 영역만 다시 그리고 나머지는 그대로 두는 AI 기능")]

KG = [
 ("concept/unsupervised", "Concept", "비지도학습", "Unsupervised learning", "index.html", "#pairs", "라벨 없이 데이터의 구조를 찾는 학습"),
 ("concept/feature-distance", "Concept", "특징 거리", "Feature distance", "01_cluster.html", "#s1", "거리 = √((x₁ − x₂)² + (y₁ − y₂)²), 가까우면 닮음"),
 ("method/kmeans", "Method", "k-평균", "k-means clustering", "01_cluster.html", "#s2", "가까운 중심에 붙이고 중심을 평균으로 옮기기를 반복"),
 ("method/silhouette", "Method", "실루엣 테스트", "Silhouette test", "01_cluster.html", "#s3", "겹침 비율 = 겹친 넓이 ÷ 합친 넓이"),
 ("method/key-color", "Method", "대표색 나누기", "Key color separation", "01_cluster.html", "#s4", "색 차이 = min(|A − B|, 360 − |A − B|), 60° 이상"),
 ("method/encoder", "Method", "줄이기(인코더)", "Encoding", "02_autoencoder.html", "#s1", "압축률 = 남긴 점 ÷ 원래 점"),
 ("concept/bottleneck", "Concept", "병목", "Bottleneck", "02_autoencoder.html", "#s2", "좁을수록 무엇을 남기느냐가 결과를 가른다"),
 ("method/pose-decode", "Method", "골격에서 되살리기", "Decoding from a pose skeleton", "02_autoencoder.html", "#s3", "골격 13점 = 숫자 26개로 자세를 정한다"),
 ("concept/recon-error", "Concept", "복원 오차 지도", "Reconstruction error map", "02_autoencoder.html", "#s4", "오차 비율 = 한쪽만 칠해진 넓이 ÷ 원래 넓이"),
 ("concept/feature-select", "Concept", "특징 고르기", "Feature selection", "03_reduce.html", "#s1", "장면마다 바뀌는 특징은 인물을 흔든다"),
 ("method/pca", "Method", "주성분", "Principal component", "03_reduce.html", "#s2", "분산이 가장 큰 방향"),
 ("method/fixed-values", "Method", "외형 고정값 세 줄", "Three fixed traits", "03_reduce.html", "#s3", "다름 · 남음 · 서로 다른 축"),
 ("concept/explained", "Concept", "누적 설명력", "Cumulative explained variance", "03_reduce.html", "#s4", "앞 k개 합 ÷ 전체 합"),
 ("method/interpolation", "Method", "보간", "Interpolation", "04_interp.html", "#s1", "섞은 값 = A + t × (B − A)"),
 ("method/one-axis", "Method", "한 축만 바꾸기", "Changing one axis", "04_interp.html", "#s2", "비교표는 바뀐 축이 하나여야 한다"),
 ("method/expression-path", "Method", "표정의 방향", "Expression direction", "04_interp.html", "#s3", "눈썹·눈·입을 같은 t로 옮긴다"),
 ("method/equal-steps", "Method", "같은 간격", "Equal steps", "04_interp.html", "#s4", "간격 = (끝 − 처음) ÷ (단계 수 − 1)"),
 ("concept/support", "Concept", "지지도", "Support", "05_rules.html", "#s1", "A가 든 요청서 ÷ 전체"),
 ("concept/confidence", "Concept", "신뢰도", "Confidence", "05_rules.html", "#s2", "지지도(A와 B) ÷ 지지도(A)"),
 ("concept/lift", "Concept", "향상도", "Lift", "05_rules.html", "#s3", "신뢰도 ÷ 지지도(B), 1보다 크면 묶음"),
 ("method/spell-out", "Method", "옷을 풀어 쓰기", "Spelling out outfits", "05_rules.html", "#s4", "낱말 대신 재료·색·길이, 따라오는 것은 '없음'으로"),
 ("method/checklist", "Method", "컷 점검표", "Panel checklist", "06_outlier.html", "#s1", "고정값 세 줄을 컷마다 대기"),
 ("method/outlier-score", "Method", "튀는 정도", "Outlier score", "06_outlier.html", "#s2", "거리 ÷ 평균 거리"),
 ("method/ahash", "Method", "그림 지문", "Average hash", "06_outlier.html", "#s3", "8×8 밝기 지문의 다른 자리 수"),
 ("concept/intent", "Concept", "실수와 연출", "Error versus intent", "06_outlier.html", "#s4", "까닭·알아챔·이어짐·고정값 셋 이상이면 연출"),
 ("method/kde", "Method", "밀도 지도", "Kernel density map", "07_newface.html", "#s1", "밀도 = Σ e^(−거리² ÷ (2 × 폭²))"),
 ("method/job-ad", "Method", "좌표를 공고로", "Coordinates to a job ad", "07_newface.html", "#s2", "좌표 → 말 → 프롬프트"),
 ("method/new-char-order", "Method", "새 인물 만드는 순서", "New character workflow", "07_newface.html", "#s3", "공고 → 실루엣 → 고정값 → 시트 → 표정 → 장면"),
 ("concept/fit-zone", "Concept", "합격 자리", "Fit zone", "07_newface.html", "#s4", "가까운 사람과 ≥ 0.25, 중심과 ≤ 0.45"),
 ("open/density-generation", "OpenQuestion", "드문 곳과 생성", "Rare regions and generation", "07_newface.html", "#s1", "생성 모델은 빽빽한 곳에서 뽑는다. 드문 곳을 고르는 것은 사람의 설계 결정"),
 ("application/practice", "Application", "실전 연습장", "Practice workshop", "practice/index.html", "#sort", "무리 짓기대·압축 작업대·고정값 저울·알바 모집 데스크"),
 ("analogy/playground", "Analogy", "운동장 조 나누기", "Grouping on a playground", "01_cluster.html", "#s2", "깃발 셋에 모였다가 깃발을 한가운데로 옮긴다"),
 ("analogy/map-sketch", "Analogy", "약도", "Hand-drawn map", "02_autoencoder.html", "#s1", "갈림길과 큰 건물만 그려도 찾아간다"),
 ("analogy/lost-item", "Analogy", "분실물 신고서", "Lost-item report", "03_reduce.html", "#s3", "남과 다르고 안 바뀌는 특징을 쓴다"),
 ("analogy/set-menu", "Analogy", "세트 메뉴", "Set menu", "05_rules.html", "#s4", "세트를 시키면 감자튀김이 따라온다"),
 ("analogy/late-friend", "Analogy", "30분 늦은 친구", "Friend who is 30 minutes late", "06_outlier.html", "#s2", "평균보다 몇 배 늦었나"),
 ("analogy/band-member", "Analogy", "밴드의 새 멤버", "New band member", "07_newface.html", "#s4", "다른 악기, 같은 장르"),
]
KG_EDGES = [("concept/unsupervised", "includes", "method/kmeans"), ("concept/unsupervised", "includes", "method/encoder"), ("concept/unsupervised", "includes", "method/pca"),
 ("concept/unsupervised", "includes", "method/interpolation"), ("concept/unsupervised", "includes", "concept/support"), ("concept/unsupervised", "includes", "method/outlier-score"), ("concept/unsupervised", "includes", "method/kde"),
 ("concept/feature-distance", "motivates", "method/kmeans"), ("method/kmeans", "motivates", "method/silhouette"), ("method/silhouette", "motivates", "method/key-color"),
 ("method/key-color", "motivates", "method/encoder"), ("method/encoder", "motivates", "concept/bottleneck"), ("concept/bottleneck", "motivates", "method/pose-decode"), ("method/pose-decode", "motivates", "concept/recon-error"),
 ("concept/recon-error", "motivates", "concept/feature-select"), ("concept/feature-select", "motivates", "method/pca"), ("method/pca", "motivates", "method/fixed-values"), ("method/fixed-values", "motivates", "concept/explained"),
 ("concept/explained", "motivates", "method/interpolation"), ("method/interpolation", "motivates", "method/one-axis"), ("method/one-axis", "motivates", "method/expression-path"), ("method/expression-path", "motivates", "method/equal-steps"),
 ("method/equal-steps", "motivates", "concept/support"), ("concept/support", "motivates", "concept/confidence"), ("concept/confidence", "motivates", "concept/lift"), ("concept/lift", "motivates", "method/spell-out"),
 ("method/spell-out", "motivates", "method/checklist"), ("method/fixed-values", "usedIn", "method/checklist"), ("method/checklist", "motivates", "method/outlier-score"), ("method/outlier-score", "motivates", "method/ahash"), ("method/ahash", "motivates", "concept/intent"),
 ("concept/intent", "motivates", "method/kde"), ("method/kde", "motivates", "method/job-ad"), ("method/job-ad", "motivates", "method/new-char-order"), ("method/new-char-order", "motivates", "concept/fit-zone"),
 ("method/outlier-score", "explains", "concept/fit-zone"), ("method/kde", "explains", "open/density-generation"), ("concept/feature-distance", "usedIn", "concept/fit-zone"),
 ("analogy/playground", "explains", "method/kmeans"), ("analogy/map-sketch", "explains", "method/encoder"), ("analogy/lost-item", "explains", "method/fixed-values"), ("analogy/set-menu", "explains", "method/spell-out"),
 ("analogy/late-friend", "explains", "method/outlier-score"), ("analogy/band-member", "explains", "concept/fit-zone"), ("method/kmeans", "usedIn", "application/practice"), ("method/kde", "usedIn", "application/practice")]
REFS = [
 dict(id="macqueen_1967", title="Some methods for classification and analysis of multivariate observations", author="J. MacQueen", year=1967, note="5th Berkeley Symposium — k-평균"),
 dict(id="lloyd_1982", title="Least squares quantization in PCM", author="Stuart P. Lloyd", year=1982, note="IEEE Trans. Information Theory 28(2) — k-평균 반복 계산"),
 dict(id="hinton_2006", title="Reducing the Dimensionality of Data with Neural Networks", author="G. E. Hinton, R. R. Salakhutdinov", year=2006, note="Science 313 — 오토인코더로 차원 줄이기"),
 dict(id="kingma_2014", title="Auto-Encoding Variational Bayes", author="Diederik P. Kingma, Max Welling", year=2014, note="ICLR 2014. arXiv:1312.6114 — 잠재 공간과 보간"),
 dict(id="radford_2016", title="Unsupervised Representation Learning with Deep Convolutional GANs", author="Alec Radford, Luke Metz, Soumith Chintala", year=2016, note="ICLR 2016 — 잠재 공간 보간으로 중간 그림 만들기"),
 dict(id="shen_2020", title="Interpreting the Latent Space of GANs for Semantic Face Editing", author="Yujun Shen et al.", year=2020, note="CVPR 2020 — 한 방향만 움직여 한 성질 바꾸기"),
 dict(id="pearson_1901", title="On lines and planes of closest fit to systems of points in space", author="Karl Pearson", year=1901, note="Philosophical Magazine 2(11) — 주성분 분석의 시작"),
 dict(id="hotelling_1933", title="Analysis of a complex of statistical variables into principal components", author="Harold Hotelling", year=1933, note="J. Educational Psychology 24 — 주성분 분석"),
 dict(id="turk_1991", title="Eigenfaces for Recognition", author="Matthew Turk, Alex Pentland", year=1991, note="J. Cognitive Neuroscience 3(1) — 얼굴 사진의 주성분"),
 dict(id="agrawal_1993", title="Mining association rules between sets of items in large databases", author="Rakesh Agrawal, Tomasz Imieliński, Arun Swami", year=1993, note="SIGMOD 1993 — 연관 규칙, 지지도·신뢰도"),
 dict(id="breunig_2000", title="LOF: Identifying Density-Based Local Outliers", author="Markus M. Breunig et al.", year=2000, note="SIGMOD 2000 — 이상치 탐지"),
 dict(id="parzen_1962", title="On Estimation of a Probability Density Function and Mode", author="Emanuel Parzen", year=1962, note="Annals of Mathematical Statistics 33(3) — 커널 밀도 추정"),
 dict(id="douglas_1973", title="Algorithms for the reduction of the number of points required to represent a digitized line or its caricature", author="David H. Douglas, Thomas K. Peucker", year=1973, note="Cartographica 10(2) — 선 단순화(튀어나온 곳 먼저)"),
 dict(id="zhang_2023", title="Adding Conditional Control to Text-to-Image Diffusion Models", author="Lvmin Zhang, Anyi Rao, Maneesh Agrawala", year=2023, note="ICCV 2023. arXiv:2302.05543 — ControlNet, 포즈 골격으로 그림 만들기"),
 dict(id="rombach_2022", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022. arXiv:2112.10752 — 잠재 공간에서 그리는 확산 모델, 부분 수정"),
 dict(id="radford_2021", title="Learning Transferable Visual Models From Natural Language Supervision", author="Alec Radford et al.", year=2021, note="ICML 2021. arXiv:2103.00020 — 낱말과 그림을 함께 배우기(낱말이 묶음을 끌고 오는 까닭)"),
 dict(id="ruiz_2023", title="DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation", author="Nataniel Ruiz et al.", year=2023, note="CVPR 2023. arXiv:2208.12242 — 같은 대상을 지키는 문제(캐릭터 일관성)"),
 dict(id="prev_06", title="구조 먼저 그리기 연구실 06 · 표정 편", author="안상선", year=2026, note="앞 편. https://adminmrobo.github.io/drawing_lab_06/"),
 dict(id="prev_01", title="구조 먼저 그리기 연구실 01 · 옷장 편", author="안상선", year=2026, note="옷 이름과 나이 느낌. https://adminmrobo.github.io/structure_first_drawing_lab_01/"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초와 확산 모델 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("practice/index.html", "8부 실전 연습장")]

def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>머리색 밝기·실루엣 크기 같은 특징 값, 점 18개·30개, 실루엣 모양, 외곽선 점 72개, 골격 13점, 장면 12장, 고정값 후보, 축마다의 양(3.1·1.9 …), 머리 모양·표정 값, 요청서 12장, 컷 거리, 그림 지문, 밀도 지도의 점과 폭, 판정 기준(0.2·85%·60°·0.03·75%·2배·6자리·0.5·0.25·0.45), 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 데이터·도구·작품마다 다릅니다.</p>
<p>이 편의 ‘얼굴 엔진’은 표정 그림 91장을 이름표 없이 배운 주성분 모델로, 얼굴 연구의 고유 얼굴 방식(Turk·Pentland 1991)과 같은 원리입니다. 큰 생성 AI의 구조 설명은 잠재 확산 모델(Rombach 외 2022)을 기준으로 했습니다.</p>
<p>이 편은 비지도학습의 원리를 캐릭터 만들기에도 빌려 씁니다. '외곽선 점 줄이기'와 오토인코더, '고정값 세 줄'과 주성분, 프롬프트의 '이것만 바꿔'와 잠재 공간 보간처럼, 비유인 부분은 각 단계의 '주의할 점'에 따로 밝혔습니다.</p>
<p>등장인물은 모두 성인입니다(하루·시아·모아·노을은 20대, 박사는 30대 성인 남성). 다른 작품의 캐릭터·로고·고유 의상 디자인은 그리지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def ar_of(ratio):
    return ratio.replace(":", "/")

def art(key, cap=None, pre="", cls=""):
    it = ITEM[key]
    alt = ALT.get(key, it["alt"])
    cap = alt if cap is None else cap
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async">{cap_html}</figure>'
    if key in HELD:
        return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar_of(it["ratio"])}" role="img" aria-label="{E(alt)}">'
                f'<b>다시 만드는 중 · {key}</b><span>{E(HELD[key])}</span></div>{cap_html}</figure>')
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar_of(it["ratio"])}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
</head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 비지도학습 편</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 세 무리로 모이는 픽셀 점 + 빈 곳 하나
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = []
    import random
    rnd = random.Random(7)
    for (cx, cy, col) in [(900, 230, "#e86fa0"), (1120, 520, "#2b2f3a"), (1380, 260, "#c9a77a")]:
        for _ in range(9):
            x = cx + rnd.randint(-5, 5) * 20; y = cy + rnd.randint(-4, 4) * 20
            px.append(f'<rect x="{x}" y="{y}" width="20" height="20" fill="{col}"/>')
    px.append('<rect x="1340" y="600" width="120" height="120" fill="none" stroke="#d4702a" stroke-width="8" stroke-dasharray="20 12"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru", "noeul") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" data-panel="{p["key"]}"></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    tall = ITEM[s["img"]]["ratio"] in ("2:3", "9:16", "2:5", "1:2", "4:9", "3:4", "4:5", "5:7")
    img = art(s["img"], cls="tall" if tall else "")
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>AI·그림 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def space(P, key="space"):
    sp = P.get(key)
    if not sp:
        return ""
    if key == "engine":
        return engine_room(P, sp)
    look = "".join(f"<li>{E(x)}</li>" for x in sp["look"])
    return f"""<section class="room" id="space"><div class="wrap"><div class="roomno">{P['no']}부 · 지도로 먼저 보기</div>
<h2>{E(sp['title'])}</h2><p class="muted">{E(sp['sub'])}</p>
{talk(sp['talk'])}
<div class="panel space3d"><div class="ph"><b>3D 지도</b><small>{E(sp['note'])}</small></div><div id="pp-{sp['key']}" data-panel="{sp['key']}"></div><div class="ctrl">{sp['ctrl']}</div><div class="readout" aria-live="polite"></div></div>
<div class="solve"><h4>이 지도에서 볼 것</h4><ol>{look}</ol><p class="hint">끌거나 손가락으로 밀면 돌아갑니다. 키보드는 그림을 누른 뒤 화살표 키를 씁니다. 점 위치는 설명을 위한 예시값입니다.</p></div>
</div></section>
"""

def engine_room(P, sp):
    look = "".join(f"<li>{E(x)}</li>" for x in sp["look"])
    return f"""<section class="room engine" id="engine"><div class="wrap"><div class="roomno">{P['no']}부 · 엔진실 — 비지도학습이 직접 그린다</div>
<h2>{E(sp['title'])}</h2><p class="muted">{E(sp['sub'])}</p>
{talk(sp['talk'])}
<div class="panel"><div class="ph"><b>얼굴 엔진</b><small>{E(sp['note'])}</small></div><div id="pp-{sp['key']}" data-panel="{sp['key']}"></div><div class="ctrl">{sp['ctrl']}</div><div class="readout" aria-live="polite"></div></div>
<div class="solve"><h4>엔진실에서 볼 것</h4><ol>{look}</ol><p class="hint">얼굴 엔진은 표정 그림 91장(7명 × 13장)을 이름표 없이 배운 작은 모델입니다. 그림 한 장(40×40, 숫자 4800개)을 숫자 24개로 줄였다가 다시 그림으로 되살립니다(주성분 분석 = 가장 단순한 오토인코더). 아래 숫자는 예시값이 아니라 이 엔진으로 실제로 계산한 값입니다.</p></div>
</div></section>
"""

GAL_LOOK = {
 1: [("한 사람만 나오는 콜라주에서도 실루엣·대표색이 그 사람을 말하나", "#s3"), ("여럿이 나오는 그림에서 누가 누구인지 거리(머리색·실루엣)로 갈리나", "#s1"), ("얼굴이 가려진 합주·극화 장면에서 무엇이 구별의 단서인가", "#s4")],
 2: [("시트·표지·화면 구도처럼 정보를 줄인 그림에서 번 두 개와 앞머리 줄이 남았나", "#s1"), ("인형·포장지처럼 크게 단순화해도 하루로 되살아나나", "#s2"), ("어디가 가장 먼저 무너졌나(오차가 몰린 곳)", "#s4")],
 3: [("옷·장면·화풍이 모두 다른데 흑발·장식 없음·회색 눈이 지켜졌나", "#s3"), ("장면마다 크게 바뀐 것(옷·배경·자세)은 무엇인가", "#s2"), ("고정값이 하나라도 흔들린 장이 있나", "#s4")],
 4: [("두 단·네 단 그림에서 바뀐 것이 한 가지뿐인가", "#s2"), ("표정이 바뀌어도 머리띠·왼쪽 리본이 그대로인가", "#s3"), ("단계 사이 간격이 고른가", "#s4")],
 5: [("옷과 함께 따라 나온 소품은 무엇인가 — 요청한 것인가", "#s2"), ("흔한 묶음(메이드·갑옷·겨울옷)에서 일부러 바꾼 것은 무엇인가", "#s3"), ("로고·글자처럼 보이지 않게 따라온 것이 있나", "#s4")],
 6: [("여러 컷·두 단 그림에서 튀는 컷이 있나 — 실수인가 연출인가", "#s4"), ("화풍이 크게 바뀐 컷에서도 고정값이 지켜졌나", "#s1"), ("같은 그림을 다시 쓴 컷이 있나", "#s3")],
 7: [("표정 시트·피규어에서도 노을의 고정값(짧은 구리빛 머리, 오른쪽 금귀걸이)이 지켜졌나", "#s3"), ("셋과 나란히 놓아도 겹치지 않나", "#s4"), ("시리즈 밖으로 튀어 보이지 않나", "#s4")],
}

def gallery(P):
    keys = [it["key"] for it in ITEMS if it["part"] == P["no"] and it["key"].startswith("g")]
    if not keys:
        return ""
    figs = "".join(f'<div>{art(k)}</div>' for k in keys)
    return f"""<section class="room" id="gallery"><div class="wrap"><div class="roomno">{P['no']}부 · 참고 갤러리</div><h2>같은 원리, 다른 장면과 화풍</h2>
<p class="muted">이 부의 원리를 여러 구도·포즈·화풍으로 옮겨 본 그림 {len(keys)}장입니다. 그림마다 아래 세 가지를 확인해 보세요.</p>
<ol>{"".join(f'<li>{E(t)} <a href="{a}">원리 보기</a></li>' for t, a in GAL_LOOK[P["no"]])}</ol>
<details class="gal" open><summary>그림 {len(keys)}장 펼치기·접기</summary><div class="gallery">{figs}</div></details></div></section>
"""

def judge(J):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}
<div class="judge"><h4>평가단 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}부 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""

# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_07")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "haru_sheet.png", "sia_sheet.png", "moa_sheet.png", "doctor_sheet.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""

def make_section(P):
    tasks = MAKE.get(P["no"])
    if not tasks:
        return ""
    refs = " · ".join(f'<a href="assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL)
    extra = " 노을(일일 알바)의 참고 그림은 이 부 3단계의 설정 시트입니다. 그 그림을 내려받아 첨부하세요." if P["no"] == 7 else ""
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}부 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI(Genspark 등)로 직접 확인합니다. 실습은 두 가지입니다. <b>A</b>는 이 페이지 본문 그림을 실제로 만든 프롬프트, <b>B</b>는 원리를 하나 빼거나 바꾼 비교용 프롬프트입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 <b>새 대화</b>에서 B 프롬프트 전체를 넣어 만듭니다. '첨부 없음'이라고 적힌 B는 참고 그림 없이 만듭니다. A 결과와 나란히 비교합니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}.{extra}</p></div>"""
    for i, t in enumerate(tasks, 1):
        A, B_ = PROMPTS[t["key"]], PROMPTS[t["b_key"]]
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in t["check"])
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(t['title'])}</h3><p>{E(t['goal'])}</p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 실제로 만든 프롬프트</b><p class="hint">첨부: {E(ATTACH_OF[t['key']])}</p><pre>{E(A)}</pre><button type="button" class="btn copy">복사하기</button></div>
<div>{art(t['key'], "A 결과 — Genspark로 만든 그림")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: {E(ATTACH_OF[t['b_key']])} · 새 대화에서</p><pre>{E(B_)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{resbox(MAKE_RES.get(t['b_key'], t.get('res')))}</div>"""
    return out + "</div></section>"

FLOW = [
 (1, "비슷한 것끼리 묶기", "셋 이상 나오면 누가 누구인지 헷갈린다", "거리·k-평균·실루엣·대표색"),
 (2, "줄였다가 되살리기", "구별은 됐는데 그림 한 장의 정보가 너무 많다", "압축·병목·골격·복원 오차"),
 (3, "핵심 몇 개만 남기기", "줄일 때 장면마다 바뀌는 것까지 남기면 인물이 흔들린다", "특징 고르기·주성분·고정값 세 줄·누적 설명력"),
 (4, "한 방향으로만 움직이기", "고정값을 지키며 무엇을 바꿔야 할지 모른다", "보간·한 축만·표정 방향·같은 간격"),
 (5, "같이 따라오는 것", "한 가지만 바꿨는데 소품이 우르르 따라온다", "지지도·신뢰도·향상도·풀어 쓰기"),
 (6, "튀는 컷 찾기", "여러 컷에 걸치면 한 컷이 꼭 튄다", "점검표·튀는 정도·지문·실수와 연출"),
 (7, "빈 곳에서 새 인물", "새 인물은 닮거나 튀기 쉽다", "밀도·공고·만드는 순서·합격 자리"),
 (8, "실전 연습장", "일곱 짝을 한 화면에서 함께 다뤄 본다", "무리 짓기대·압축 작업대·고정값 저울·알바 모집 데스크"),
]
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    files[8] = "practice/index.html"
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}부</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(120px,1fr));margin-top:16px">' + "".join(cells) + "</div>"

def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = ([("#space", "3D 지도")] if P.get("space") else []) + ([("#engine", "엔진실")] if P.get("engine") else []) + [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])]
    navl += [("#gallery", "갤러리"), ("#make", "직접 만들기"), ("#judge", "평가"), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    s += space(P)
    s += space(P, "engine")
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    s += gallery(P)
    s += make_section(P)
    s += judge(P["judge"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)

def build_index():
    t = f"{SERIES} — 이름표 없이 그리는 캐릭터"
    d = "비지도학습의 원리 일곱 가지(군집화·오토인코더·차원 축소·보간·연관 규칙·이상치 탐지·밀도 추정)를 캐릭터 만드는 방법 일곱 가지(인물 구별·구조 먼저·외형 고정값·베리에이션·의상 소품·컷 점검·새 인물)와 짝지어 실험으로 익히고, 일일 알바 노을을 새로 만들기까지."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#pairs", "일곱 짝"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "그림 카드가 저절로 세 무리로 모이는 연구실 코르크 보드", [("fruitfly", "e09"), ("haru", "e19"), ("sia", "e14"), ("moa", "e20"), ("noeul", "e19"), ("doctor", "e16")])
    cards = [("haru", "e19", "1부 · 모델 셋", "비슷한 것끼리 묶기", "군집화 × 인물 구별. 거리, k-평균, 실루엣, 대표색."),
             ("haru", "e16", "2부 · 모델 하루", "줄였다가 되살리기", "오토인코더 × 구조 먼저. 압축, 병목, 골격, 복원 오차."),
             ("sia", "e13", "3부 · 모델 시아", "핵심 몇 개만 남기기", "차원 축소 × 외형 고정값. 특징 고르기, 주성분, 고정값 세 줄."),
             ("moa", "e19", "4부 · 모델 모아", "한 방향으로만 움직이기", "보간 × 베리에이션. 머리 모양 아홉, 표정 스물, 같은 간격."),
             ("sia", "e20", "5부 · 모델 셋", "같이 따라오는 것", "연관 규칙 × 의상·소품. 지지도, 신뢰도, 향상도, 풀어 쓰기."),
             ("moa", "e01", "6부 · 모델 셋", "튀는 컷 찾기", "이상치 탐지 × 컷 일관성. 점검표, 튀는 정도, 지문, 실수와 연출."),
             ("noeul", "e19", "7부 · 모델 노을", "빈 곳에서 새 인물", "밀도 추정 × 일일 알바. 밀도 지도, 공고, 만드는 순서, 합격 자리."),
             ("x2", "e16", "8부 · 마지막 장", "실전 연습장", "무리 짓기대·압축 작업대·고정값 저울·알바 모집 데스크.")]
    files = [P["file"] for P in PARTS] + ["practice/index.html"]
    cardh = "".join(f'<a class="card" href="{files[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · 그리기와 AI · 일곱 번째 편</span>
<h1>구조 먼저 그리기 연구실 07<br>비지도학습 편 — 이름표 없이 그리는 캐릭터</h1>
<p class="lead">비지도학습은 <b>정답 이름표 없이</b> 데이터 안의 구조를 찾습니다. 비슷한 것끼리 묶고, 줄였다가 되살리고, 핵심 축만 남기고, 한 방향으로 움직이고, 같이 나오는 것을 세고, 튀는 것을 찾고, 드문 곳을 잽니다. 이 편은 그 일곱 원리를 <b>캐릭터를 만드는 일곱 방법</b>과 하나씩 짝짓습니다. 마지막에는 그 원리를 모두 써서 <b>일일 알바 노을</b>을 새로 만듭니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("비지도학습으로 캐릭터 얼굴을 직접 그려 보는 작은 ‘얼굴 엔진’을 돌리고, 같은 원리가 큰 생성 AI 안에서 그림을 만드는 방식을 봅니다. 그 원리로 인물 구별·외형 고정값·베리에이션·새 인물 설계까지 함께 점검합니다.", "캐릭터를 여럿 만들고 여러 장면·화풍으로 옮기면 닮고, 흔들리고, 원하지 않는 것이 따라오고, 한 컷이 튑니다. 비지도학습은 바로 이런 '닮음·핵심·묶음·튐·빈 곳'을 숫자로 재는 도구입니다.", "캐릭터 디자인, 설정·표정 시트, 웹툰·콘티 검수, AI 프롬프트 쓰기, 새 등장인물 기획에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 4시간 안팎입니다.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 낱말은 다시 설명합니다. 표정은 <a href="{PREV_SITE}">06 표정 편</a>, 장면과 콘티는 <a href="{CONTI_SITE}">05 콘티 편</a>, 옷 이름과 나이 느낌은 <a href="{CLOTH_SITE}">01 옷장 편</a>, 구조·빛·확산 모델 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>에 있습니다.</li>
<li><b>AI가 급하다면</b>: 3부(고정값) → 5부(따라오는 것) → 6부(튀는 컷) → 7부(새 인물) 순서로 읽고, 막히는 낱말은 각 단계의 링크로 되짚어 보세요.</li>
<li>부마다 <b>참고 갤러리</b>(같은 원리를 여러 구도·화풍으로 옮긴 그림)와 <b>프롬프트로 직접 만들어 보기 2개</b>가 있습니다. 그림은 Genspark로 만든 것을 싣습니다.</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈와 실전 연습장 미션으로 스스로 점검하세요.</li></ul></div></div></section>
<section id="pairs"><div class="wrap"><h2>일곱 짝 — 비지도학습 원리 × 캐릭터 만드는 방법</h2>
<p class="muted">왼쪽은 라벨 없이 데이터의 구조를 찾는 원리, 오른쪽은 그 원리를 옮긴 캐릭터 만드는 방법입니다. 부를 눌러 보세요.</p>
<div class="panel"><div class="ph"><b>일곱 짝 지도</b><small>부를 고르면 짝이 강조됩니다</small></div><div data-panel="p0_pairs"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div>
<p class="hint">그림을 그리는 쪽: 부마다 ‘엔진실’에서 표정 그림 91장을 이름표 없이 배운 얼굴 엔진이 실제로 얼굴을 그립니다(주성분 분석 = 가장 단순한 오토인코더). 큰 생성 AI(Genspark 등)는 같은 원리를 크게 키운 것이고, 이 사이트의 완성 그림은 큰 생성 AI가 그렸습니다. 단계 실험 가운데 일부는 원리를 빌린 비유이며(예: '외곽선 점 줄이기'), 어디까지가 비유인지는 각 단계의 '주의할 점'에 밝혔습니다.</p></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">모델은 하루·시아·모아(1·5·6부는 셋 모두, 2부 하루, 3부 시아, 4부 모아)와 7부의 일일 알바 노을입니다. 화가는 주판봇과 초파리, 평가단은 X1·X2·X3, 해설은 박사입니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 8부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t, a, b in FLOW)}</tbody></table></div>
<h3 style="margin-top:22px">한눈에 보는 기준 (예시값)</h3>
<div class="tbl"><table><thead><tr><th>항목</th><th>식·기준</th><th>예시</th><th>배우는 곳</th></tr></thead><tbody>
<tr><td>거리</td><td>√((x₁ − x₂)² + (y₁ − y₂)²), 0.2 미만이면 헷갈림</td><td>하루↔모아 0.29 → 가발 0.15</td><td><a href="01_cluster.html#s1">1부 1단계</a></td></tr>
<tr><td>대표색</td><td>min(|A − B|, 360 − |A − B|) ≥ 60°</td><td>330°와 35° → 65°</td><td><a href="01_cluster.html#s4">1부 4단계</a></td></tr>
<tr><td>압축률</td><td>남긴 점 ÷ 원래 점</td><td>12 ÷ 72 ≈ 0.17</td><td><a href="02_autoencoder.html#s1">2부 1단계</a></td></tr>
<tr><td>골격</td><td>13점 × 2 = 숫자 26개</td><td>그림 숫자의 약 3만 분의 1</td><td><a href="02_autoencoder.html#s3">2부 3단계</a></td></tr>
<tr><td>고정값</td><td>다름 · 남음 · 서로 다른 축, 세 줄</td><td>시아: 흑발 · 장식 없음 · 회색 눈</td><td><a href="03_reduce.html#s3">3부 3단계</a></td></tr>
<tr><td>누적 설명력</td><td>앞 k개 합 ÷ 전체 합</td><td>세 축 6.2 ÷ 8.0 = 77.5%</td><td><a href="03_reduce.html#s4">3부 4단계</a></td></tr>
<tr><td>보간</td><td>A + t × (B − A)</td><td>0.2 + 0.5 × 0.8 = 0.6</td><td><a href="04_interp.html#s1">4부 1단계</a></td></tr>
<tr><td>향상도</td><td>신뢰도 ÷ 지지도(B), 1보다 크면 묶음</td><td>앞치마 → 머리띠 2.4</td><td><a href="05_rules.html#s3">5부 3단계</a></td></tr>
<tr><td>튀는 정도</td><td>거리 ÷ 평균 거리, 2배 넘으면 튐</td><td>0.5 ÷ 0.15 ≈ 3.33</td><td><a href="06_outlier.html#s2">6부 2단계</a></td></tr>
<tr><td>합격 자리</td><td>가까운 사람과 ≥ 0.25, 중심과 ≤ 0.45</td><td>노을 0.47 · 0.42</td><td><a href="07_newface.html#s4">7부 4단계</a></td></tr>
</tbody></table></div></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa","noeul") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["doctor","haru","sia","moa","noeul","jupanbot","fruitfly","x1","x2","x3"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아·노을은 20대 성인, 박사는 30대 성인 남성입니다. 노을의 얼굴 아이콘은 7부 표정 시트에서 잘라 썼습니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>비지도학습의 원리는 군집화(MacQueen 1967, Lloyd 1982), 오토인코더(Hinton·Salakhutdinov 2006)와 잠재 공간(Kingma·Welling 2014, Radford 외 2016, Shen 외 2020), 주성분 분석(Pearson 1901, Hotelling 1933, Turk·Pentland 1991), 연관 규칙(Agrawal 외 1993), 이상치 탐지(Breunig 외 2000), 커널 밀도 추정(Parzen 1962)을 바탕으로 쉽게 풀었습니다. 그림 생성 AI의 포즈 지정·부분 수정·캐릭터 일관성·낱말과 그림의 연결은 Zhang 외(2023), Rombach 외(2022), Ruiz 외(2023), Radford 외(2021)를 참고했습니다.</p>
<p>실험은 모두 페이지 안에서 직접 계산해 그리며, 실험의 데이터와 기준은 원리를 보이기 위한 예시값입니다. 그림 95장(표지 9장은 픽셀풍, 본문 28장·참고 갤러리 44장·직접 만들기 B 14장은 셀 애니풍·반실사·플랫·펜 낙서·극화체·TV 만화풍·3D 만화풍·실사 합성 등)은 Genspark로 만들었습니다(2026-11-30). 요청과 다르게 나온 곳 — 모아 여섯 명의 머리 모양이 바뀌지 않은 표지, 보조 연구원 대신 셋이 여러 번 그려진 단체 사진, 초파리 인형이 병아리처럼 나온 플랫 그림, 앞모습 그림에서 노을의 금귀걸이가 반대쪽 귀로 뒤집힌 것 등 — 은 그림 설명과 '실제 결과'에 있는 그대로 적었습니다. 첫 결과가 그림 방침(교복 느낌·노출·어린 체형)에 걸린 갤러리 그림 4장은 싣지 않고 다시 만들고 있습니다. 요청문은 저장소 <code>docs/image_requests/</code>에 있습니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS] + ["practice/index.html", "index.html"])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

def build_practice():
    pre = "../"
    t = f"{SERIES} 8부 — 실전 연습장"
    d = "무리 짓기대(k-평균 중심 옮기기), 압축 작업대(점 예산 안에서 되살리기), 고정값 저울(세 줄 고르기), 알바 모집 데스크(빈 곳에 새 인물 세우기) 네 곳을 직접 운영하며 1~7부를 함께 연습합니다."
    s = head(t, d, "og_08.jpg", "practice/index.html", pre)
    s += nav([("#sort", "무리 짓기대"), ("#press", "압축 작업대"), ("#fix", "고정값 저울"), ("#hire", "알바 모집 데스크"), ("#wrap", "마무리")], pre)
    s += cover("cover_08", "작업대 네 곳의 연구실 작업장 · 실전 연습장", [("haru", "e19"), ("doctor", "e16"), ("fruitfly", "e09"), ("noeul", "e19")], pre)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">8부 · 마지막 장</span><h1>실전 연습장</h1>
<p class="lead">네 곳의 작업대를 직접 운영합니다. <span style="color:var(--green)">초록 조작판</span>은 주어진 환경, <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="practice"><div class="wrap">
<div class="tabs" role="tablist"><button type="button" data-t="sort">무리 짓기대</button><button type="button" data-t="press">압축 작업대</button><button type="button" data-t="fix">고정값 저울</button><button type="button" data-t="hire">알바 모집 데스크</button></div>
"""
    def sc(id_, title, situ, env, me, missions, back, g2=None):
        ms = "".join(f"<li>{E(m)}</li>" for m in missions)
        bk = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in back)
        g2h = g2 if g2 is not None else '<div class="g2"></div>'
        return f"""<div class="scene" id="{id_}"><h2>{E(title)}</h2><div class="box"><b>상황</b> — {E(situ)}</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 환경 · 파랑 = 내 결정</small></div>
<div class="ctrl ctl-env">{env}</div><div class="ctrl ctl-me">{me}</div>
<div class="board" aria-live="polite"></div>
<div class="pair"><div class="g1"></div>{g2h}</div>
<div class="talk"></div>
<h4>미션</h4><ol class="missions">{ms}</ol></div>
<p class="muted">배운 곳 다시 보기: {bk}</p></div>
"""
    s += sc("sort", "무리 짓기대 — 중심 셋을 직접 옮겨 무리 나누기", "그림 18장이 특징 지도에 찍혀 있습니다. 중심 셋을 옮겨 무리 안 거리 합을 줄이세요. 자동 반복 없이 손으로 맞춥니다.",
            '<span class="hint">환경: 그림 18장(머리색 밝기 × 실루엣 크기, 예시값)</span>',
            "".join(R(f"c{i}{ax}", f"중심 {i} {'가로' if ax == 'x' else '세로'}", 0, 1, 0.01, v) for i, (vx, vy) in enumerate([(0.3, 0.3), (0.5, 0.5), (0.7, 0.7)], 1) for ax, v in (("x", vx), ("y", vy))),
            ["무리 안 거리 합을 0.13 이하로 줄이기", "세 무리를 6장씩 고르게 나누고 0.13 이하 유지", "거의 최선(0.105 이하)까지 맞추기"],
            [("01_cluster.html#s1", "1부 1단계 거리"), ("01_cluster.html#s2", "1부 2단계 k-평균")])
    s += sc("press", "압축 작업대 — 점 예산 안에서 하루의 외곽선 되살리기", "남길 수 있는 점의 예산이 주어집니다. 방법과 점 개수를 골라 복원 오차를 기준 아래로 낮추세요.",
            S("budget", "점 예산", [("12", "12개 (오차 0.025 이하)"), ("8", "8개 (오차 0.04 이하)")], "12"),
            S("method", "남기는 방법", [("uniform", "고르게"), ("smart", "튀어나온 곳 먼저")], "uniform") + R("n", "남길 점 개수", 4, 36, 1, 16),
            ["예산 12개로 오차 0.025 이하 만들기", "예산 8개로 오차 0.04 이하 만들기", "두 방법을 모두 써 보기"],
            [("02_autoencoder.html#s1", "2부 1단계 줄이기"), ("02_autoencoder.html#s2", "2부 2단계 병목")])
    s += sc("fix", "고정값 저울 — 세 줄로 인물 지키기", "인물을 고르고 후보 여덟 가운데 고정값 세 줄을 고르세요. 다른 두 사람과 다르고, 장면이 바뀌어도 남아야 합니다.",
            S("who", "인물", [("sia", "시아"), ("haru", "하루"), ("moa", "모아")], "sia"),
            "".join(CB(f"c{j}", f"후보 {j+1}") for j in range(8)),
            ["시아의 고정값 세 줄 완성", "하루의 고정값 세 줄 완성", "모아의 고정값 세 줄 완성"],
            [("03_reduce.html#s3", "3부 3단계 고정값 세 줄"), ("03_reduce.html#s1", "3부 1단계 특징 고르기")])
    s += sc("hire", "알바 모집 데스크 — 빈 곳에 새 인물 세우기", "밀도 지도에서 새 인물의 자리를 고르세요. 드물고(밀도 0.5 미만), 셋과 겹치지 않고(0.25 이상), 시리즈 밖으로 튀지 않아야(0.45 이하) 합격입니다.",
            S("hue", "공고에 쓸 색", [("none", "아직 안 정함"), ("copper", "구리빛 주황"), ("blue", "깊은 파랑"), ("green", "이끼 초록"), ("silver", "은빛")], "none") + S("extra", "고정 장식", [("none", "아직 안 정함"), ("hoop", "오른쪽 귀 금귀걸이 하나"), ("glasses", "큰 둥근 안경"), ("tie", "빨간 머리끈")], "none"),
            R("x", "머리색 밝기", 0, 1, 0.01, 0.5) + R("y", "머리 실루엣 크기", 0, 1, 0.01, 0.5),
            ["합격 자리 찾기", "합격 자리에서 색과 고정 장식까지 정해 공고 완성하기", "서로 떨어진 합격 자리 두 곳 찾기"],
            [("07_newface.html#s1", "7부 1단계 밀도"), ("07_newface.html#s4", "7부 4단계 합격 자리"), ("06_outlier.html#s2", "6부 2단계 튀는 정도")],
            g2='<div><div class="promptbox"><b>공고 프롬프트 조각</b><pre class="g2pre" aria-live="polite"></pre><button type="button" class="btn copy">복사하기</button></div></div>')
    s += f"""</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 네 작업대를 하나로 묶으면</h2>
<div class="box"><p>무리 짓기대에서 나눈 무리는 '누가 누구와 닮았나'를, 압축 작업대의 점은 '무엇을 남겨야 되살아나나'를, 고정값 저울은 '무엇을 지켜야 같은 사람인가'를, 알바 모집 데스크는 '어디에 새 사람을 세울까'를 정합니다. 새 캐릭터를 AI로 만드는 일은 결국 <b>이 네 결정을 문장과 기준 그림으로 옮기는 일</b>입니다.</p>
<p><b>실제 그림으로 이어 가기</b> — ① 알바 모집 데스크의 공고 조각을 7부 설정 시트 프롬프트 앞에 넣어 새 인물을 만듭니다. ② 설정 시트를 먼저 확정해 이후 모든 그림에 첨부합니다. ③ 고정값 세 줄을 문장 앞에 두고, 바뀌는 것은 하나씩만 바꿉니다. ④ 결과는 각 부의 '프롬프트로 직접 만들어 보기' 확인표로 점검합니다: {" · ".join(f'<a href="{pre}{P["file"]}#make">{P["no"]}부</a>' for P in PARTS)}</p>
<p class="hint">주의할 점: 이 연습장의 점·기준값(0.13, 0.025, 0.04, 0.5, 0.25, 0.45)과 판정 방식은 원리를 보이기 위한 예시입니다.</p></div>
<div class="next"><a href="{pre}07_newface.html">← 7부 빈 곳에서 새 인물</a><a href="{pre}index.html">목차로 →</a></div></div></section>
"""
    s += kg_block("practice_index", ["practice/index.html"])
    s += footer(pre)
    open(os.path.join(ROOT, "practice", "index.html"), "w").write(s)

if __name__ == "__main__":
    JS = ["js_base.js", "js_practice_util.js", "js_tools.js", "js_panels.js", "js_engine_data.js", "js_engine.js", "js_space3d.js", "js_practice.js", "js_tail.js"]
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    import add_dolls; add_dolls.run()  # 인형으로 직접 돌려 보기
    print("built", len(PARTS) + 2, "pages")
