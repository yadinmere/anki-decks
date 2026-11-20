import math, random, re
import numpy as np
import sympy as sp

def make():
    cards = []
    def card(sub, front, back, why="", check=None, mistake=False):
        fx = lambda s: s.replace('\\"', '"')
        def lt(s): return re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '\\)', s)
        front, back, why = lt(fx(front)), lt(fx(back)), lt(fx(why))
        cards.append(dict(sub=sub, front=front, back=back, why=why, check=check, mistake=mistake))
    return cards, card

def H(t): return f'<span dir="rtl" lang="he" style="unicode-bidi:isolate">{t}</span>'
rnd = random.Random(11)
def ok(cond, msg="check failed"):
    if not cond: raise AssertionError(msg)
    return True
def z(e):
    s = sp.simplify(sp.expand(e))
    assert s == 0, f"not zero: {s}"
    return True
def close(a, b, tol=1e-7):
    a, b = complex(a), complex(b)
    assert abs(a - b) <= tol * max(1, abs(b)), f"{a} != {b}"
    return True
def numeq(e1, e2, syms, lo=0.2, hi=1.3, n=30):
    f1 = sp.lambdify(syms, e1, 'mpmath'); f2 = sp.lambdify(syms, e2, 'mpmath')
    for _ in range(n):
        vals = [rnd.uniform(lo, hi) for _ in syms]
        close(complex(f1(*vals)), complex(f2(*vals)), 1e-9)
    return True
def rmat(n, m=None, lo=-3, hi=3):
    return np.array([[rnd.randint(lo, hi) for _ in range(m or n)] for _ in range(n)], dtype=float)
def randinv(n):
    while True:
        A = rmat(n)
        if abs(np.linalg.det(A)) > 0.5: return A
