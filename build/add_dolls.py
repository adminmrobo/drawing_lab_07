# -*- coding: utf-8 -*-
"""강의 끝(다음으로 앞)에 '인형으로 돌려 보기'를 넣는다. 자료는 build/dolls.json, 그림은 assets/dolls/.
그림과 자료는 캐릭터 엔진 저장소(drawing_lab_engine_part01)의 build/article.py로 만든다. 다시 돌려도 같은 결과가 나온다."""
import os, re, json
from html import escape as E
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = "https://adminmrobo.github.io/drawing_lab_engine_part01/"
CSS = ".dolls{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin:14px 0}.dolls a{display:flex;flex-direction:column;justify-content:flex-end;text-align:center;text-decoration:none;color:inherit;font-size:14px;border:1px solid #dfe5ec;border-radius:10px;padding:6px;background:#fff}.dolls a:hover,.dolls a:focus-visible{border-color:#0f8a7e}.dolls img{display:block;width:100%;height:auto}@media(max-width:700px){.dolls{grid-template-columns:repeat(4,minmax(0,1fr))}}"
T = {  # 제목, 해 볼 것, 누르면, 캐릭터 엔진, 다른 강의, 그림 설명
"ko": ("인형으로 직접 돌려 보기", "해 볼 것", "인형을 누르면 캐릭터 엔진에서 같은 장면이 열립니다.", "캐릭터 엔진", "다른 강의도 인형으로 보기", "%s 인형, 이 장의 자세"),
"en": ("Turn the dolls yourself", "Try this", "Click a doll to open the same scene in the Character Engine.", "Character Engine", "See other lessons with dolls", "%s doll, the scene for this part"),
"zh": ("亲手转动人偶", "试一试", "点击人偶，就会在角色引擎中打开同一场景。", "角色引擎", "用人偶看其他课程", "%s 的人偶，本部分的场景"),
"ja": ("人形を自分で回してみる", "やってみること", "人形を押すと、キャラクターエンジンで同じ場面が開きます。", "キャラクターエンジン", "ほかの講義も人形で見る", "%sの人形、この部の場面"),
"uz": ("Qoʻgʻirchoqni oʻzingiz aylantiring", "Sinab koʻring", "Qoʻgʻirchoqni bossangiz, personaj dvigatelida oʻsha sahna ochiladi.", "Personaj dvigateli", "Boshqa darslarni ham qoʻgʻirchoqda koʻrish", "%s qoʻgʻirchogʻi, shu qism sahnasi"),
"ru": ("Поверните кукол сами", "Попробуйте", "Нажмите на куклу — та же сцена откроется в движке персонажей.", "Движок персонажей", "Другие уроки с куклами", "Кукла: %s, сцена этой части"),
"vi": ("Tự xoay búp bê", "Hãy thử", "Bấm vào búp bê để mở đúng cảnh đó trong Bộ máy nhân vật.", "Bộ máy nhân vật", "Xem các bài khác bằng búp bê", "Búp bê %s, cảnh của phần này")}
NM = {"zh": {"하루": "Haru", "모아": "茉雅", "시아": "西娅", "작화선생": "作画老师"}, "ja": {"하루": "ハル", "모아": "モア", "시아": "シア", "작화선생": "作画先生"}, "ru": {"하루": "Хару", "모아": "Моа", "시아": "Сия", "작화선생": "Учительница рисования"},
"en": {"하루": "Haru", "모아": "Moa", "시아": "Sia", "작화선생": "Drawing Teacher"}, "uz": {"하루": "Haru", "모아": "Moa", "시아": "Sia", "작화선생": "Rasm ustozi"}, "vi": {"하루": "Haru", "모아": "Moa", "시아": "Sia", "작화선생": "Cô giáo vẽ"}}
def run():
    """번역판(<이름>.<언어>.html)이 있으면 dolls.json의 번역(tr)으로 함께 넣는다."""
    D = json.load(open(os.path.join(R, "build", "dolls.json"), encoding="utf-8")); n = 0
    for f, d in D.items():
        up = "../" * f.count("/")
        for l in T:
            see, tr = (d["see"], d["try"]) if l == "ko" else d.get("tr", {}).get(l, (None, None))
            p = os.path.join(R, f if l == "ko" else f[:-5] + "." + l + ".html")
            if not see or not os.path.exists(p): continue
            s = open(p, encoding="utf-8").read(); t = T[l]; x_ = "" if l == "ko" else "." + l
            s = re.sub(r"<!-- dolls -->.*?<!-- /dolls -->\n?", "", s, flags=re.S)
            nm = lambda k: NM.get(l, {}).get(k, k)
            a = "".join('<a href="%s" target="_blank" rel="noopener"><img src="%sassets/dolls/%s" width="%d" height="%d" loading="lazy" alt="%s"><span>%s</span></a>' % (x["u"].replace("part01/#", "part01/%s#" % (x_ and "index%s.html" % x_)), up, x["f"], x["w"], x["h"], E(t[5] % nm(x["n"])), nm(x["n"]).replace("Учительница рисования", "Учитель&shy;ница рисо&shy;вания")) for x in d["d"])
            css = CSS + (".dolls a{overflow-wrap:anywhere;line-height:1.3}" if l != "ko" else "")
            b = '<!-- dolls -->\n<style>%s</style><section id="dolls"><div class="wrap"><h2>%s</h2><p>%s</p><div class="dolls">%s</div><p><b>%s</b> %s %s</p><p><a href="%s" target="_blank" rel="noopener">%s</a> · <a href="%scollection%s.html" target="_blank" rel="noopener">%s</a></p></div></section>\n<!-- /dolls -->\n' % (css, t[0], E(see), a, t[1], t[2], E(tr), U if l == "ko" else U + "index%s.html" % x_, t[3], U, x_, t[4])
            i = s.index('<section id="outro"'); s = s[:i] + b + s[i:]
            open(p, "w", encoding="utf-8").write(s); n += 1
    print("dolls", n)
if __name__ == "__main__": run()
