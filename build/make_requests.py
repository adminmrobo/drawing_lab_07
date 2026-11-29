# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 07 · 비지도학습 편 — Genspark 그림 요청 꾸러미 생성.
python3 build/make_requests.py  →  docs/image_requests/*.txt, checklist.csv, 전체 zip
그림 하나 = ITEMS의 한 줄 = (키, 부, 쓰는 곳, 원본 번호, 그림 설명(한국어), 비율, 화풍, 등장인물, 장면 설명(영어))
원본 번호: 참고로 받은 그림 묶음에서 콘셉트·포즈·화풍·구도를 가져온 그림의 번호(없으면 0).
페이지의 A·B 프롬프트도 이 파일에서 가져간다."""
import os, csv, sys, zipfile, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")

# ---------------- 인물
CH = {
 "haru": "Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, small ahoge, big blue eyes)",
 "sia": "Sia (adult intern in her twenties, long straight jet-black hair, NO hair accessories at all, gray eyes, small silver stud earrings)",
 "moa": "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, adult male build, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads)",
 "noeul": "Noeul, the one-day part-timer (adult woman in her twenties, tall athletic build, SHORT copper-orange wolf-cut hair with a few lighter sun-bleached strands, EXACTLY ONE small gold hoop earring on her RIGHT ear (viewer's left side), green eyes, light freckles across the nose)",
 "judges": "three small dark navy silhouette judges with white dot eyes (one with a pink side-ponytail bow, one with a beret and teal round glasses, one with a cat-ear hood and yellow pompoms)",
}
OUT = {"haru": "lavender hoodie with white drawstrings over a white t-shirt, open white knee-length lab coat",
       "sia": "charcoal-black long-sleeved ankle-length maid dress, large gray bow at the collar, long white frilled apron",
       "moa": "camel knit cardigan over a white blouse, red and navy plaid bow tie, white frilled apron, long navy skirt",
       "doctor": "white lab coat over a black vest, white shirt and black tie",
       "noeul": "mustard-yellow work shirt with rolled-up sleeves, dark olive cargo pants, short orange canvas apron with one big front pocket, white sneakers"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"],
        "doctor": ["doctor_sheet.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "judges": [], "noeul": ["noeul_sheet.png ('7부_노을설정시트_가장먼저' 대화에서 만든 s7_3_sheet를 내려받아 이 이름으로 첨부)"]}

def who(k, outfit=None):
    if k in OUT:
        return CH[k] + ", wearing " + (outfit or OUT[k])
    return CH[k]

# ---------------- 화풍 (작품 이름 대신 특징 낱말로 적는다)
ST = {
 "pixel": "Art style (required): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading; no smooth gradients. Bright daytime laboratory, soft sunlight through large windows, clean white walls, light lavender, mint and pink accents. Match the attached references' colors and proportions in this pixel style.",
 "cel": "Art style: clean modern TV-anime cel shading, crisp confident lineart, two-tone shadows, bright saturated colors.",
 "gloss": "Art style: polished glossy digital anime illustration, detailed hair highlights, soft rim light, gentle bloom, high detail.",
 "semi": "Art style: semi-realistic anime illustration, soft painterly shading, realistic skin tones and fabric texture, cinematic lighting.",
 "rough": "Art style: loose digital pen sketch with confident wobbly lines and flat pastel color fills, light paper texture, character-sheet doodle feel.",
 "flat": "Art style: minimal flat illustration, thin brown outlines, only 4–5 flat colors, no shading, lots of empty pale cream space, calm deadpan humor.",
 "pen": "Art style: a phone photo of a simple black ballpoint-pen doodle on slightly gray paper, shaky hand-drawn lines, soft window light and a blurry warm light spot at the edge of the photo.",
 "gekiga": "Art style: dramatic Korean action-webtoon style, heavy black ink, sharp hatching, intense close-up, radial speed lines, slightly muted colors.",
 "manga_bw": "Art style: black-and-white manga screentone page, hard ink lines, halftone dots, dramatic speed lines.",
 "tvyellow": "Art style: flat American TV-cartoon look — every character drawn with bright yellow skin, bold uniform black outlines, big round white eyes with dot pupils, simple flat colors, overbite mouths. (Our own characters keep their own hair, outfits and accessories.)",
 "cg3d": "Art style: glossy 3D animated-film character render, smooth plastic-like skin, big expressive features, soft studio light.",
 "retro80": "Art style: 1980s TV-anime cel look with thick outlines, flat colors, slightly faded film colors, bold orange-red brush title space left blank.",
 "crowd": "Art style: warm painterly cartoon illustration with colored-pencil texture, rounded comedic faces, soft pastel wall, chaotic joyful energy.",
 "toy3d": "Art style: photograph of a real glossy vinyl 3D figure (designer-toy style, smooth matte plastic, big head and small body as a TOY OBJECT), shallow depth of field.",
 "plushphoto": "Art style: candid smartphone photograph taken through a car windshield on a cloudy highway day, slight reflections on the glass.",
 "photo": "Art style: photograph of a real object on a real desk, natural indoor light, slight phone-camera grain.",
 "composite": "Art style: anime characters composited onto a real photograph background — cel-shaded characters with soft realistic shadows on a photographic location.",
 "dressup": "Art style: simple dress-up-game 3D render look, smooth toon shading, slightly stiff poses, normal adult proportions shown from the chest up.",
 "vn": "Art style: visual-novel game screen — a clean cel-shaded character sprite standing on the left over a soft white background, an empty rounded white dialogue panel on the right (left completely blank).",
 "skeleton": "Layout: two side-by-side halves — LEFT: a finished cel-shaded anime illustration; RIGHT: the matching pose skeleton drawn as bright colored straight lines and dots (OpenPose-style keypoint lines) on a pure black background.",
 "heatmap": "Art style: clean anime full-body drawing on white, overlaid with a smooth rainbow heat-map color wash (blue–green–yellow–orange) like a fluid-simulation visualization, with thin dark gray curved arrows flowing past the figure from left to right.",
}

RULE = ("Rules: all humans are adults in their twenties (the Professor in his thirties) with adult proportions; super-deformed / chibi proportions only for toys, figures, plush or doodles of them. "
        "Camera at eye level or a gentle angle — no low-angle shots that emphasize legs, hips or chest; modest, fully covered outfits; no school uniforms. "
        "Draw only the characters described here — do not draw any existing anime, game or cartoon character, and no logos, emblems or signature costume designs from existing works. "
        "No text, letters, numbers, speech bubbles or watermarks inside the image. No weapons, no blood, no alcohol.")

ITEMS = []
def add(key, part, use, src, alt, ratio, style, chars, scene, outfit=None, extra="", bare=None, noref=False):
    ITEMS.append(dict(key=key, part=part, use=use, src=src, alt=alt, ratio=ratio, style=style, chars=chars, scene=scene, outfit=outfit or {}, extra=extra, bare=bare, noref=noref or bool(bare)))

RATIO = {"16:9": "wide 16:9", "2:3": "vertical 2:3", "1:1": "square 1:1", "3:4": "vertical 3:4", "9:16": "tall vertical 9:16", "4:3": "wide 4:3", "2:1": "wide 2:1", "4:5": "vertical 4:5", "2:5": "tall vertical 2:5", "1:2": "tall vertical 1:2", "5:7": "vertical 5:7", "5:6": "vertical 5:6", "3:2": "wide 3:2", "4:9": "tall vertical 4:9"}

def prompt(it):
    kind = "Photograph" if it["style"] in ("photo", "plushphoto", "toy3d") else ("Website top cover illustration" if it["style"] == "pixel" else "Illustration")
    head = f"{kind}, {RATIO[it['ratio']]}."
    ref = "" if it["noref"] else ("Match the attached reference images exactly for every lab character (face shape, hair, colors, accessories and their exact count and side)." if any(c in ("haru", "sia", "moa", "doctor", "fly", "bot", "noeul") for c in it["chars"]) else "")
    people = ("  - " + it["bare"]) if it["bare"] else "\n".join("  - " + who(c, it["outfit"].get(c)) for c in it["chars"])
    s = f"{head}\n{ST[it['style']]}\n{ref}\nScene: {it['scene']}\nCharacters:\n{people}\n"
    if it["extra"]:
        s += it["extra"] + "\n"
    if it["style"] == "pixel":
        s += "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright.\n"
    s += RULE
    return s.replace("\n\n", "\n")

# ================= 표지 9장 (픽셀)
add("cover_index", 0, "목차 표지", 0, "밝은 연구실 큰 코르크 보드에 꽂힌 그림 카드들이 실로 이어져 저절로 세 무리로 모이고, 하루·시아·모아가 보드를 보며 놀라는 장면. 오른쪽 문에는 빈 종이 공고와 문 너머의 실루엣 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "sia", "moa", "doctor", "fly"], "a huge corkboard covered with many small character drawing cards; colored strings link similar cards so the cards gather into three clusters (pink, black, beige) by themselves; Haru, Sia and Moa step back amazed, the Professor holds a clipboard, the Fruit Fly hovers with a magnifying glass; at the far right an open door with a blank paper notice and a soft unknown silhouette behind the frosted glass")
add("cover_01", 1, "1부 표지", 0, "큰 탁자 위 그림 카드 더미를 세 색깔 쟁반에 나눠 담는 하루·시아·모아, 쟁반 위를 돋보기로 나는 초파리와 빈 이름표를 급히 붙이는 주판봇 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "sia", "moa", "fly", "bot"], "a long table piled with picture cards; Haru, Sia and Moa sort them into three colored trays without reading any labels, the Fruit Fly hovers over the trays with a magnifying glass, AbaBot hurriedly sticks blank tags on cards and gets them mixed up")
add("cover_02", 2, "2부 표지", 0, "책상 위 빛 상자에서 하루의 그림이 좁은 깔때기 기계를 지나 점 몇 개로 줄었다가 반대편에서 다시 그림으로 되살아나는 장면 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "fly"], "a light-box desk with a funny brass funnel machine: on the left a detailed drawing of Haru goes in, in the narrow middle it becomes only seven glowing dots, on the right the drawing comes out again slightly simplified; Haru turns the crank, the Fruit Fly checks the dots")
add("cover_03", 3, "3부 표지", 0, "옷이 서로 다른 시아가 비치는 거울 세 개와 바닥에 그려진 두 화살표 축 앞에 선 시아 — 픽셀풍 표지", "16:9", "pixel",
    ["sia", "doctor"], "Sia stands in front of three tall mirrors; each mirror shows her in a different outfit (maid dress, raincoat, office suit) but the same face, same jet-black hair and no hair accessories; two big crossing arrows are painted on the floor like a graph axis; the Professor measures with a tape")
add("cover_04", 4, "4부 표지", 0, "레일 위를 미끄러지는 모아 — 레일을 따라 머리 모양이 짧은 단발에서 긴 포니테일까지 조금씩 바뀌는 연속 사진 같은 장면 — 픽셀풍 표지", "16:9", "pixel",
    ["moa", "fly"], "a straight floor rail across the lab; seven ghost copies of Moa stand along the rail like animation frames, her hairstyle changing a little at each step from a short bob to a long ponytail while face, headband, left-ear ribbon and outfit stay identical; the Fruit Fly holds a slider handle")
add("cover_05", 5, "5부 표지", 0, "옷걸이마다 소품이 실로 이어진 의상실에서 옷을 고르는 하루·시아·모아 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "sia", "moa", "bot"], "a bright costume room; clothes racks where every garment is tied by string to the props that usually come with it (an apron tied to a feather duster, a raincoat tied to an umbrella, a work vest tied to a barcode scanner); Haru, Sia and Moa follow the strings, AbaBot is tangled in strings")
add("cover_06", 6, "6부 표지", 0, "빨랫줄에 걸린 큰 컷 여섯 장 중 하나만 비뚤게 붉게 빛나고, 돋보기로 살피는 하루·시아·모아 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "sia", "moa", "fly"], "six large comic panels hang on a clothesline with wooden pegs; five show the same character consistently, one panel hangs crooked with a red glow; Haru, Sia and Moa inspect it with magnifying glasses, the Fruit Fly points at it")
add("cover_07", 7, "7부 표지", 0, "색 무리가 빛나는 바닥 지도의 어두운 빈 곳으로 앞치마를 든 짧은 주황 머리의 노을이 들어서고 하루·시아·모아가 반기는 장면 — 픽셀풍 표지", "16:9", "pixel",
    ["noeul", "haru", "sia", "moa"], "a giant glowing floor map with three colored glowing regions (pink, black, beige) and one dark empty area; Noeul steps into the empty area holding her orange apron and waves; Haru, Sia and Moa welcome her with confetti")
add("cover_08", 8, "8부(실전 연습장) 표지", 0, "작업대 네 곳이 있는 연구실 작업장 — 카드를 나누는 대, 깔때기 기계, 저울, 지도 책상 — 픽셀풍 표지", "16:9", "pixel",
    ["haru", "doctor", "fly", "bot"], "a workshop with four workbenches: a card-sorting table, a funnel compression machine, a balance scale with hair accessories on the plates, and a map desk with pins; Haru, the Professor, the Fruit Fly and AbaBot each work at one bench")

# ================= 1부 비슷한 것끼리 묶기 (군집화 × 인물 구별) — 원본 49·55·67·9 본문, 1·17·18·33·26·38·43·68 갤러리
add("s1_1_grid", 1, "1부 1단계", 49, "같은 은빛 가발을 쓴 하루·시아·모아가 세 번씩 나오는 아홉 장 얼굴 격자 — 머리색이 같아지니 누가 누군지 헷갈리는 그림", "1:1", "cel",
    ["haru", "sia", "moa"], "a 3×3 grid of nine square anime portrait shots with thin white gutters, like a 'which one is which' comparison grid; it is 'wig day' so Haru, Sia and Moa each appear three times all wearing the SAME long silver-white wig with blue eyes, in shuffled order, different backgrounds per tile (classroom-free indoor lab, blue sky, window); only small clues remain (Haru's two buns poke out, Moa's ribbon on her left ear, Sia has nothing)",
    outfit={"haru": "white lab coat", "sia": "white lab coat", "moa": "white lab coat"})
add("s1_2_group", 1, "1부 2단계", 55, "위에서 내려다본 단체 사진 — 연구실 사람들이 비슷한 사람끼리 세 무리로 모여 손을 흔드는 장면", "3:4", "cel",
    ["haru", "sia", "moa", "doctor", "fly", "bot"], "a high-angle group photo looking down at a crowd running toward the camera and waving, like a cheerful anime key-visual group shot; nine lab members naturally form three small clusters: Haru with two pink-haired lab helpers, Sia with two black-haired lab helpers, Moa with two beige-haired lab helpers (helpers are adult lab staff in plain lab coats, no faces of existing characters); the Professor, the Fruit Fly and AbaBot at the edges; white sheet background with faint graph-paper lines")
add("s1_3_band", 1, "1부 3단계", 67, "실사 초원 배경에 합성된 연구실 밴드 — 하루(기타)·시아(베이스)·모아(드럼)가 머리를 흔들어 얼굴이 가려져도 실루엣과 머리색으로 누구인지 보이는 그림", "2:1", "composite",
    ["haru", "sia", "moa"], "an outdoor band jam on dry grass in front of an old wooden barn (real photo background); Sia plays bass on the left, Moa plays drums in the back, Haru sings and plays electric guitar in front; everyone head-bangs so their faces are mostly hidden by flying hair — they can only be recognized by silhouette, hair color and accessories (Haru's two buns, Moa's headband and ribbon); amplifiers without brand names",
    outfit={"haru": "black t-shirt with a small plain fruit-fly symbol (no letters) over her hoodie", "sia": "black t-shirt with the same fruit-fly symbol, long black skirt", "moa": "black t-shirt with the same fruit-fly symbol, long navy skirt"})
add("s1_4_selfie", 1, "1부 4단계", 9, "옥상에서 셀카를 찍으며 껴안은 하루·시아·모아 — 셋의 대표색(분홍·검정·베이지)이 겉옷 색까지 뚜렷하게 나뉜 그림", "2:3", "cel",
    ["haru", "sia", "moa"], "a close three-person selfie on a rooftop with a chain-link fence and blue sky behind; Moa on the left smiles softly, Sia in the middle holds a pink phone toward the camera, Haru on the right hugs Sia laughing with eyes closed; each wears a jacket in her own signature color so the three color groups are clearly separated",
    outfit={"haru": "pink knit cardigan over a white shirt", "sia": "charcoal-black blazer over a gray turtleneck", "moa": "beige trench jacket over her cardigan"})
add("g1_collage5", 1, "1부 참고 갤러리", 1, "하루 한 사람의 다섯 장면 콜라주 — 윙크와 브이, 하늘 보는 옆얼굴, 손에 얼굴 괸 웃음, 뒷모습, 무릎 안고 앉기", "1:1", "cel",
    ["haru"], "a five-tile collage (two tiles on top, three on the bottom) of the same character in different moments: a wink with a peace sign, a side profile looking up at the sky with floating music notes, a big laugh with hands on cheeks, a back view walking away, sitting hugging her knees; soft white-blue background with small hearts and music-note doodles")
add("g1_wall_sia", 1, "1부 참고 갤러리", 17, "시아 한 사람으로 화면을 가득 채운 콜라주 배경화면 — 큰 얼굴과 작은 전신, 여러 옷과 표정", "9:16", "cel",
    ["sia"], "a phone wallpaper densely packed with dozens of overlapping images of the same character at different sizes — giant close-up eyes, small full-body poses, singing into a microphone, playing a guitar, wearing a hat, sleeping — many outfits (cardigan, hoodie, raincoat, maid dress) on a soft red-pink background",
    outfit={"sia": "various modest outfits"})
add("g1_wall_haru", 1, "1부 참고 갤러리", 18, "하루 한 사람으로 가득 찬 분홍빛 콜라주 배경화면 — 기타, 탁구채, 메뉴판, 공룡 후드 등 여러 장면", "9:16", "cel",
    ["haru"], "a phone wallpaper densely packed with dozens of overlapping images of the same character in many sizes and situations — holding a cherry blossom branch in the center, playing guitar, holding a table-tennis paddle, wearing a dinosaur hoodie, hiding behind a menu card, wearing sunglasses — pastel pink background",
    outfit={"haru": "various modest outfits including her lavender hoodie and a pink track jacket"})
add("g1_wall_moa", 1, "1부 참고 갤러리", 33, "모아의 여러 표정을 겹쳐 붙인 콜라주 배경화면 — 윙크, 화난 얼굴, 새침한 얼굴, 크게 웃는 얼굴", "9:16", "cel",
    ["moa"], "an overlapping collage wallpaper of the same character's many expressions — wink, angry shout with closed eyes, smug look, soft smile, holding a chocolate bar — pale gray-lilac background, soft pastel colors",
    outfit={"moa": "her cardigan outfit in most tiles and a plain lilac sweater in some"})
add("g1_phone2", 1, "1부 참고 갤러리", 26, "두 컷 나란히 — 왼쪽 탁자에 기대 전화하는 모아, 오른쪽 냄비 앞에서 전화 받으며 컵을 들여다보는 시아", "16:9", "cel",
    ["moa", "sia"], "a two-panel comic side by side: LEFT panel, Moa leans on a table and talks on her phone explaining something; RIGHT panel, Sia holds her phone to her ear and looks down at a red pot full of drinking glasses with a puzzled face (she misunderstood the rice-cooking instructions); empty white areas where speech would go (no bubbles)",
    outfit={"moa": "loose beige sweater", "sia": "dark navy sweater"})
add("g1_gekiga3", 1, "1부 참고 갤러리", 38, "극화체 두 단 — 위는 짙은 셔츠의 박사와 두 연구원이 팔짱 끼고 지켜보는 장면, 아래는 박사의 굳은 얼굴 클로즈업", "4:3", "gekiga",
    ["doctor"], "a two-tier dramatic panel: TOP, three serious men stand in an old lab courtyard watching something — the Professor in the center with two adult male lab colleagues (long hair, sunglasses) behind him; BOTTOM, an extreme close-up of the Professor's intense face looking sideways; sepia tone",
    outfit={"doctor": "dark open jacket over a light turtleneck"})
add("g1_chase", 1, "1부 참고 갤러리", 43, "세 장면 만화 — 큰 키의 시아가 다가오자 박사가 '스포일러 금지'라며 달아나는 쫓고 쫓기기", "1:1", "cel",
    ["sia", "doctor"], "a three-panel comic: big left panel, Sia walks calmly behind the Professor who walks with a grumpy side glance; small top-right panel, Sia speeds up, the Professor starts to run; bottom-right panel, the Professor sprints away covering his ears with speed lines while Sia chases (comedic 'no spoilers' chase); gray floor with sharp perspective lines",
    outfit={"sia": "yellow t-shirt and long red track pants", "doctor": "blue and white raglan t-shirt and black shorts"})
add("g1_duo", 1, "1부 참고 갤러리", 68, "실사 초원 배경에 합성된 두 사람 합주 — 베이스의 시아와 기타의 하루가 머리를 휘날리는 장면", "16:9", "composite",
    ["sia", "haru"], "two players head-banging on dry grass in front of a tall stack of black amplifiers without brand names and an old shed (real photo background): Sia plays a white bass on the left, Haru plays a black electric guitar on the right in a wide stance, hair flying so faces are hidden, a microphone stand on the right",
    outfit={"sia": "black t-shirt with a plain fruit-fly symbol, long black skirt", "haru": "pink track jacket, long navy skirt"})

# ================= 2부 줄였다가 되살리기 (오토인코더 × 구조 먼저) — 60·6·42·4 본문, 2·21·54·41·69·35 갤러리
add("s2_1_doodle", 2, "2부 1단계", 60, "종이에 볼펜으로 그린 하루 낙서를 휴대전화로 찍은 사진 — 번 두 개와 앞머리 줄 같은 핵심 선만 남은 아주 단순한 그림", "3:4", "pen",
    ["haru"], "a very simple doodle of Haru drawn with only about twenty pen lines: big round head, EXACTLY TWO buns on top shown as two small bumps, the center bangs streak shown as one filled stripe, round surprised eyes, a tiny body with one arm pointing sideways; the doodle is drawn on paper and photographed")
add("s2_2_flat", 2, "2부 2단계", 6, "색 네다섯 개로 줄인 플랫 그림 — 둥근 초파리 인형 더미 꼭대기에 무표정하게 앉은 하루", "3:4", "flat",
    ["haru"], "a huge cone-shaped pile of identical round yellow fruit-fly plush toys (simple round bodies, red dot eyes) fills the lower picture; Haru sits calmly on the very top with her eyes closed and slightly blushing cheeks, one tiny plush sitting on her head; low camera from the bottom of the pile looking up at the whole mountain")
add("s2_3_pose", 2, "2부 3단계", 42, "왼쪽은 완성된 하루 그림, 오른쪽은 같은 자세의 색 골격선 — 골격 몇 점에서 그림을 되살리는 장면", "9:16", "skeleton",
    ["haru"], "LEFT: Haru in a lively pose under a sunny tree, one arm stretched out to the side and the lab coat flaring behind her, waist-up three-quarter view; RIGHT: the matching keypoint skeleton of exactly that pose (head, shoulders, elbows, wrists, hips, knees) in colored lines on black")
add("s2_4_heat", 2, "2부 4단계", 4, "하루 전신 위에 열지도 색과 흐름 화살표를 겹친 그림 — 머리와 손끝처럼 되살리기 어려운 곳이 붉게 보이는 '복원 오차 지도'", "9:16", "heatmap",
    ["haru"], "Haru stands front-facing in a relaxed full-body pose; the heat-map wash is hottest (orange-red) on her face, two hair buns and fingertips, and cool (blue-green) on the plain coat and legs, like an error map")
add("g2_sheet", 2, "2부 참고 갤러리", 2, "하루 설정 시트 — 가운데 손을 허리에 얹은 뒷모습 전신, 왼쪽 옆모습, 오른쪽 표정 두 개", "2:3", "cel",
    ["haru"], "a character design sheet on white: center, a full-body back view with hands on hips showing the long hair falling to the knees; left, a bust side profile; right, two small head shots (surprised with sparkle marks, embarrassed with a sweat drop); small sparkle and lightning doodles; the bottom-left corner left empty for a big number later (do not draw any number)")
add("g2_book", 2, "2부 참고 갤러리", 21, "그리기 연습책 표지처럼 꾸민 그림 — 오른쪽에 블레이저 대신 랩코트를 휘날리는 하루 컬러 그림, 왼쪽 아래에 같은 인물의 연필 선화 여러 개", "4:5", "cel",
    ["haru"], "a drawing-workbook cover layout without any letters: on the right a full-color Haru turning with a bright smile, one fist raised, lab coat flaring; on the left and bottom, several unfinished pencil line drawings of Haru's head from different angles (step-by-step practice sketches); a magenta band across the bottom left blank; a large blank area at top left where a title would go",
    outfit={"haru": "white lab coat over a navy cardigan and a long plaid skirt"})
add("g2_bookphoto", 2, "2부 참고 갤러리", 54, "손에 든 그림 강좌책 사진 — 표지에 펜 태블릿을 든 하루와 꽃, 뒤로 책상 위 노란 인형과 초록 벌레 인형이 흐릿하게 보이는 사진", "3:4", "photo",
    ["haru", "fly"], "a hand holds up a paperback drawing-tutorial book toward the camera in front of a work desk with a keyboard and cables; the cover art shows Haru holding a stylus over a tablet surrounded by bright flowers, with a tiny cheerful fruit-fly mascot in the corner; behind the book, blurry plush toys (a yellow round bird plush in a deerstalker hat and a green caterpillar plush); no letters anywhere on the cover")
add("g2_vn", 2, "2부 참고 갤러리", 41, "게임 대화 화면 — 왼쪽에 윙크하는 하루 서 있는 그림, 오른쪽에 빈 대화 창", "2:1", "vn",
    ["haru"], "Haru stands on the left from the waist up with one hand on her hip, winking and smiling, in a plain summer camisole dress layered over a white t-shirt; the right side is an empty light-gray rounded panel with a thin scrollbar",
    outfit={"haru": "pale yellow sleeveless dress layered over a white t-shirt"})
add("g2_plush", 2, "2부 참고 갤러리", 69, "흐린 날 고속도로, 트럭 적재함에 묶여 실려 가는 거대한 하루 인형을 앞차 유리 너머로 찍은 사진", "3:4", "plushphoto",
    ["haru"], "a huge sitting plush doll of Haru (chibi plush proportions, big round head, two bun cushions, embroidered blue eyes, simple smile) strapped with ropes onto the flatbed of a long truck driving ahead on a highway with green hills; the license plate area is blank")
add("g2_package", 2, "2부 참고 갤러리", 35, "마트 진열대의 큰 쌀 포대 사진 — 포대 앞면에 분홍 바탕의 하루 그림과 쌀알이 보이는 둥근 창", "1:1", "photo",
    ["haru"], "a supermarket shelf photo of a big 10-kilogram paper rice sack standing among other sacks; the sack front shows a soft pink-toned illustration of Haru leaning casually with her hoodie, a round transparent window showing white rice grains, small heart doodles; all writing areas on the sack left blank")

# ================= 3부 핵심 몇 개만 남기기 (차원 축소 × 외형 고정값) — 40·24·34·31 본문, 8·22·29·12·14·19·10·59·63 갤러리
add("s3_1_select", 3, "3부 1단계", 40, "격투 게임 선택 화면처럼 꾸민 그림 — 양쪽에 대결 자세의 시아 두 명(도복과 작업복), 가운데 세계 지도와 열두 가지 옷을 입은 시아 얼굴 아이콘", "1:1", "cel",
    ["sia"], "a fighting-game character-select screen on a blue background without any letters: left, Sia in a white martial-arts training suit with a red headband in a fighting stance; right, Sia in green work overalls and boots in a boxing stance; top center, a bright world map with small blank flag shapes; bottom center, a 2-row grid of twelve portrait icons of Sia in twelve different costumes, one icon framed in blue and one in red",
    extra="Sia's long jet-black hair, gray eyes and NO hair accessories stay the same in every costume (the red headband in the training suit is the only exception and is part of that costume).")
add("s3_2_doodles", 3, "3부 2단계", 24, "회색 바탕 낙서 시트 — 기본 옷의 시아 서 있는 모습, 메이드복으로 쪼그려 앉은 모습, 티셔츠 차림으로 누워 게임기를 든 모습, 투덜대는 얼굴", "1:1", "rough",
    ["sia"], "a gray doodle sheet with five sketches of the same character: a grumpy bust shot, a standing three-quarter full-body pose rubbing one eye, a sitting pose hugging her knees with a phone lying beside her, a back-view walking pose, and lying on a bed holding a handheld game console with both hands",
    outfit={"sia": "her maid dress in two sketches, a plain white t-shirt and red track pants in two sketches, a gray hoodie in one"})
add("s3_3_front", 3, "3부 3단계", 34, "흰 바탕 정면 전신 기준도 — 한 팔을 머리 위로 올리고 바람에 머리와 치맛자락이 날리는 시아", "2:5", "cel",
    ["sia"], "a full-body standing reference pose on plain white with a soft floor shadow: Sia raises one arm over her head in a dance-like pose, the other hand in a light fist at her side, hair and long skirt swaying in a breeze; camera at chest height",
    outfit={"sia": "white shirt with a loosely tied gray-blue tie, long gray pleated skirt below the knee, black socks and brown loafers"}, extra="Draw it as an adult office-casual outfit (not a school uniform).")
add("s3_4_bench", 3, "3부 4단계", 31, "바닷가 산책로 벤치에 앉은 시아 — 커다란 검은 후드, 무릎 위로 모은 손, 반짝이는 바다", "9:16", "gloss",
    ["sia"], "Sia sits on a wooden seaside promenade bench with a metal railing and a sparkling sea and soft clouds behind, head tilted with a gentle smile, both hands resting on her knees, a black tote bag beside her; slightly tilted camera at bench height",
    outfit={"sia": "oversized black hoodie, long white pleated skirt to mid-calf, white socks and chunky black boots"})
add("g3_sofa", 3, "3부 참고 갤러리", 8, "햇빛 드는 거실 소파에 다리를 꼬고 앉은 시아 — 큰 흰 맨투맨에 곰 그림", "9:16", "gloss",
    ["sia"], "a sunny living room with a beige sofa, cushions and a plant; Sia sits sideways with legs crossed, hands on her knee, head tilted with a small smile; camera at seated eye level",
    outfit={"sia": "oversized white sweatshirt with a simple stitched bear print, long gray plaid skirt, black tights"})
add("g3_spring", 3, "3부 참고 갤러리", 22, "벚꽃 흩날리는 옛 건물 문 앞에서 큰 가방을 든 시아 — 바람에 옷자락이 흔들리는 봄 장면", "9:16", "gloss",
    ["sia"], "spring cherry blossoms falling in front of an old stone building with a clock tower and an iron gate; Sia stands by the stone pillar holding a large navy duffel bag with both hands in front, smiling and looking at the viewer, petals and her coat hem swaying in the wind; camera at eye level",
    outfit={"sia": "navy blazer-style jacket with gold buttons over a gray cardigan and white shirt, long gray plaid skirt below the knee, black tights"}, extra="Make it look like an adult going to a new job, not a school uniform.")
add("g3_stand", 3, "3부 참고 갤러리", 29, "흰 바탕 전신 — 한 손은 가슴에, 한 손은 허리에 얹고 미소 짓는 시아(남색 티셔츠와 흰 치마)", "2:5", "cel",
    ["sia"], "a full-body standing pose on plain white: one hand lightly on her chest, the other hand on her hip, head slightly tilted with a confident smile; camera at chest height",
    outfit={"sia": "navy short-sleeved t-shirt, white belted pleated skirt below the knee, white sneakers"})
add("g3_profile", 3, "3부 참고 갤러리", 12, "흰 바탕 옆모습 전신 — 두 손을 모아 입김을 부는 시아, 어깨에 멘 큰 가방", "1:2", "gloss",
    ["sia"], "a full-body side profile on plain white: Sia stands sideways blowing warm breath into her cupped hands, a large dark shoulder bag hanging behind her, a pink scrunchie on her wrist, tiny motion marks near her skirt hem",
    outfit={"sia": "thick cream knit cardigan with ribbed hem, long navy pleated skirt, black socks"})
add("g3_rain", 3, "3부 참고 갤러리", 14, "얇은 선의 파스텔 그림 — 반투명 우비를 입고 분홍 우산을 든 시아", "1:1", "rough",
    ["sia"], "Sia stands holding a pink polka-dot umbrella over her shoulder, smiling, small sparkles and rain drops around; her long black hair flows down; plain white background",
    outfit={"sia": "translucent white hooded raincoat through which a teal dress is faintly visible, yellow rain boots"})
add("g3_coat", 3, "3부 참고 갤러리", 19, "은행잎 떨어지는 길가 벤치에 앉은 시아 — 크림색 트렌치코트와 버건디 원피스", "2:3", "gloss",
    ["sia"], "an autumn street corner with a brick wall, a glass door and falling ginkgo leaves; Sia sits on a stone bench with hands between her knees, a small black handbag beside her, warm side light; slightly high camera",
    outfit={"sia": "cream trench coat over a burgundy knit dress to mid-calf, black lace-up boots"})
add("g3_office", 3, "3부 참고 갤러리", 10, "사무실 의자에 앉아 턱을 괸 시아 — 남색 정장, 노트북, 블라인드 빛", "2:3", "semi",
    ["sia"], "a bright office with window blinds and a plant; Sia sits on an office chair turned toward the viewer, resting her cheek on her hand on the desk next to a laptop, calm smile; camera at seated eye level",
    outfit={"sia": "navy suit jacket and matching straight trousers, white shirt"})
add("g3_point", 3, "3부 참고 갤러리", 59, "흰 바탕에 청록 삼각형 무늬 — 바닥에 앉아 윙크하며 두 손가락으로 가리키는 시아", "3:4", "gloss",
    ["sia"], "Sia sits on the floor with legs folded to one side, leaning forward and pointing both index fingers at the viewer with a playful wink and a big grin; a big teal triangle shape behind her on white; camera at her eye level",
    outfit={"sia": "brown suede jacket over a cream cable-knit sweater, wide brown trousers, white sneakers"}, extra="Adult casual look: no bow or ribbon tie, no plaid skirt, no loose socks.")
add("g3_sport", 3, "3부 참고 갤러리", 63, "파란 하늘 아래 운동하러 가는 시아 — 큰 검은 맨투맨과 운동복 바지, 물병", "2:3", "gloss",
    ["sia"], "a sunny city street with a blue sky; Sia walks toward the viewer with one hand behind her head and a clear water bottle in the other hand, relaxed smile; camera at chest height, framed from the knees up",
    outfit={"sia": "oversized black sweatshirt with white side stripes (no letters), loose black jogger pants"})

# ================= 4부 한 방향으로만 움직이기 (보간 × 베리에이션) — 61·48·71·57 본문, 11·56·46·65·45·51·53 갤러리
add("s4_1_hair4", 4, "4부 1단계", 61, "모아 네 컷 스케치 — 머리를 묶어 올리는 뒷모습, 단발, 앞머리를 일자로 자른 얼굴, 땋은 머리에 안경", "3:4", "rough",
    ["moa"], "a white sheet with four quick colored sketches of the same character: top-left, tying her hair up into a high ponytail with both hands, seen from behind three-quarter; top-right, short bob haircut with headphones around her neck; bottom-left, straight-cut blunt bangs with a surprised face; bottom-right, a loose side braid and red glasses adjusting them with one hand",
    outfit={"moa": "pink track jacket in all four sketches"}, extra="The white headband and the ribbon over her LEFT ear stay in every sketch.")
add("s4_2_hair9", 4, "4부 2단계", 48, "모아 머리 모양 아홉 가지 격자 — 얼굴·옷·표정은 같고 머리만 단발·옆 땋기·포니테일·트윈테일·원래·웨이브·번·앞머리 없음·양 갈래 땋기로 바뀌는 그림", "4:5", "cel",
    ["moa"], "a 3×3 grid of bust portraits on a warm yellow background, with an empty black strip under each portrait (no text): the SAME face, outfit and neutral expression in every tile, only the hairstyle changes — short bob, side braid, high ponytail, twin tails, original long wavy hair (center), soft waves, two buns, no bangs, double braids with round glasses",
    outfit={"moa": "white shirt with a loose black tie and a thin black choker"}, extra="The white headband and the ribbon over her LEFT ear stay in every tile.")
add("s4_3_expr20", 4, "4부 3단계", 71, "모아 표정 스무 가지 시트 — 머리·옷·각도는 같고 표정만 기쁨·폭소·잔잔한 미소부터 화남·울음·졸음까지 바뀌는 4줄 5장 그림", "4:5", "cel",
    ["moa"], "an expression sheet with 4 rows × 5 bust portraits on white, with an empty white strip under each portrait (no labels): the same angle, hair and outfit, only the expression changes in this order — joyful smile, bursting laughter, gentle smile, affectionate smile with cheek on hand, embarrassed; intensely embarrassed red face, playful grin with wink, smug smile, curious, deep in thought with a finger on chin; surprised, shocked, worried, slightly nervous with sweat, annoyed; furious with an anger mark, pouting, crying while wiping tears, relieved with closed eyes, sleepy",
    outfit={"moa": "sleeveless cream mandarin-collar blouse with a gold knot button over a thin white long-sleeve top"})
add("s4_4_steps", 4, "4부 4단계", 57, "같은 각도로 네 단 쌓은 모아 얼굴 — 의기양양한 웃음에서 점점 질려 가는 얼굴까지 같은 방향으로 한 단계씩 바뀌는 그림", "4:5", "cel",
    ["moa"], "four horizontal strips stacked vertically, each a cropped close-up of the same face at the same angle, on a lilac wave-pattern background with an empty white area to the right of each strip: 1) smug grin with half-closed eyes, 2) wide gleeful smile, 3) blank shocked dot eyes with a small frown, 4) horrified gloomy face with dark shading over the eyes",
    outfit={"moa": "her cardigan outfit; in strip 1 she also wears a small black beret"})
add("g4_pat", 4, "4부 참고 갤러리", 11, "위에서 내민 손이 모아의 머리를 쓰다듬고, 모아가 눈을 감고 활짝 웃는 클로즈업", "3:4", "cel",
    ["moa"], "a close-up from slightly above: a hand reaches in from the top edge and pats Moa's head, three small yellow pop lines; Moa closes her eyes and laughs happily with blushing cheeks; plain cream background",
    outfit={"moa": "her cardigan outfit, also wearing a headband with soft cat-ear shapes on top of her white headband"})
add("g4_react4", 4, "4부 참고 갤러리", 56, "두 줄 네 단 — 왼쪽은 하루와 동료가 장난치는 장면들, 오른쪽은 그걸 보며 점점 놀라고 화가 나는 박사 얼굴", "4:5", "cel",
    ["haru", "doctor"], "a 4-row × 2-column reaction meme layout: left column shows four short lab scenes (Haru and an adult male colleague giving peace signs as old friends, chatting closely over coffee, sharing earbuds, walking down a sunny hallway together); right column shows the Professor in an office chair reacting more and more strongly in each row — calm, shocked, screaming, then glowing red eyes with comic red laser beams; empty yellow strips at the bottom of the left panels (no text)")
add("g4_hoodie2", 4, "4부 참고 갤러리", 46, "두 단 반응 — 위는 고개를 돌리며 손사래 치는 모아, 아래는 손가락으로 가리키며 씩 웃는 모아(큰 후드 차림)", "1:1", "rough",
    ["moa"], "a two-row reaction meme on white: top, Moa turns her head away with closed eyes and raises a hand to refuse; bottom, Moa points at the viewer with a smug grin; empty white space on the right of each row (no text)",
    outfit={"moa": "oversized blue hoodie with drawstrings, sleeves covering her hands"})
add("g4_expect", 4, "4부 참고 갤러리", 65, "기대와 현실 두 쪽 — 왼쪽은 반짝이는 3D 만화풍으로 웃는 모아, 오른쪽은 같은 얼굴이 흑백 공포 조명으로 일그러진 모아", "1:1", "cg3d",
    ["moa"], "a two-column expectation-versus-reality meme: top of each column is an empty white area; LEFT bottom, Moa rendered as a glossy 3D animated-film character with a wide friendly smile on a gray background; RIGHT bottom, the same 3D face in grainy black-and-white with harsh shadow covering one eye and a creepy stretched grin")
add("g4_point", 4, "4부 참고 갤러리", 45, "검은 바탕에 크기가 다른 모아 둘 — 작은 모아는 신나서 가리키고, 큰 모아는 의미심장하게 웃으며 가리키는 장면", "4:5", "cel",
    ["moa"], "a black background: a small Moa on the left points excitedly to the right with an open-mouth smile; a larger Moa on the right points back with a sly smile; empty space above each for later captions (no text)",
    outfit={"moa": "black dress with a white ribbon tie"})
add("g4_bighead", 4, "4부 참고 갤러리", 51, "자기 얼굴만 한 거대한 모아 머리 쿠션을 머리 위로 든 채 땀 흘리며 허둥대는 모아", "5:7", "cel",
    ["moa"], "Moa struggles to hold up a giant round cushion shaped like her own smiling head (soft toy proportions, big glossy eyes) above her shoulders, sweating and flustered with an open mouth; plain white background",
    outfit={"moa": "her cardigan outfit with the long navy skirt below the knee"},
    extra="Moa herself has normal adult proportions (about seven heads tall, adult face and figure); only the head-shaped cushion is cartoonish.")
add("g4_snake", 4, "4부 참고 갤러리", 53, "꽃무늬 분홍 기모노를 입은 모아의 목과 허리에 순한 흰 뱀이 감겨 있고, 모아가 울상으로 굳어 있는 새해 그림", "5:6", "cel",
    ["moa"], "a bright golden-yellow textured background; Moa in a pink floral kimono with a dark obi stands frozen with fists raised and teary panicked eyes, while a calm white snake with red eyes is loosely draped around her shoulders and waist; a tall empty area on the left where calligraphy would go (no characters)",
    outfit={"moa": "pink floral kimono with a dark patterned obi and a red cord"})

# ================= 5부 같이 따라오는 것 (연관 규칙 × 의상·소품) — 27·47·52·23 본문, 37·44·74·50·20·32·30 갤러리
add("s5_1_maid", 5, "5부 1단계", 27, "장식 액자 무늬 앞, 깃털 먼지떨이를 어깨에 걸치고 옆을 보며 웃는 시아 상반신", "5:7", "cel",
    ["sia"], "a bust shot in front of an ornate beige line-art frame pattern: Sia holds a long feather duster over her shoulder with both hands, looking at the viewer with a small closed-mouth smile and a tiny sweat drop; slight grain texture, soft gray shading")
add("s5_2_booth", 5, "5부 2단계", 47, "밤의 공중전화 부스 안 — 녹색 전화로 통화하며 웃는 시아와 등을 보인 하루, 형광등 빛과 흐린 거리 불빛", "2:3", "semi",
    ["sia", "haru"], "inside a green public phone booth at night under a cold fluorescent light, rain-blurred city lights outside; Sia leans on the phone shelf holding a green receiver to her ear with a calm smile; Haru stands in the foreground seen from behind with a guitar case on her back; a vintage suitcase on the floor; camera at eye level (not from below)",
    outfit={"sia": "beige long coat over a gray vest and a long gray skirt, red tights, red newsboy cap", "haru": "red and white varsity jacket over her hoodie, long dark skirt, black knee socks and boots"})
add("s5_3_winter", 5, "5부 3단계", 52, "회색 바탕, 털 장식 하늘색 겨울 코트에 귀마개를 한 모아가 김 나는 머그 두 개를 들고 눈에서 빛을 내며 이를 드러내고 웃는 개그 장면", "2:3", "gloss",
    ["moa"], "a dark gray studio background with a dramatic dark horizontal band; Moa stands holding two steaming mugs of cocoa raised at shoulder height like trophies, grinning widely with comically glowing pink eyes and two red light streaks from her eyes; camera at eye level, framed from the knees up",
    outfit={"moa": "light blue double-breasted winter coat with white fur trim on the collar, cuffs and hem, white fluffy earmuffs, blue gloves, long white tights, brown boots"})
add("s5_4_store", 5, "5부 4단계", 23, "편의점 계산대에서 컵라면 바코드를 찍으며 윙크하는 하루 — 남색 조끼에 회색 긴소매, 뒤로 진열대", "1:1", "cel",
    ["haru"], "a convenience-store checkout counter with shelves of plain unbranded boxes behind; Haru scans a cup-noodle container with a corded barcode scanner, winking with a sheepish grin and a sweat drop; a small empty thought bubble shape with a pressed-hands icon (no text)",
    outfit={"haru": "plain navy zip-up work vest with a teal stripe and a blank name tag, gray long-sleeve shirt"})
add("g5_collab", 5, "5부 참고 갤러리", 37, "대각선으로 나뉜 배경화면 — 위는 사탕을 향해 손을 뻗는 하루, 아래는 막대 사탕을 물고 혀를 내민 모아(둘 다 빨간 재킷)", "9:16", "cel",
    ["haru", "moa"], "a phone wallpaper split diagonally by a black stripe: TOP half on a lilac grid background, Haru reaches out toward a floating pink lollipop with a surprised face; BOTTOM half on a pink grid background, Moa holds a pink lollipop and sticks her tongue out playfully",
    outfit={"haru": "red jacket over a white shirt and black tie", "moa": "red jacket over a white shirt and black tie"})
add("g5_suit", 5, "5부 참고 갤러리", 44, "붉은 몸에 맞는 실험 슈트의 시아 반실사 클로즈업 — 어깨 패드, 목의 장치, 가슴에 초파리 문양", "2:3", "semi",
    ["sia"], "a dramatic semi-realistic close-up portrait with warm red light and flying hair strands: Sia looks straight at the viewer with a serious expression",
    outfit={"sia": "a red and black protective lab test suit with rounded shoulder pads, a black collar device and a small fruit-fly emblem on the shoulder (our own design, no numbers)"})
add("g5_knight", 5, "5부 참고 갤러리", 74, "푸른 하늘 아래 판금 갑옷의 모아가 장난감 칼을 치켜들고, 앞쪽에 연극용 판지 괴물 소품이 흐릿하게 보이는 장면", "3:4", "semi",
    ["moa"], "a bright blue sky with sun flare and an airplane far away; Moa in shining plate armor over a long white tabard raises a toy foam sword with a big fearless laugh, reaching her other hand forward; in the blurry foreground, a cardboard stage-play monster hand and a painted cardboard dragon head (props); camera at chest height",
    outfit={"moa": "silver plate armor with chainmail sleeves over a long white and teal tabard, leather belt with a small fruit-fly plush pouch"}, extra="No blood, no injuries; the sword is a foam stage prop.")
add("g5_lnovel", 5, "5부 참고 갤러리", 50, "80년대 셀 애니풍 표지 구도 — 팔짱 끼고 서로 노려보는 시아와 모아, 뒤에 투구 쓴 두 사람", "4:5", "retro80",
    ["sia", "moa", "doctor", "bot"], "a light-novel cover composition on white: Sia (left) and Moa (right) stand back to back with arms crossed, glaring at each other with open-mouth arguing faces; behind them, the Professor in a silver visor helmet and a red military-style jacket (left) and AbaBot wearing a silver visor helmet (right); large empty areas at the top and right where a red brush title would go",
    outfit={"sia": "burgundy jacket over a lavender frilled blouse and a long burgundy skirt", "moa": "coral-pink fitted uniform-style jacket with a gold zipper line and a black belt, white trousers"})
add("g5_grass", 5, "5부 참고 갤러리", 20, "풀밭에 누워 위를 올려다보는 하루를 바로 위에서 찍은 장면 — 흰 꽃, 햇빛 번짐", "1:1", "gloss",
    ["haru"], "camera directly overhead looking down at Haru lying on her back in green grass with small white flowers, her long hair spread out around her head, big blue eyes looking up at the viewer with a soft surprised face; warm sun flare",
    outfit={"haru": "purple frilled long-sleeved blouse buttoned up to the collar with a black ribbon"})
add("g5_window", 5, "5부 참고 갤러리", 32, "창가 선반에 걸터앉아 고개를 기울이며 웃는 모아 — 흰 긴소매 블라우스에 하늘색 리본", "9:16", "gloss",
    ["moa"], "a bright room with a large window and a blue-gray locker cabinet; Moa leans against the window sill, half-sitting, head tilted with a gentle smile, sunlight from the window; camera at her eye level, framed from the knees up",
    outfit={"moa": "white long-sleeve sailor-collar style blouse with a light blue bow (styled as adult casual wear), long navy skirt below the knee, a white scrunchie in her hair"}, extra="Adult casual look, not a school uniform.")
add("g5_kneel", 5, "5부 참고 갤러리", 30, "다다미방 이불 위에 무릎 꿇고 앉아 위를 올려다보며 웃는 시아 — 남색 재킷과 빨간 리본", "4:9", "gloss",
    ["sia"], "a Japanese-style room with tatami and a sliding door; Sia kneels upright on a white futon (seiza), hands resting on her lap, looking up with a shy smile; camera at kneeling eye level",
    outfit={"sia": "charcoal knit office cardigan over a cream high-neck blouse, long gray A-line skirt to the ankles, gray tights"}, extra="Adult office look: no blazer, no bow or ribbon tie, no pleated skirt.")

# ================= 6부 튀는 컷 찾기 (이상치 탐지 × 컷 일관성) — 70·58·25·36 본문, 64·39·66·62·15 갤러리
add("s6_1_six", 6, "6부 1단계", 70, "여섯 컷 연대기 — 책상 앞의 하루가 해마다 일하는 방식이 바뀌고 작은 주황 초파리 조수들이 점점 늘어나는 이야기", "1:1", "flat",
    ["haru", "fly"], "a 2×3 comic grid with an empty white title strip above each panel (no text); the same Haru in every panel: 1) typing at a desktop computer with a coffee mug, 2) relaxing on a beanbag with a laptop and bubble tea, 3) pointing while five tiny orange fruit-fly helpers type on small laptops, 4) giving instructions to one big orange fruit-fly leader who directs four small ones, 5) sitting alone on the floor sadly with a box of desk items while the fruit-flies work, 6) the fruit-flies playfully bonk Haru with spoons as she falls back crying comically",
    outfit={"haru": "black hoodie and dark jeans in every panel"}, extra="Draw the helpers as tiny cute orange fruit flies (not starburst shapes).")
add("s6_2_doors", 6, "6부 2단계", 58, "두 단 복도 장면 — 문 세 곳에서 시아·모아·박사가 고개를 내밀고, 하루가 넷째 문을 두드리자 색종이가 터져 나와 하루가 뒤로 넘어지는 개그", "1:1", "cel",
    ["haru", "sia", "moa", "doctor"], "two stacked panels of the same hallway with four doors: TOP, Sia, Moa and the Professor peek out of the first three doors with curious smiles while Haru knocks on the fourth door; a red carpet runner on the floor; BOTTOM, the fourth door bursts open with a confetti cannon blast and Haru tumbles backward comically, the three still peeking; plain door signs without any symbols")
add("s6_3_react", 6, "6부 3단계", 25, "경기장 배경 두 줄 반응 — 위 줄은 시무룩한 시아와 신난 모아, 아래 줄은 울상이 된 시아와 기뻐 우는 모아(아래 줄 모아만 귀마개가 바뀌어 있음)", "1:1", "dressup",
    ["sia", "moa"], "two rows in front of a blurred stadium with red seats and green grass; in each row Sia (left) and Moa (right) are shown from the chest up; TOP row: Sia gritting her teeth unhappily, Moa smiling brightly; BOTTOM row: Sia crying with tear streaks, Moa crying happy tears with closed eyes; a white empty box at the left of each row (no text)",
    outfit={"sia": "white shirt and a dark ribbon", "moa": "dark jacket"}, extra="Deliberate inconsistency for the lesson: in the BOTTOM row only, Moa wears round fluffy bread-shaped earmuffs that she did not wear in the top row.")
add("s6_4_eyes", 6, "6부 4단계", 36, "극화체 위아래 집중선 사이로 화면을 노려보는 하루의 눈 클로즈업 — 가운데에 경고 줄이 가득한 빈 창", "2:3", "gekiga",
    ["haru"], "an extreme close-up of Haru's intense wide eyes and furrowed brows between two black-and-white radial speed-line bursts at the top and bottom; across her face floats a light computer warning list window filled with small yellow triangle icons and gray bars (no readable text)")
add("g6_brawl", 6, "6부 참고 갤러리", 64, "베개 싸움이 벌어진 연구실 — 머리 대신 둥근 기호 판을 쓴 연구원들이 엉켜 싸우고, 앞의 주판봇은 의자에 기대 뒷짐 지고 구경하는 장면", "3:2", "cel",
    ["bot"], "a messy lab room full of flying paper; about ten adult lab staff with round blank colored circle masks over their faces (each circle a different plain color with a simple geometric shape, no logos) wrestle and pillow-fight; in the foreground AbaBot sits relaxed in an office chair seen from behind with hands behind its head")
add("g6_uiux", 6, "6부 참고 갤러리", 39, "두 단 비교 — 위는 깔끔한 애니풍의 모아, 아래는 막 일어나 머리가 사방으로 뻗친 박사의 반실사 얼굴", "1:1", "semi",
    ["moa", "doctor"], "two stacked panels with an empty white area on the right of each (no text): TOP, a neat clean anime-style Moa leaning forward over a desk with a gentle smile; BOTTOM, the Professor's semi-realistic face just woken up, hair sticking out wildly in every direction, tired blank stare, no glasses",
    outfit={"moa": "high-neck white blouse buttoned up to the collar under a beige knit cardigan", "doctor": "white lab coat over a black vest, white shirt and black tie, and NO glasses (he just woke up)"})
add("g6_sketch", 6, "6부 참고 갤러리", 66, "회색 러프 만화 두 장면 — 왼쪽은 휴대전화로 셀카를 찍는 모아, 오른쪽은 그 사진을 받아 보고 눈을 감고 행복해하는 시아", "4:3", "manga_bw",
    ["moa", "sia"], "a rough grayscale manga sketch page with a hand-drawn panel border: LEFT, Moa sits hugging one knee and takes a selfie with a phone near her face, smiling; small round icon of Moa in the corner; RIGHT, Sia looks at her phone with closed eyes and a dreamy blissful smile, little sparkle and heart marks around; empty speech areas (no text)",
    outfit={"moa": "loose oversized jacket over a tank top and long sweatpants", "sia": "loose t-shirt"})
add("g6_yellow", 6, "6부 참고 갤러리", 62, "노란 피부 TV 만화풍 두 단 — 위는 고전 대수책을 들고 놀란 박사, 아래는 두꺼운 현대 대수책을 들고 멍해진 박사", "1:1", "tvyellow",
    ["doctor"], "two stacked panels in a pink-walled living room with a corner cabinet: TOP, the Professor sits on a sofa holding an old algebra book with a painted portrait cover, eyes wide in surprise; BOTTOM, the Professor sits deep in the sofa holding a thick black modern-algebra book with colorful overlapping circles on the cover, staring blankly; a blank white card floats in each panel where a formula would go (no text)")
add("g6_press", 6, "6부 참고 갤러리", 15, "기자회견 탁자 사진처럼 — 노란 우비의 하루 피규어를 손으로 소개하는 박사, 마이크와 종이 더미", "4:5", "photo",
    ["doctor", "haru"], "a press-conference table with a microphone and papers, a dark blue backdrop: the Professor sits behind the table and gestures toward a small vinyl figure of Haru standing on the table (toy proportions, big head, yellow raincoat with hood up, green rain boots, holding a little shepherd-style staff); realistic photo lighting, the Professor drawn semi-realistically",
    extra="The figure is our character Haru as a toy object.")

# ================= 7부 빈 곳에서 새 인물 (밀도 × 일일 알바) — 72·3·28·5 본문, 16 갤러리 + 표정 시트
add("s7_1_welcome", 7, "7부 1단계", 72, "연구실 창립 기념일 소동 — 동물 인형과 소품이 뒤엉킨 연구원 무리 왼쪽, 오른쪽에서 두 팔을 들고 들어오는 새 얼굴 노을", "16:9", "crowd",
    ["noeul", "haru", "sia", "moa", "doctor", "fly", "bot"], "a chaotic joyful anniversary party in the lab: on the left a crowded pile of lab members (Haru, Sia, Moa, the Professor, AbaBot, the Fruit Fly and several adult lab staff) tangled with ducks, cats, a goat, honey jars and balloons, all with comic surprised faces; on the right, Noeul walks in alone with both arms raised and a big grin, a little woven basket balanced on her head; a paper garland across the top with blank flags")
add("s7_2_poster", 7, "7부 2단계", 3, "세로 소개 포스터 — 레이싱 슈트 같은 주황 작업복의 노을이 헬멧을 옆구리에 끼고 서 있고, 옆으로 깃발과 장비 상자", "9:16", "semi",
    ["noeul"], "a vertical character-introduction poster: Noeul stands confidently in a full-body pose holding a helmet under one arm, a tall banner with a plain fruit-fly symbol behind her, equipment cases with the same symbol, glossy floor reflections; empty vertical bands on the left and right where title text would go (no text); camera at chest height",
    outfit={"noeul": "orange and white zip-up work suit (fully closed to the collar) with a fruit-fly symbol on the chest, white gloves, white work boots"})
add("s7_3_sheet", 7, "7부 3단계", 28, "노을 설정 시트 — 정면 전신 둘, 얼굴 표정 셋, 옆모습 하나, 오른쪽 아래 빈 이름 자리", "3:2", "rough",
    ["noeul"], "a character design sheet on a warm off-white background: left, a full-body standing pose touching her cheek with one hand; center top, a head shot with a slightly puzzled look; center bottom, a head shot with a toothy grin; center right, a full-body pose with one arm raised behind her head; right, a three-quarter bust side view showing the gold hoop earring on her RIGHT ear; bottom-right corner empty for a name block (no text)",
    noref=True, extra="This sheet fixes Noeul's design for every later image: short copper-orange wolf-cut, ONE gold hoop on the RIGHT ear, green eyes, freckles, tall build.")
add("s7_4_magazine", 7, "7부 4단계", 5, "잡지 콜라주 소개 — 왼쪽 큰 얼굴로 턱을 괸 노을, 오른쪽 작업복 전신, 하프톤 점과 찢긴 종이, 종이로 접은 초파리", "3:4", "cel",
    ["noeul"], "a magazine-style collage page: a big bust of Noeul on the left resting her chin on her hand with a soft confident smile; a smaller full-body of Noeul on the right standing with hands holding a small toolbox in front; a cropped strip of her eyes at the top; background of torn paper, halftone dots, plaid patches and origami fruit flies in orange and teal; empty sticker-like boxes where captions would go (no text)",
    outfit={"noeul": "mustard knit vest over a white shirt with sleeves rolled up, olive cargo pants, white sneakers, an orange beret"})
add("g7_expr", 7, "7부 갤러리", 71, "노을 표정 스무 가지 시트 — 4줄 5장, 머리와 옷은 같고 표정만 바뀌는 그림", "4:5", "cel",
    ["noeul"], "an expression sheet with 4 rows × 5 bust portraits on white, empty strip under each (no labels): same angle, hair and outfit; expressions in order — joyful smile, bursting laughter, gentle smile, affectionate smile with cheek on hand, embarrassed; intensely embarrassed, playful wink, smug smile, curious, deep in thought; surprised, shocked, worried, nervous with sweat, annoyed; furious, pouting, crying, relieved, sleepy")
add("g7_figure", 7, "7부 갤러리", 16, "기자회견 탁자 위 노을 피규어 사진 — 큰 머리 작은 몸의 비닐 장난감, 주황 앞치마와 공구 상자", "1:1", "toy3d",
    ["noeul"], "a vinyl designer-toy figure of Noeul standing on a dark blue press-conference table next to a microphone: toy proportions with a big head and small body, short copper-orange hair, gold hoop on the right ear, mustard shirt and orange apron, holding a tiny toolbox; blurred dark backdrop")

# ================= 직접 만들기 B 14장 (원리를 하나 빼거나 바꾼 비교 그림). A는 같은 부의 본문 그림을 쓴다.
B = []  # (부, 순서, A 키, B 키, 제목, 목표, B 제목, B 설명, B 장면, 바꾼 의상, 확인 [(문장, 원리 앵커)], B 화풍 또는 None)
def addB(no, i, akey, bkey, title, goal, btitle, balt, bscene, check, outfit=None, extra="", style=None, bare=None):
    a = [x for x in ITEMS if x["key"] == akey][0]
    add(bkey, no, f"{no}부 직접 만들기 {i} B", a["src"], balt, a["ratio"], style or a["style"], a["chars"], bscene, outfit=outfit if outfit is not None else a["outfit"], extra=extra, bare=bare)
    B.append(dict(no=no, i=i, key=akey, b_key=bkey, title=title, goal=goal, b_title=btitle, check=check))

addB(1, 1, "s1_3_band", "m1_1b", "얼굴이 가려져도 누구인지", "얼굴이 머리에 가려지는 합주 장면에서, 셋의 머리색과 장식이 다르면 구별되고(A) 같으면 구별이 안 되는지(B) 비교합니다.",
     "B — 원리 빼기: 셋을 같은 머리색·같은 옷으로", "합주하는 세 사람이 모두 같은 갈색 머리와 같은 검은 옷 — 얼굴이 가려지자 누가 누군지 알 수 없는 그림",
     "the same outdoor band jam on dry grass (real photo background), all three players head-banging with faces hidden; but all three now have the SAME medium-length brown hair with no buns, no headband, no ribbon, and identical black t-shirts and black skirts",
     [("A에서 얼굴 없이도 하루·시아·모아를 가려낼 수 있나", "#s3"), ("B에서 가려낼 단서가 하나라도 남았나", "#s1"), ("구별에 쓰인 단서는 실루엣·색·장식 가운데 무엇이었나", "#s4")],
     bare="three adult women in their twenties (a singer-guitarist in front, a bassist on the left, a drummer behind), all with the SAME medium-length brown hair and no hair accessories, all in identical plain black t-shirts and long black skirts")
addB(1, 2, "s1_4_selfie", "m1_2b", "대표색으로 무리 나누기", "셋이 붙어 있는 셀카에서 대표색이 나뉘면(A) 한눈에 세 사람으로 읽히고, 색을 하나로 맞추면(B) 한 덩어리로 읽히는지 봅니다.",
     "B — 원리 빼기: 겉옷 색을 모두 같은 회색으로", "같은 셀카 구도에서 세 사람 모두 같은 회색 겉옷 — 셋이 한 덩어리로 보이는 그림",
     "the same three-person rooftop selfie composition, but all three wear the SAME light gray cardigan over a white shirt, so the clothing gives no color grouping",
     [("A에서 분홍·검정·베이지 세 무리로 나뉘어 보이나", "#s4"), ("B에서 사람 경계가 머리색에만 의지하나", "#s2"), ("화면을 흐리게 보면 A·B 각각 몇 덩어리로 보이나", "#s2")],
     outfit={"haru": "light gray cardigan over a white shirt", "sia": "light gray cardigan over a white shirt", "moa": "light gray cardigan over a white shirt"})
addB(2, 1, "s2_1_doodle", "m2_1b", "핵심 선을 남겨야 되살아난다", "같은 수의 선으로 줄여도, 번 두 개와 앞머리 줄을 남기면(A) 하루로 되살아나고, 빼면(B) 아무나가 되는지 비교합니다.",
     "B — 원리 빼기: 번과 앞머리 줄을 뺀 낙서", "선 개수는 같지만 번 두 개와 앞머리 줄이 빠진 낙서 — 누구인지 알 수 없는 그림",
     "the same kind of twenty-line ballpoint doodle photographed on paper, but WITHOUT the two buns and WITHOUT the bangs stripe: just a round head, straight hair outline, round eyes and a tiny body",
     [("A 낙서만 보고 하루라고 알아볼 수 있나", "#s1"), ("B에서 빠진 선이 정확히 무엇인가", "#s2"), ("선 개수가 같은데 왜 결과가 갈리나 — 남긴 선의 '값'", "#s2")],
     bare="a doodle of a young woman with long straight hair, round eyes, no hair buns and no stripe in the bangs, in a hoodie")
addB(2, 2, "s2_3_pose", "m2_2b", "골격이 있어야 자세가 되살아난다", "골격 점을 함께 준 A와, 자세를 말로만 대충 적은 B를 비교해 '줄인 정보(골격)'가 되살리기를 얼마나 붙잡는지 봅니다.",
     "B — 원리 빼기: 골격 없이 말로만 '역동적인 자세'", "같은 하루를 '역동적인 자세'라는 말만으로 만든 그림 — 팔 방향과 무게 중심이 A와 다르게 나온 결과",
     "Haru under a sunny tree in 'a dynamic pose' (no skeleton, no description of arm or leg positions); single image only, no skeleton half",
     [("A의 오른쪽 골격과 왼쪽 그림의 팔 방향이 맞나", "#s3"), ("B는 A와 팔·몸통 방향이 얼마나 다른가", "#s3"), ("B를 A 골격과 겹쳐 보면 어느 관절이 가장 어긋났나", "#s4")], style="cel")
addB(3, 1, "s3_3_front", "m3_1b", "고정값 세 줄의 힘", "고정값(흑발 긴 머리, 장식 없음, 회색 눈)을 적은 A와, 사소한 설명만 잔뜩 적은 B를 비교합니다.",
     "B — 원리 빼기: 고정값 대신 사소한 묘사만", "같은 자세의 인물을 '머리 장식 없음'을 빼고 옷 주름·바람·신발 같은 묘사로만 채운 그림 — 머리 장식이나 머리색이 바뀐 결과",
     "the same full-body dance-like pose on white, described only with minor details: breeze in the skirt, shiny loafers, rolled shirt cuffs, a relaxed mood; the character is described only as 'a young woman with long hair'",
     [("A에서 흑발 긴 머리·장식 없음·회색 눈이 모두 지켜졌나", "#s3"), ("B에서 바뀐 고정값은 무엇인가", "#s3"), ("B의 사소한 묘사는 정체를 지키는 데 도움이 됐나", "#s1")],
     bare="a young woman with long hair, in a white shirt with a loosely tied gray-blue tie, long gray pleated skirt below the knee, black socks and shiny brown loafers")
addB(3, 2, "s3_4_bench", "m3_2b", "장면이 바뀌어도 같은 사람", "바닷가 장면에서 고정값을 지킨 A와, 고정값을 적지 않고 장면만 바꾼 B를 비교합니다.",
     "B — 원리 빼기: 고정값을 적지 않고 장면만", "같은 바닷가 벤치 장면을 '검은 머리의 여성'으로만 적어 만든 그림 — 머리 장식이 생기거나 눈 색이 바뀐 결과",
     "the same seaside bench scene; the character is described only as 'a woman with black hair in an oversized hoodie', no other identity details",
     [("A가 1단계 선택 화면·3단계 기준도의 시아와 같은 사람으로 읽히나", "#s4"), ("B에서 어떤 고정값이 흔들렸나", "#s3"), ("장면 묘사가 길어질수록 고정값이 흐려지는가", "#s4")],
     bare="a woman with black hair in an oversized black hoodie, long white pleated skirt, white socks and chunky black boots")
addB(4, 1, "s4_2_hair9", "m4_1b", "한 축만 움직이기", "머리 모양만 바꾸라고 한 A와, '아홉 가지 다른 모습'이라고만 한 B를 비교합니다.",
     "B — 원리 빼기: '아홉 가지 다른 모습'", "같은 격자를 '아홉 가지 다른 모습'으로만 요청한 그림 — 머리뿐 아니라 옷·표정·각도까지 함께 바뀐 결과",
     "a 3×3 grid of bust portraits of Moa on a warm yellow background showing 'nine different looks' (no instruction about what stays the same)",
     [("A에서 머리 말고 바뀐 것이 있나", "#s2"), ("B에서 한 번에 바뀐 축이 몇 개인가", "#s2"), ("B는 '머리 모양 비교'로 쓸 수 있나", "#s1")], outfit={})
addB(4, 2, "s4_4_steps", "m4_2b", "같은 간격으로 한 걸음씩", "네 단의 세기를 고르게 올린 A와, 단계 간격을 정하지 않은 B를 비교합니다.",
     "B — 원리 빼기: 간격 없이 '점점 놀라게'", "네 단을 '점점 놀라게'로만 요청한 그림 — 둘째에서 셋째로 갑자기 크게 뛰거나 각도가 바뀐 결과",
     "four stacked close-up strips of Moa's face getting 'more and more surprised' (no instruction to keep the same angle or equal steps)",
     [("A에서 단마다 바뀌는 양이 비슷한가", "#s4"), ("B에서 가장 크게 뛴 곳은 몇째 단인가", "#s4"), ("B에서 각도나 크기까지 바뀌었나", "#s2")])
addB(5, 1, "s5_4_store", "m5_1b", "낱말 하나가 끌고 오는 것", "작업복을 재료와 색으로 적은 A와, '편의점 알바 유니폼' 낱말만 쓴 B를 비교해 낱말이 함께 끌고 오는 것을 찾습니다.",
     "B — 원리 바꾸기: '편의점 알바 유니폼' 낱말만", "같은 계산대 장면을 '편의점 알바 유니폼' 낱말로만 요청한 그림 — 로고 같은 무늬·이름표 글자·모자까지 따라 나온 결과",
     "the same convenience-store checkout scene; Haru wears 'a convenience store part-timer uniform' (no further description)",
     [("A의 조끼에 로고·글자 없이 색과 재료대로 나왔나", "#s4"), ("B에 요청하지 않은 소품(모자, 이름표 글자, 무늬)이 따라 나왔나", "#s1"), ("B에서 따라 나온 것들은 서로 늘 같이 나오는 묶음인가", "#s3")], outfit={"haru": "a convenience store part-timer uniform"})
addB(5, 2, "s5_1_maid", "m5_2b", "메이드 낱말의 묶음", "옷을 하나하나 적은 A와 '메이드' 낱말 하나만 쓴 B를 비교해, 함께 따라오는 소품 묶음을 셉니다.",
     "B — 원리 바꾸기: '메이드' 낱말 하나만", "같은 구도를 '메이드' 낱말로만 요청한 그림 — 찻잔·쟁반·머리 장식 같은 소품이 함께 따라 나온 결과",
     "the same bust shot in front of an ornate frame; Sia is 'a maid' (no further description of clothing or props)",
     [("A는 적은 것(먼지떨이, 긴 드레스)만 나왔나", "#s1"), ("B에서 따라 나온 소품을 세어 보면 몇 개인가", "#s2"), ("B에서 시아의 고정값(장식 없음)이 깨졌나", "#s4")], outfit={"sia": "a maid outfit"})
addB(6, 1, "s6_1_six", "m6_1b", "컷마다 고정값 다시 적기", "여섯 컷 모두에 같은 옷을 적은 A와, 첫 컷에만 적은 B를 비교해 어느 컷이 튀는지 찾습니다.",
     "B — 원리 빼기: 첫 컷에만 고정값", "같은 여섯 컷을 첫 컷에만 하루의 옷과 머리를 적어 요청한 그림 — 뒤 컷에서 옷이나 머리가 바뀐 결과",
     "the same 2×3 six-panel story; Haru's outfit and hair are described only for panel 1; panels 2–6 just say 'the same person'",
     [("A의 여섯 컷 모두 번 두 개·앞머리 줄·검은 후드인가", "#s1"), ("B에서 처음으로 튀는 컷은 몇 번째인가", "#s2"), ("튀는 컷이 실수인가, 연출인가", "#s4")], outfit={"haru": "black hoodie and dark jeans (panel 1 only)"})
addB(6, 2, "s6_3_react", "m6_2b", "일부러 넣은 튀는 컷 빼기", "아래 줄에만 귀마개가 생긴 A(일부러 넣은 이상치)와, 두 줄을 똑같이 맞춘 B를 비교합니다.",
     "B — 고친 그림: 두 줄의 옷과 소품을 똑같이", "같은 두 줄 반응 그림에서 모아의 소품까지 위아래가 같은 그림 — 튀는 컷이 없는 결과",
     "the same two-row stadium reaction layout with Sia and Moa; Moa wears NO earmuffs in either row, and every outfit detail is identical between the rows",
     [("A에서 아래 줄 모아의 귀마개가 바로 눈에 띄나", "#s3"), ("B에서 두 줄의 차이가 표정뿐인가", "#s3"), ("A의 귀마개를 '연출'로 살리려면 무엇을 더해야 하나", "#s4")], extra="")
addB(7, 1, "s7_3_sheet", "m7_1b", "빈 곳 좌표로 공고 쓰기", "드문 곳 좌표(짧은 구리빛 머리, 오른쪽 귀 금귀걸이, 큰 키)로 쓴 A와, '새 알바 여자' 낱말만 쓴 B를 비교합니다.",
     "B — 원리 빼기: '새로 온 알바 여성'만", "같은 설정 시트 구도를 '새로 온 알바 여성'만으로 요청한 그림 — 긴 머리·분홍이나 검은 머리처럼 셋과 비슷한(빽빽한 곳의) 인물이 나온 결과",
     "the same character design sheet layout for 'a new part-time worker, a young woman' (no description of hair, color, accessories or build)",
     [("A의 노을이 셋과 겹치지 않는가(머리 길이·색·장식)", "#s2"), ("B의 인물은 하루·시아·모아 가운데 누구와 가장 가까운가", "#s1"), ("B 인물이 지도의 어느 무리에 들어가는가", "#s1")],
     bare="a new part-time worker, a young adult woman in a work apron")
addB(7, 2, "s7_4_magazine", "m7_2b", "새 인물도 고정값으로 지킨다", "설정 시트를 첨부하고 고정값을 적은 A와, 둘 다 뺀 B를 비교해 노을이 유지되는지 봅니다.",
     "B — 원리 빼기: 시트 첨부와 고정값 없이", "같은 잡지 콜라주를 '주황 머리 여성'으로만 요청한 그림 — 귀걸이 방향·머리 길이·주근깨가 흔들린 결과",
     "the same magazine-style collage page of 'a woman with orange hair' (no reference sheet, no fixed details)",
     [("A에서 금귀걸이가 오른쪽 귀 하나인가", "#s3"), ("B에서 흔들린 고정값은 무엇인가", "#s3"), ("B는 6부 기준으로 튀는 컷인가", "#s4")],
     bare="a woman with orange hair, in a mustard knit vest over a white shirt and olive pants")

# ---------------- 대화 묶기 (대화 하나 = 파일 하나, 3~6장)
def conv_groups():
    by = {}
    for it in ITEMS:
        k = it["key"]
        if k.startswith("cover"):
            g = (0, 0, "표지")
        elif k.startswith("m"):
            g = (it["part"], 3, f"{it['part']}부_직접만들기B")
        elif k.startswith("g"):
            g = (it["part"], 2, f"{it['part']}부_참고갤러리")
        else:
            g = (it["part"], 1, f"{it['part']}부_본문")
        if k == "s7_3_sheet":
            g = (7, 0, "7부_노을설정시트_가장먼저")
        by.setdefault(g, []).append(it)
    out = []
    for g in sorted(by):
        lst = by[g]
        n = (len(lst) + 5) // 6
        size = (len(lst) + n - 1) // n
        for k in range(n):
            name = g[2] if n == 1 else f"{g[2]}_{k+1}"
            out.append((name, lst[k * size:(k + 1) * size]))
    return out

def attach_of(chunk, noeul_first=False):
    fs = []
    for it in chunk:
        for c in it["chars"]:
            if c == "noeul" and noeul_first:
                continue
            if all(x["noref"] for x in chunk if c in x["chars"]):
                continue
            for f in REFS.get(c, []):
                if f not in fs:
                    fs.append(f)
    if any(it["style"] == "pixel" for it in chunk):
        fs.append("pixel_style_ref_prev_cover.png")
    no_ref = [it["key"] for it in chunk if it["noref"] and it["key"] != "s7_3_sheet"]
    return fs, no_ref

PROMPTS = {it["key"]: prompt(it) for it in ITEMS}
ITEM = {it["key"]: it for it in ITEMS}
CONV_OF, ATTACH_OF = {}, {}
for _ci, (_name, _chunk) in enumerate(conv_groups(), 1):
    for _it in _chunk:
        _att, _ = attach_of([_it], noeul_first=_name.startswith("7부_노을설정시트"))
        CONV_OF[_it["key"]] = f"{_ci:02d}_{_name}"
        ATTACH_OF[_it["key"]] = "없음 — 참고 그림 없이 새 대화에서" if _it["noref"] else (", ".join(_att) if _att else "없음")

if __name__ == "__main__":
    if os.path.exists(D):
        shutil.rmtree(D)
    os.makedirs(D)
    rows = []
    convs = conv_groups()
    for ci, (name, chunk) in enumerate(convs, 1):
        att, no_ref = attach_of(chunk, noeul_first=name.startswith("7부_노을설정시트"))
        head = (f"# 대화 {ci:02d} · {name} · {len(chunk)}장\n"
                f"Genspark에서 새 대화를 열고, 아래 참고 그림을 먼저 첨부한 뒤 그림을 한 장씩 요청하세요.\n"
                f"첨부: {', '.join(att) if att else '없음'}\n")
        if no_ref:
            head += f"★ 이 그림은 참고 그림 없이 새 대화에서 만드세요(비교용): {', '.join(no_ref)}\n"
        if name.startswith("7부_노을설정시트"):
            head += "★ 이 대화에서 만든 노을 설정 시트를 내려받아 noeul_sheet.png 로 저장해 두고, 7부의 다른 대화마다 첨부하세요.\n"
        body = ""
        for it in chunk:
            src = f" · 참고 원본 {it['src']}번의 콘셉트·포즈·화풍" if it["src"] else ""
            body += f"\n==================== {it['key']}.webp ({it['use']}{src})\n그림 설명: {it['alt']}\n\n{PROMPTS[it['key']]}\n"
            rows.append([it["key"] + ".webp", it["part"], it["use"], it["src"] or "", it["style"], it["ratio"], f"{ci:02d}_{name}", it["alt"]])
        open(os.path.join(D, f"{ci:02d}_{name}.txt"), "w").write(head + body)
    with open(os.path.join(D, "checklist.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["파일 이름", "부", "쓰는 곳", "참고 원본 번호", "화풍", "비율", "요청 대화", "그림 설명"])
        w.writerows(rows)
    guide = f"""구조 먼저 그리기 연구실 07 · 비지도학습 편 — 그림 요청 꾸러미 ({len(ITEMS)}장, 대화 {len(convs)}개)

1. 대화 파일 하나 = Genspark 새 대화 하나입니다. 파일 첫머리의 '첨부' 그림을 먼저 올리고, ===== 아래 프롬프트를 한 장씩 넣으세요.
2. 참고 그림(refs/)은 이 꾸러미에 함께 들어 있습니다. 노을(일일 알바)은 '7부_노을설정시트_가장먼저' 대화에서 설정 시트를 먼저 만든 뒤, 그 그림을 noeul_sheet.png로 저장해 7부 다른 대화에 첨부합니다.
3. 받은 그림은 checklist.csv의 '파일 이름' 그대로(WebP 권장) 저장해 한 번에 zip으로 보내 주세요. 크기는 자유, 페이지에서 맞춥니다.
4. 각 그림은 참고로 받은 그림 묶음의 콘셉트·포즈·화풍·구도를 살렸습니다(그림 머리의 '참고 원본 n번'). 인물은 하루·시아·모아·박사·초파리·주판봇·노을로 바꾸고, 원작 인물·로고·고유 의상 디자인, 그림 속 글자, 노출, 교복, 무기·피는 넣지 않습니다.
5. 직접 만들기 B(m*_*b)는 원리를 하나 빼거나 바꾼 비교 그림입니다. ★표시가 있는 그림은 참고 그림 없이 새 대화에서 만드세요.
6. 요청대로 나오지 않아도 그대로 보내 주세요. 페이지에 '실제 결과'로 있는 그대로 적습니다.

표지 9 · 본문 28 · 참고 갤러리 44 · 직접 만들기 B 14
"""
    open(os.path.join(D, "00_안내.txt"), "w").write(guide)
    zp = os.path.join(ROOT, "docs", f"구조먼저그리기연구실_07_비지도학습편_그림요청_전체{len(ITEMS)}장.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in sorted(os.listdir(D)):
            z.write(os.path.join(D, fn), f"image_requests/{fn}")
        for fn in sorted(os.listdir(os.path.join(ROOT, "assets", "refs"))):
            z.write(os.path.join(ROOT, "assets", "refs", fn), f"refs/{fn}")
    RETRY = ["g3_point", "g4_bighead", "g5_kneel", "g6_uiux"]
    RD = os.path.join(ROOT, "docs", "image_requests_retry")
    if os.path.exists(RD):
        shutil.rmtree(RD)
    os.makedirs(RD)
    body = "# 다시 만들 그림 4장 (2026-11-30)\n첫 결과가 이 편의 그림 방침(교복 느낌·노출·어린 체형 금지)에 걸려 페이지에 싣지 않았습니다. 고친 프롬프트로 다시 만들어 같은 파일 이름으로 보내 주세요. 그림마다 새 대화에서, 첨부 그림을 먼저 올리세요.\n"
    for k in RETRY:
        it = ITEM[k]
        att, _ = attach_of([it])
        body += f"\n==================== {k}.webp ({it['use']})\n첨부: {', '.join(att)}\n그림 설명: {it['alt']}\n\n{PROMPTS[k]}\n"
    open(os.path.join(RD, "다시만들기_4장.txt"), "w").write(body)
    zr = os.path.join(ROOT, "docs", "구조먼저그리기연구실_07_비지도학습편_그림요청_다시만들기4장.zip")
    with zipfile.ZipFile(zr, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(RD, "다시만들기_4장.txt"), "다시만들기_4장.txt")
        for k in RETRY:
            for c in ITEM[k]["chars"]:
                for f in REFS.get(c, []):
                    if f.endswith(".png") and f"refs/{f}" not in z.namelist():
                        z.write(os.path.join(ROOT, "assets", "refs", f), f"refs/{f}")
    from collections import Counter
    print(len(ITEMS), "장", len(convs), "대화", Counter(it["key"][0] for it in ITEMS), Counter(it["part"] for it in ITEMS))
    print(sorted(Counter(it["src"] for it in ITEMS if it["src"] and not it["key"].startswith("m")).items()))
    print(zp)
