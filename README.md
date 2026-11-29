# 구조 먼저 그리기 연구실 07 · 비지도학습 편 — 이름표 없이 그리는 캐릭터

비지도학습의 원리 일곱 가지(군집화 · 오토인코더 · 차원 축소 · 보간 · 연관 규칙 · 이상치 탐지 · 밀도 추정)를 캐릭터 만드는 방법 일곱 가지(인물 구별 · 구조 먼저 · 외형 고정값 · 베리에이션 · 의상·소품 · 컷 일관성 · 새 인물)와 하나씩 짝지어 실험으로 익히는 연구실 해설입니다. 마지막에는 그 원리를 모두 써서 일일 알바 **노을**을 새로 만듭니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_07/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 앞 편: [06 표정 편](https://adminmrobo.github.io/drawing_lab_06/) · [05 콘티 편](https://adminmrobo.github.io/drawing_lab_05/) · [01 옷장 편](https://adminmrobo.github.io/structure_first_drawing_lab_01/)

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
