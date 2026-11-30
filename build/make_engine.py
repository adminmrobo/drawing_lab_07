"""작은 얼굴 엔진: 표정 아이콘 91장(7명 × 13)을 이름표 없이 학습한다.
주성분 분석 = 가장 단순한 오토인코더(선형). 결과를 build/js_engine_data.js 와 assets/engine/ 에 쓴다.
실행: python3 build/make_engine.py"""
import os, json, base64
from collections import deque
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "assets/chars"); OUT = os.path.join(ROOT, "assets/engine")
N, K = 40, 24

def clean(path):
    """테두리에서 이어진 배경색을 흰색으로 바꾼다(배경색으로 인물을 가르는 지름길을 막기 위해)."""
    a = np.asarray(Image.open(path).convert("RGB"), int); h, w, _ = a.shape
    bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), 0)
    near = np.sqrt(((a - bg) ** 2).sum(-1)) < 38
    seen = np.zeros((h, w), bool); q = deque([(y, x) for y in range(h) for x in (0, w - 1)] + [(y, x) for x in range(w) for y in (0, h - 1)])
    while q:
        y, x = q.popleft()
        if 0 <= y < h and 0 <= x < w and near[y, x] and not seen[y, x]:
            seen[y, x] = True; q.extend([(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)])
    a = a.copy(); a[seen] = 255
    return Image.fromarray(a.astype(np.uint8))

def main():
    os.makedirs(OUT, exist_ok=True)
    fs = sorted(f for f in os.listdir(SRC) if f.endswith(".webp") and not f.startswith("x"))
    X, lab, names = [], [], []
    for f in fs:
        im = clean(os.path.join(SRC, f)); nm = f.rsplit(".", 1)[0]
        im.resize((80, 80), Image.LANCZOS).save(os.path.join(OUT, nm + ".webp"), quality=82)
        X.append(np.asarray(im.resize((N, N), Image.LANCZOS), float).ravel() / 255); lab.append(f.split("_")[0]); names.append(nm)
    X = np.array(X); m = X.mean(0)
    U, S, Vt = np.linalg.svd(X - m, full_matrices=False); ev = S ** 2 / (S ** 2).sum()
    V = Vt[:K]; sc = np.abs(V).max(1) / 127.0; Q = np.round(V / sc[:, None]).astype(np.int8)
    Vq = Q * sc[:, None]; Z = (X - m) @ Vq.T
    err = [[round(float(np.abs(np.clip(m + Z[i, :k] @ Vq[:k], 0, 1) - X[i]).mean()), 4) for k in range(K + 1)] for i in range(len(X))]
    data = dict(N=N, K=K, n=len(X), lab=lab, err=err, name=names, ev=[round(float(e), 5) for e in ev[:K]],
                sc=[float(s) for s in sc], codes=[[round(float(v), 4) for v in z] for z in Z],
                mean=base64.b64encode((np.round(m * 255)).astype(np.uint8).tobytes()).decode(),
                comp=base64.b64encode(Q.tobytes()).decode())
    with open(os.path.join(HERE, "js_engine_data.js"), "w") as fp:
        fp.write("/* 자동 생성: build/make_engine.py — 얼굴 엔진(주성분 = 선형 오토인코더) 학습 결과 */\nvar ENG_RAW=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("아이콘", len(X), "누적 설명", [round(float(c), 3) for c in np.cumsum(ev)[[0, 1, 2, 7, 15, 23]]])

if __name__ == "__main__":
    main()
