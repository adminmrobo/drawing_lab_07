# -*- coding: utf-8 -*-
"""조작판 HTML 조각 도우미."""
def R(name, lab, mn, mx, st, v):
    return f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def S(name, lab, opts, sel=None):
    o = "".join(f'<option value="{v}"{" selected" if v == sel else ""}>{t}</option>' for v, t in opts)
    return f'<label>{lab} <select name="{name}">{o}</select></label>'
def CB(name, lab, on=False):
    return f'<label><input type="checkbox" name="{name}"{" checked" if on else ""}> {lab}</label>'
def BT(pairs, on=0):
    return "".join(f'<button type="button" data-v="{v}"{" class=on" if i == on else ""}>{t}</button>' for i, (v, t) in enumerate(pairs))
EMO6 = [("joy", "기쁨"), ("anger", "분노"), ("sad", "슬픔"), ("surprise", "놀람"), ("fear", "공포"), ("disgust", "혐오")]
