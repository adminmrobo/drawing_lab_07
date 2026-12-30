# -*- coding: utf-8 -*-
"""강의 끝(다음으로 앞)에 '인형으로 돌려 보기'를 넣는다. 자료는 build/dolls.json, 그림은 assets/dolls/.
그림과 자료는 캐릭터 엔진 저장소(drawing_lab_engine_part01)의 build/article.py로 만든다. 다시 돌려도 같은 결과가 나온다."""
import os, re, json
from html import escape as E
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = "https://adminmrobo.github.io/drawing_lab_engine_part01/"
CSS = ".dolls{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin:14px 0}.dolls a{display:flex;flex-direction:column;justify-content:flex-end;text-align:center;text-decoration:none;color:inherit;font-size:14px;border:1px solid #dfe5ec;border-radius:10px;padding:6px;background:#fff}.dolls a:hover,.dolls a:focus-visible{border-color:#0f8a7e}.dolls img{display:block;width:100%;height:auto}@media(max-width:700px){.dolls{grid-template-columns:repeat(4,minmax(0,1fr))}}"
def run():
    D = json.load(open(os.path.join(R, "build", "dolls.json"), encoding="utf-8")); n = 0
    for f, d in D.items():
        p = os.path.join(R, f); s = open(p, encoding="utf-8").read(); up = "../" * f.count("/")
        s = re.sub(r"<!-- dolls -->.*?<!-- /dolls -->\n?", "", s, flags=re.S)
        a = "".join('<a href="%s" target="_blank" rel="noopener"><img src="%sassets/dolls/%s" width="%d" height="%d" loading="lazy" alt="%s 인형, 이 장의 자세"><span>%s</span></a>' % (x["u"], up, x["f"], x["w"], x["h"], x["n"], x["n"]) for x in d["d"])
        b = '<!-- dolls -->\n<style>%s</style><section id="dolls"><div class="wrap"><h2>인형으로 직접 돌려 보기</h2><p>%s</p><div class="dolls">%s</div><p><b>해 볼 것</b> 인형을 누르면 캐릭터 엔진에서 같은 장면이 열립니다. %s</p><p><a href="%s" target="_blank" rel="noopener">캐릭터 엔진</a> · <a href="%scollection.html" target="_blank" rel="noopener">다른 강의도 인형으로 보기</a></p></div></section>\n<!-- /dolls -->\n' % (CSS, E(d["see"]), a, E(d["try"]), U, U)
        i = s.index('<section id="outro"'); s = s[:i] + b + s[i:]
        open(p, "w", encoding="utf-8").write(s); n += 1
    print("dolls", n)
if __name__ == "__main__": run()
