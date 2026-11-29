# -*- coding: utf-8 -*-
"""부마다 '프롬프트로 직접 만들어 보기' 실습 2개. A = 이 페이지 본문 그림을 만든 프롬프트, B = 원리를 하나 빼거나 바꾼 비교 프롬프트.
명세의 원본은 make_requests.py의 addB(...)이다. res: 실제 결과 기록(그림을 받기 전에는 PENDING)."""
from make_requests import B

PENDING = "실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 이 자리에 적습니다."
MAKE = {}
for b in B:
    MAKE.setdefault(b["no"], []).append(dict(b, res=PENDING))
