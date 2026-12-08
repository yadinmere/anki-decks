# Dec 8: checks the formulas of the new cards exactly as SHOWN (parsed from the LaTeX on the card), then plants errors; each must be caught.
import re, math, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards
by = {c['guid_front']: c for c in calc_cards.cards}
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t):
    t = t.replace(r'\dfrac', r'\frac').replace(r'\displaystyle', '').replace(r'\,', ' ').replace(r'\left', '').replace(r'\right', '')
    t = re.sub(r'\\frac(\w)(\w)', r'\\frac{\1}{\2}', t)
    t = re.sub(r'([A-Za-z0-9}])\s*\(', r'\1 \\cdot (', t)   # a_n(b_n - b) is a product, not a function call
    return parse_latex(t)
def split(rel, t):
    l, r = t.split(rel, 1); return P(l), P(r)
R = __import__('random').Random(8)
def num_eq(l, r, n=60):
    syms = sorted(l.free_symbols | r.free_symbols, key=str)
    f = sp.lambdify(syms, l - r)
    return all(abs(f(*[R.uniform(-4, 4) for _ in syms])) < 1e-9 for _ in range(n))

def cubes_ok(t):   l, r = split('=', t); return sp.expand(l - r) == 0
def prod_ok(t):    l, r = split('=', t); return num_eq(l, r)
def sq_ok(t):      # |a_n^2 - L^2| = |a_n - L| |a_n + L|
    l, r = split('=', t.replace(r'\,', ' '))
    syms = sorted(l.free_symbols | r.free_symbols, key=str); f = sp.lambdify(syms, l - r)
    return all(abs(f(*[R.uniform(-4, 4) for _ in syms])) < 1e-9 for _ in range(60))
def frac_ok(t):    # lower bound for every n >= 1
    l, r = split(r'\ge', t); n = sp.Symbol('n'); fl = sp.lambdify(n, l); fr = sp.lambdify(n, r)
    return all(fl(k) >= fr(k) - 1e-12 for k in range(1, 3000))
def cauchy_ok(t):  # 1/n - 1/m < shown bound, for all m > n
    l, r = split(r'\lt', t); n, m = sp.Symbol('n'), sp.Symbol('m'); fl = sp.lambdify((n, m), l); fr = sp.lambdify((n, m), r)
    return all(fl(a, b) < fr(a, b) for a in range(1, 80) for b in range(a + 1, a + 400))

cases = [("Difference of cubes?", lambda c: ' '.join(segs(c['back'])[0:2]), cubes_ok,
          [r'x^3 - y^3 = (x - y)(x^2 - xy + y^2)', r'x^3 - y^3 = (x + y)(x^2 + xy + y^2)', r'x^3 - y^3 = (x - y)(x^2 + 2xy + y^2)', r'x^3 - y^3 = (x - y)^3']),
         ("Product of limits by the definition: how to start?", lambda c: ' '.join(segs(c['back'])[1:3]), prod_ok,
          [r'a_nb_n - ab = a_n(b_n - b) + b(a_n + a)', r'a_nb_n - ab = a_n(b_n - b) + a(a_n - a)', r'a_nb_n - ab = b_n(b_n - b) + b(a_n - a)', r'a_nb_n - ab = a_n(b_n - b) - b(a_n - a)']),
         ("Square of a limit by the definition: how?", lambda c: segs(c['back'])[0], sq_ok,
          [r'|a_n^2 - L^2| = |a_n - L|\,|a_n - L|', r'|a_n^2 - L^2| = |a_n - L|\,|a_n + 2L|', r'|a_n^2 - L^2| = |a_n - L|^2 + |L|']),
         ("A lower bound for a positive fraction with a varying denominator?", lambda c: segs(c['back'])[0], frac_ok,
          [r'\frac{n^2}{2 + \cos n} \ge \frac{n^2}{2}', r'\frac{n^2}{2 + \cos n} \ge \frac{n^2}{1}', r'\frac{n^2}{2 + \cos n} \ge \frac{n^2}{3} + 1']),
         ("Cauchy proof: bounding |1/n - 1/m| for m > n?", lambda c: segs(c['back'])[0], cauchy_ok,
          [r'\frac1n - \frac1m \lt \frac1m', r'\frac1n - \frac1m \lt \frac{1}{n+1}', r'\frac1n - \frac1m \lt \frac1n - \frac{1}{n+1}'])]
bad = caught = planted = 0
for key, get, f, muts in cases:
    shown = get(by[key]); good = f(shown)
    print(("OK   " if good else "WRONG"), key, "|", shown); bad += (not good)
    for mu in muts:
        planted += 1
        try: r = f(mu)
        except Exception: r = False
        caught += (not r)
        if r: print("   NOT CAUGHT:", mu)
print(f"{len(cases)} cards, shown formulas wrong: {bad}; planted {planted}, caught {caught}")
raise SystemExit(1 if bad or caught != planted else 0)
