# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 07 · 비지도학습 편 — 공유 미리보기(og) 그림을 만든다. 표지 그림(assets/img/cover_*.webp)이 들어오면 그것을 잘라 쓰고, 없으면 글자+캐릭터로 만든다."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
ITEMS = [("og_index", "cover_index", "구조 먼저 그리기 연구실 07 · 비지도학습 편", "이름표 없이 그리는 캐릭터", ["fruitfly", "haru", "sia", "moa", "noeul"]),
 ("og_01", "cover_01", "1부 비슷한 것끼리 묶기", "군집화 × 인물 구별", ["haru", "sia", "moa"]),
 ("og_02", "cover_02", "2부 줄였다가 되살리기", "오토인코더 × 구조 먼저", ["doctor", "haru", "fruitfly"]),
 ("og_03", "cover_03", "3부 핵심 몇 개만 남기기", "차원 축소 × 외형 고정값", ["doctor", "sia", "fruitfly"]),
 ("og_04", "cover_04", "4부 한 방향으로만 움직이기", "보간 × 베리에이션", ["doctor", "moa", "fruitfly"]),
 ("og_05", "cover_05", "5부 같이 따라오는 것", "연관 규칙 × 의상·소품", ["haru", "sia", "moa"]),
 ("og_06", "cover_06", "6부 튀는 컷 찾기", "이상치 탐지 × 컷 일관성", ["haru", "sia", "moa"]),
 ("og_07", "cover_07", "7부 빈 곳에서 새 인물", "밀도 추정 × 일일 알바", ["noeul", "haru", "sia", "moa"]),
 ("og_08", "cover_08", "8부 실전 연습장", "무리·압축·고정값·모집", ["haru", "doctor", "noeul"])]
os.makedirs(os.path.join(ROOT, "assets", "og"), exist_ok=True)
for key, cover, t1, t2, cast in ITEMS:
    cp = os.path.join(ROOT, "assets", "img", cover + ".webp")
    if os.path.exists(cp):
        im = Image.open(cp).convert("RGB"); w, h = im.size; nh = int(w * 630 / 1200)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh)).resize((1200, 630))
    else:
        im = Image.new("RGB", (1200, 630), "#ffffff"); d = ImageDraw.Draw(im)
        for x in range(0, 1200, 40):
            for y in range(0, 630, 40):
                if (x // 40 + y // 40) % 2 == 0: d.rectangle([x, y, x + 39, y + 39], fill="#f3f6fa")
        d.rectangle([0, 0, 1200, 8], fill="#0f8f84")
        d.text((60, 70), t1, font=ImageFont.truetype(F, 58), fill="#16212b")
        d.text((60, 160), t2, font=ImageFont.truetype(F, 36), fill="#0f8f84")
        d.text((60, 560), "안상선 · ahnboat lab", font=ImageFont.truetype(F, 24), fill="#5b6874")
        for i, c in enumerate(cast):
            f = Image.open(os.path.join(ROOT, "assets", "chars", f"{c}_e01.webp")).convert("RGBA").resize((220, 220), Image.NEAREST)
            im.paste(f, (1200 - 60 - 230 * (len(cast) - i), 330), f)
    im.save(os.path.join(ROOT, "assets", "og", key + ".jpg"), quality=82)
print("og done")
