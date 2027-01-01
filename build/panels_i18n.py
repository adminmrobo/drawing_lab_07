# -*- coding: utf-8 -*-
"""assets/panels.js 를 고친 뒤 외국어판 assets/panels.<언어>.js 를 다시 만든다.
번역은 docs/i18n/panels/<언어>.json (따옴표 안 문장 → 번역). 번역이 없는 문장은 화면에 알려 준다.
  python3 build/panels_i18n.py"""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TK = re.compile(r"/\*.*?\*/|//[^\n]*|'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`|(?<=[=(,:;!&|?{}\[])\s*/(?![/*])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[])+/[gimsuy]*", re.S)
def main():
    s = open(os.path.join(R, "assets", "panels.js"), encoding="utf-8").read()
    fit = open(os.path.join(R, "build", "js_fit.js"), encoding="utf-8").read()  # 넘치는 글자 줄이기
    for l in ("en", "zh", "ja", "ru", "uz", "vi"):
        M = json.load(open(os.path.join(R, "docs", "i18n", "panels", l + ".json"), encoding="utf-8")); miss = set()
        def rep(m):
            t = m.group()
            if t[0] not in "'\"`" or not re.search("[가-힣]", t): return t
            if t[1:-1] not in M: miss.add(t[1:-1]); return t
            return t[0] + M[t[1:-1]] + t[0]
        open(os.path.join(R, "assets", f"panels.{l}.js"), "w", encoding="utf-8").write(TK.sub(rep, s) + fit)
        print(l, "번역 없음", len(miss), list(miss)[:3])
if __name__ == "__main__": main()
