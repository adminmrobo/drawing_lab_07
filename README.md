**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 구조 먼저 그리기 연구실 07 · 비지도학습 편 — 이름표 없이 그리는 캐릭터

비지도학습의 원리 일곱 가지(군집화 · 오토인코더 · 차원 축소 · 보간 · 연관 규칙 · 이상치 탐지 · 밀도 추정)를 캐릭터 만드는 방법 일곱 가지(인물 구별 · 구조 먼저 · 외형 고정값 · 베리에이션 · 의상·소품 · 컷 일관성 · 새 인물)와 하나씩 짝지어 실험으로 익히는 연구실 해설입니다. 마지막에는 그 원리를 모두 써서 일일 알바 **노을**을 새로 만듭니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_07/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 앞 편: [06 표정 편](https://adminmrobo.github.io/drawing_lab_06/) · [05 콘티 편](https://adminmrobo.github.io/drawing_lab_05/) · [01 옷장 편](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## 구성
| 부 | 페이지 | 원리 × 방법 |
|---|---|---|
| 목차 | `index.html` | 일곱 짝 지도, 편 목록, 전체 흐름, 등장인물, 원리와 출처 |
| 1 | `01_cluster.html` | 군집화 × 인물 구별 — 거리, k-평균, 실루엣, 대표색 |
| 2 | `02_autoencoder.html` | 오토인코더 × 구조 먼저 — 압축, 병목, 골격, 복원 오차 |
| 3 | `03_reduce.html` | 차원 축소 × 외형 고정값 — 특징 고르기, 주성분, 고정값 세 줄, 누적 설명력 |
| 4 | `04_interp.html` | 보간 × 베리에이션 — 보간, 한 축만, 표정 방향, 같은 간격 |
| 5 | `05_rules.html` | 연관 규칙 × 의상·소품 — 지지도, 신뢰도, 향상도, 풀어 쓰기 |
| 6 | `06_outlier.html` | 이상치 탐지 × 컷 일관성 — 점검표, 튀는 정도, 지문, 실수와 연출 |
| 7 | `07_newface.html` | 밀도 추정 × 새 인물 — 밀도 지도, 공고, 만드는 순서, 합격 자리 |
| 8 | `practice/index.html` | 실전 연습장 — 무리 짓기대 · 압축 작업대 · 고정값 저울 · 알바 모집 데스크 |

- 인형으로 직접 돌려 보기: 3·4부 끝에 그 부의 자세나 표정을 한 일곱 인형을 두고 [캐릭터 엔진](https://adminmrobo.github.io/drawing_lab_engine_part01/)의 같은 장면으로 연결합니다(한국어판과 여섯 외국어판). 자료 `build/dolls.json`, 그림 `assets/dolls/`, 넣는 코드 `build/add_dolls.py`

## 빌드와 점검
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## 그림
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- 노을 설정 시트(`s7_3_sheet`)를 가장 먼저 만들어 7부 다른 그림에 첨부합니다.

## 파일 지도
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Structure-first drawing lab 07 · Unsupervised learning edition — drawing characters without labels

A lab guide that pairs seven principles of unsupervised learning (clustering · autoencoders · dimensionality reduction · interpolation · association rules · outlier detection · density estimation) with seven ways to build a character (telling people apart · structure first · fixed appearance values · variations · outfits and props · shot consistency · new characters), and teaches each through experiments. At the end, all the principles are combined to create a new daily part-time worker, **Noon**.

- Site: https://adminmrobo.github.io/drawing_lab_07/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Previous editions: [06 Expression Edition](https://adminmrobo.github.io/drawing_lab_06/) · [05 Storyboard Edition](https://adminmrobo.github.io/drawing_lab_05/) · [01 Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## Languages

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Automatic switching: when you first open a Korean page, you are moved to the translated edition if your browser language is supported. If you open a translated URL, it opens as-is.
- Append something like `?lang=en` to the address to open it directly in that language.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Languages | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## Contents
| Part | Page | Principle × method |
|---|---|---|
| Contents | `index.html` | Map of the seven pairs, list of parts, overall flow, cast, principles and sources |
| 1 | `01_cluster.html` | Clustering × telling people apart — distance, k-means, silhouette, representative color |
| 2 | `02_autoencoder.html` | Autoencoder × structure first — compression, bottleneck, skeleton, restoration error |
| 3 | `03_reduce.html` | Dimensionality reduction × fixed appearance — feature selection, principal components, three fixed-value lines, cumulative explained variance |
| 4 | `04_interp.html` | Interpolation × variations — interpolation, one axis only, expression direction, equal spacing |
| 5 | `05_rules.html` | Association rules × outfits and props — support, confidence, lift, spelling out |
| 6 | `06_outlier.html` | Outlier detection × shot consistency — checklist, degree of outlierness, fingerprint, mistakes and staging |
| 7 | `07_newface.html` | Density estimation × new characters — density map, posting, creation order, passing spot |
| 8 | `practice/index.html` | Practice Lab — Crowd-sorting stand · Compression workbench · Fixed-value scale · Part-time recruitment desk |

## Build and check
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## Figure
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- Create Noon's settings sheet (`s7_3_sheet`) first, and attach it to the other Part 7 pictures.

## File map
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

The character names, settings, and pictures are owned by the copyright holder Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 先画结构 研究室 07 · 无监督学习篇——不用名牌也能画的角色

将无监督学习的七项原理（聚类 · 自编码器 · 降维 · 插值 · 关联规则 · 异常检测 · 密度估计）与七种角色创作方法（区分角色 · 先画结构 · 固定外形 · 变体 · 服装与道具 · 分镜一致性 · 新角色）一一对应，通过实验逐一学习的研究室讲解。最后综合运用这些原理，创作临时兼职的**晚霞**。

- 网站：https://adminmrobo.github.io/drawing_lab_07/index.zh.html
- 作者 · 安相善（M-Robo 公司 CEO） · [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 前篇：[第06篇 表情篇](https://adminmrobo.github.io/drawing_lab_06/) · [第05篇 分镜篇](https://adminmrobo.github.io/drawing_lab_05/) · [第01篇 衣橱篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## 语言

本系列提供韩文原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持的语言，会自动跳转到对应语言版。若直接访问翻译版网址，则保持打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## 结构
| 部 | 页面 | 原理 × 方法 |
|---|---|---|
| 目录 | `index.html` | 七对对照图、各篇列表、整体流程、登场人物、原理与出处 |
| 1 | `01_cluster.html` | 聚类 × 区分角色 — 距离、k-means、轮廓系数、代表色 |
| 2 | `02_autoencoder.html` | 自编码器 × 先画结构 — 压缩、瓶颈、骨架、重建误差 |
| 3 | `03_reduce.html` | 降维 × 固定外形 — 选特征、主成分、三条固定值、累计解释力 |
| 4 | `04_interp.html` | 插值 × 变体 — 插值、只动一个轴、表情方向、等间距 |
| 5 | `05_rules.html` | 关联规则 × 服装与道具 — 支持度、置信度、提升度、翻译成白话 |
| 6 | `06_outlier.html` | 异常检测 × 分镜一致性 — 检查表、突出程度、指纹、失误与演出 |
| 7 | `07_newface.html` | 密度估计 × 新角色 — 密度地图、招聘启事、创作顺序、合格位置 |
| 8 | `practice/index.html` | 实战练习场 — 聚类台 · 压缩工作台 · 固定值天平 · 兼职招募台 |

## 构建与检查
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## 图
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- 请先完成晚霞设定表（`s7_3_sheet`），并将其附在第7部的其他图片上。

## 文件地图
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

角色名称、设定与图片未经著作权人安相善许可不得使用。

---

<a id="ja"></a>

# 構造を先に描く 研究室07 · 教師なし学習編 — 名札なしで描くキャラクター

教師なし学習の原理七つ（クラスタリング · オートエンコーダ · 次元削減 · 補間 · 連関ルール · 外れ値検出 · 密度推定）を、キャラクターを作る方法七つ（人物の区別 · 構造を先に · 外見の固定値 · バリエーション · 衣装・小物 · カットの一貫性 · 新キャラ）と一つずつ組み合わせ、実験で学ぶ研究室の解説です。最後に、その原理をすべて使って日雇いバイトの **ノヲル** を新しく作ります。

- サイト：https://adminmrobo.github.io/drawing_lab_07/index.ja.html
- 執筆 · 安相善（(株)M-Robo 代表） · [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 前の編：[06 表情編](https://adminmrobo.github.io/drawing_lab_06/) · [05 コンテ編](https://adminmrobo.github.io/drawing_lab_05/) · [01 衣装編](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合はその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ページ | 原理 × 方法 |
|---|---|---|
| 目次 | `index.html` | 七組の対応図、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1 | `01_cluster.html` | クラスタリング × 人物の区別 — 距離、k-平均、シルエット、代表色 |
| 2 | `02_autoencoder.html` | オートエンコーダ × 構造を先に — 圧縮、ボトルネック、骨格、復元誤差 |
| 3 | `03_reduce.html` | 次元削減 × 外見の固定値 — 特徴の選択、主成分、固定値の三行、累積説明力 |
| 4 | `04_interp.html` | 補間 × バリエーション — 補間、一軸だけ、表情の方向、同じ間隔 |
| 5 | `05_rules.html` | 連関ルール × 衣装・小物 — 支持度、信頼度、向上度、言い換え |
| 6 | `06_outlier.html` | 外れ値検出 × カットの一貫性 — チェック表、飛び出し度、指紋、失敗と演出 |
| 7 | `07_newface.html` | 密度推定 × 新キャラ — 密度の地図、公募、作る順序、合格の場所 |
| 8 | `practice/index.html` | 実戦演習場 — 群れ作り台 · 圧縮作業台 · 固定値の秤 · アルバイト募集デスク |

## ビルドと点検
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## 図
- 95枚 = 表紙9（16ビットRPG風ドット絵）+ 本文28 + 参考ギャラリー44 + 直接作成B 14。依頼文は `docs/image_requests/`（Genspark の会話28件）、全体の一式は `docs/構造からまず描く研究室_07_教師なし学習編_絵の依頼_全95枚.zip`。
- 絵91枚を反映（2026-11-30）。絵の方針に触れた4枚は作り直し中で、依頼文は `docs/image_requests_retry/` と `docs/構造からまず描く研究室_07_教師なし学習編_絵の依頼_作り直し4枚.zip`。受け取った絵は `assets/img/{ファイル名}`（WebP、長辺1200px・表紙は1600px）に入れて再ビルドします。進捗は `cover_manifest.json`。
- ノヲルの設定シート（`s7_3_sheet`）を最初に作り、7部の他の絵に添付してください。

## ファイル対応表
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

キャラクターの名前・設定・絵は、著作権者の安相善の許可なく使用することはできません。

---

<a id="uz"></a>

# Avval tuzilmani chizing — Laboratoriya 07 · nazoratsiz oʻrganish boʻlimi — belgilarsiz chiziladigan personaj

Nazoratsiz oʻrganishning yetti tamoyili (guruhlash · avtokoder · oʻlchamni kamaytirish · interpolatsiya · assotsiativ qoidalar · ajralish aniqlash · zichlik bahosi) bilan personaj yaratishning yetti usulini (odamlarni ajratish · avval tuzilma · tashqi qiymatlar · variatsiya · kiyim va buyumlar · kadrlar izchilligi · yangi odam) bir-biriga juft qilib tajriba orqali oʻrgatadigan tadqiqot xonasi sharhi. Oxirida shu tamoyillarning hammasini qoʻllab, kunlik ish qiluvchi **Novda**ni yangidan yaratamiz.

- Sayt: https://adminmrobo.github.io/drawing_lab_07/index.uz.html
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Oldingi qismlar: [06 Ifoda qismi](https://adminmrobo.github.io/drawing_lab_06/) · [05 Kadr qismi](https://adminmrobo.github.io/drawing_lab_05/) · [01 Javon qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet el tilida koʻrish mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilishi
| Qism | Sahifa | Tamoyil × usul |
|---|---|---|
| Mundarija | `index.html` | Yetti juftlik xaritasi, qismlar roʻyxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1 | `01_cluster.html` | Guruhlash × odamlarni ajratish — masofa, k-oʻrtacha, siluet, vakil rang |
| 2 | `02_autoencoder.html` | Avtokoder × avval tuzilma — siqish, boʻgʻiz, skelet, tiklash xatosi |
| 3 | `03_reduce.html` | Oʻlchamni kamaytirish × tashqi qiymatlar — xususiyat tanlash, asosiy komponentlar, qiymatlar uch qatori, jamlangan tushuntirish kuchi |
| 4 | `04_interp.html` | Interpolatsiya × variatsiya — interpolatsiya, faqat bir oʻq, ifoda yoʻnalishi, teng oraliq |
| 5 | `05_rules.html` | Assotsiativ qoidalar × kiyim va buyumlar — qoʻllab-quvvatlash, ishonchlilik, ustunlik, oddiy tilda ifodalash |
| 6 | `06_outlier.html` | Ajralish aniqlash × kadrlar izchilligi — tekshirish roʻyxati, ajralish darajasi, barmoq izi, xato va ijro |
| 7 | `07_newface.html` | Zichlik bahosi × yangi odam — zichlik xaritasi, e'lon, yaratish tartibi, qabul joyi |
| 8 | `practice/index.html` | Amaliyot maydoni — Guruhlash maydoni · Siqish stoli · Qiymatlar tarozisi · Kunlik ish qabul stoli |

## Yigʻish va tekshirish
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## Rasm
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- Novda personaj varaqi (`s7_3_sheet`) avval yaratilib, 7-qismdagi boshqa rasmlarga biriktiriladi.

## Fayl xaritasi
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz foydalanilishi mumkin emas.

---

<a id="ru"></a>

# Сначала структура · Исследовательская лаборатория 07 · Обучение без учителя — персонаж, которого рисуют без ярлыков

Это лабораторное пособие, в котором семь принципов обучения без учителя (кластеризация · автокодировщик · снижение размерности · интерполяция · правила ассоциации · поиск выбросов · оценка плотности) сопоставлены с семью способами создания персонажей (различие персонажей · структура вперёд · фиксированные признаки внешности · вариации · одежда и реквизит · единообразие кадров · новые персонажи) и осваиваются на опытах. В конце все эти принципы применяются, чтобы создать новую подработницу — **Нэуль**.

- Сайт: https://adminmrobo.github.io/drawing_lab_07/index.ru.html
- Автор: Ан Сансон (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Предыдущие части: [06 Выражения](https://adminmrobo.github.io/drawing_lab_06/) · [05 Раскадровка](https://adminmrobo.github.io/drawing_lab_05/) · [01 Гардероб](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## Язык

Эта серия доступна на корейском оригинале и шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык через 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются как есть.
- Чтобы открыть сразу на нужном языке, допишите в конце адреса `?lang=en` и т.п.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Страница | Принцип × Метод |
|---|---|---|
| Оглавление | `index.html` | Карта семи пар, список частей, общий ход, персонажи, принципы и источники |
| 1 | `01_cluster.html` | Кластеризация × различение персонажей — расстояние, k-средних, силуэт, представительный цвет |
| 2 | `02_autoencoder.html` | Автокодировщик × структура вперёд — сжатие, горлышко, каркас, ошибка восстановления |
| 3 | `03_reduce.html` | Снижение размерности × фиксированные признаки внешности — выбор признаков, главные компоненты, три строки, накопленная доля |
| 4 | `04_interp.html` | Интерполяция × вариации — интерполяция, одна ось, направление выражения, равный шаг |
| 5 | `05_rules.html` | Правила ассоциации × одежда и реквизит — поддержка, достоверность, подъём, пересказ |
| 6 | `06_outlier.html` | Поиск выбросов × единообразие кадров — чек-лист, степень выброса, отпечаток, ошибки и постановка |
| 7 | `07_newface.html` | Оценка плотности × новые персонажи — карта плотности, объявление, порядок создания, место приёма |
| 8 | `practice/index.html` | Практическая площадка — площадка группировки · площадка сжатия · весы признаков · стойка набора |

## Сборка и проверка
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## Рисунок
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- Лист настроек Нэуль (`s7_3_sheet`) создаётся первым и прикладывается к остальным картинкам части 7.

## Карта файлов
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

Имена персонажей, настройки и изображения защищены авторским правом Ан Сансона и не могут использоваться без его разрешения.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 07 · Phần học không giám sát — nhân vật vẽ không có nhãn

Đây là bài giải thích phòng thí nghiệm, kết nối bảy nguyên lý của học không giám sát (phân cụm · autoencoder · giảm chiều · nội suy · luật kết hợp · phát hiện bất thường · ước lượng mật độ) với bảy cách xây dựng nhân vật (phân biệt nhân vật · cấu trúc trước · giá trị ngoại hình cố định · biến thể · trang phục và đạo cụ · nhất quán khung hình · nhân vật mới) và luyện tập qua thí nghiệm. Cuối cùng, bạn sẽ dùng tất cả nguyên lý này để tạo nhân vật mới **Noeul**, nhân viên việc làm thêm hằng ngày.

- Trang web: https://adminmrobo.github.io/drawing_lab_07/index.vi.html
- Viết bởi An Sangsun (Giám đốc M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Phần trước: [Phần 06 Biểu cảm](https://adminmrobo.github.io/drawing_lab_06/) · [Phần 05 Storyboard](https://adminmrobo.github.io/drawing_lab_05/) · [Phần 01 Tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu mở trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Mở ngay |
|---|---|---|
| 한국어 | `index.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.html) |
| English | `index.en.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.en.html) |
| 中文 | `index.zh.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.zh.html) |
| 日本語 | `index.ja.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.uz.html) |
| Русский | `index.ru.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Mở ngay](https://adminmrobo.github.io/drawing_lab_07/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Trang | Nguyên lý × Phương pháp |
|---|---|---|
| Mục lục | `index.html` | Bản đồ bảy cặp, danh sách phần, luồng tổng thể, nhân vật, nguyên lý và nguồn |
| 1 | `01_cluster.html` | Phân cụm × Phân biệt nhân vật — khoảng cách, k-means, silhouette, màu đại diện |
| 2 | `02_autoencoder.html` | Autoencoder × Cấu trúc trước — nén, nút thắt, khung xương, sai số khôi phục |
| 3 | `03_reduce.html` | Giảm chiều × Giá trị ngoại hình cố định — chọn đặc trưng, thành phần chính, ba dòng cố định, độ giải thích tích lũy |
| 4 | `04_interp.html` | Nội suy × Biến thể — nội suy, chỉ một trục, hướng biểu cảm, khoảng cách đều |
| 5 | `05_rules.html` | Luật kết hợp × Trang phục và đạo cụ — độ hỗ trợ, độ tin cậy, độ nâng, diễn giải |
| 6 | `06_outlier.html` | Phát hiện bất thường × Nhất quán khung hình — danh sách kiểm tra, mức độ lạc, dấu vân tay, sai sót và cách dàn dựng |
| 7 | `07_newface.html` | Ước lượng mật độ × Nhân vật mới — bản đồ mật độ, thông báo, thứ tự làm, vị trí được nhận |
| 8 | `practice/index.html` | Phòng thực hành — Bàn nhóm theo cụm · Bàn nén · Cân giá trị cố định · Bàn tuyển việc làm thêm |

## Xây dựng và kiểm tra
```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자와 실험 데이터 숫자 검산 (Node 필요)
python3 build/make_og.py          # 공유 미리보기
python3 -m http.server 8765 &     # 로컬 서버
python3 build/check_pages.py      # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험
python3 build/check_missions.py   # 연습장 미션 판정
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/image_requests, 전체 zip)
grep -o "칸\|사다리\|관통" -r *.html practice/*.html   # 금지어 0건
```

## Hình
- 95장 = 표지 9(16비트 RPG 픽셀풍) + 본문 28 + 참고 갤러리 44 + 직접 만들기 B 14. 요청문은 `docs/image_requests/`(Genspark 대화 28개), 전체 꾸러미는 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_전체95장.zip`.
- 그림 91장 반영(2026-11-30). 그림 방침에 걸린 4장은 다시 만드는 중이며 요청문은 `docs/image_requests_retry/`와 `docs/구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip`. 받은 그림은 `assets/img/{파일 이름}`(WebP, 긴 변 1200px·표지 1600px)에 넣고 다시 빌드합니다. 현황은 `cover_manifest.json`.
- Hãy tạo tờ thiết lập nhân vật Noeul (`s7_3_sheet`) trước tiên và đính kèm vào các tranh khác của Phần 7.

## Bản đồ tệp
```
index.html, 01~07_*.html, practice/index.html   완성 페이지
assets/lab.css · assets/panels.js · assets/chars/ · assets/img/ · assets/og/ · assets/refs/
build/build.py            페이지 빌드
build/content_a.py · content_b.py · content_c.py   1~7부 본문
build/content_make.py     직접 만들기(B 명세는 make_requests.py)
build/make_requests.py    모든 그림 프롬프트 원본 + 대화 묶기 + zip
build/img_notes.py        그림이 들어온 뒤 실제 그림 설명·실제 결과
build/js_panels.js        실험 패널 · js_practice.js 연습장
docs/WRITING_POLICY.md    작성 방침
docs/persona_review.md    페르소나 검사 기록
```

Tên nhân vật, thiết lập và tranh thuộc bản quyền của tác giả An Sangsun, không được sử dụng khi chưa có sự đồng ý.
