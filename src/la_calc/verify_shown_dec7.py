# Dec 7: checks the geometric formulas of the reworded and new cards exactly as SHOWN (parsed from the LaTeX), then plants errors; each must be caught.
import re, warnings
warnings.filterwarnings("ignore")
from fractions import Fraction as Fr
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards
by = {c['guid_front']: c for c in calc_cards.cards}
n, q, m = sp.symbols('n q m'); a1 = sp.Symbol('a_{1}')
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t):
    t = t.replace(r'\dfrac', r'\frac').replace(r'\displaystyle', '').replace(r'\,', ' ')
    return parse_latex(t)
def val(expr, sub): return sp.nsimplify(sp.simplify(expr.subs(sub)))
def fin_ok(ans):                    # S_n = a_1 (1-q^n)/(1-q)
    rhs = P(ans)
    return all(val(rhs, {a1: A, q: Q, n: N}) == sum(A*Q**k for k in range(N)) for A in (1, sp.Rational(-3, 7), 5) for Q in (sp.Rational(1, 3), sp.Rational(-5, 2), 4) for N in (1, 2, 5, 9))
def inf_ok(ans):                    # sum_{n>=1} a_1 q^{n-1} = shown, |q|<1
    rhs = P(ans)
    return all(abs(float(val(rhs, {a1: A, q: Q})) - sum(A*Q**k for k in range(3000))) < 1e-8 for A in (1, -3, 0.5) for Q in (0.5, -0.7, 0.9))
def term_ok(ans):                   # a_n = a_1 q^{n-1}
    rhs = P(ans.split('=')[1].strip())
    return all(val(rhs, {a1: A, q: Q, n: N}) == A*Q**(N - 1) for A in (1, sp.Rational(-3, 7), 5) for Q in (sp.Rational(1, 3), sp.Rational(-5, 2), 4) for N in range(1, 9))
def start_ok(ans):                  # sum_{n>=m} q^n = shown
    rhs = P(ans)
    return all(abs(float(val(rhs, {q: Q, m: M})) - sum(Q**k for k in range(M, M + 3000))) < 1e-8 for Q in (0.5, -0.7, 0.9) for M in (0, 1, 3, 7))
cases = [("Finite geometric sum?", fin_ok), ("Geometric series: when does it converge, and to what?", inf_ok),
         ("Geometric sequence: what is the general term a_n?", term_ok), ("Geometric series that starts at index m: what is the sum?", start_ok)]
def ans_formula(c, key):
    s = segs(c['back'])
    return s[-1] if key not in ("Finite geometric sum?",) else s[0]
bad = 0; caught = 0; planted = 0
for key, f in cases:
    c = by[key]; sh = segs(c['back'])
    expr = sh[0] if key != "Geometric series: when does it converge, and to what?" else sh[-1]
    good = f(expr); print(("OK   " if good else "WRONG"), key, "|", expr)
    bad += (not good)
    muts = {"Finite geometric sum?": [r'a_1\dfrac{1 - q^{n+1}}{1 - q}', r'\dfrac{1 - q^n}{1 - q}', r'a_1\dfrac{1 - q^n}{1 + q}', r'a_1\dfrac{q^n - 1}{1 - q}', r'a_1\dfrac{1 - q^{n-1}}{1 - q}'],
            "Geometric series: when does it converge, and to what?": [r'\dfrac{1}{1-q}', r'\dfrac{a_1}{1+q}', r'\dfrac{a_1q}{1-q}', r'\dfrac{a_1}{q-1}', r'\dfrac{a_1}{1-q^2}'],
            "Geometric sequence: what is the general term a_n?": [r'a_n = a_1q^{n}', r'a_n = a_1q^{n+1}', r'a_n = a_1 + q^{n-1}', r'a_n = a_1n^{q-1}', r'a_n = q\,a_1^{n-1}'],
            "Geometric series that starts at index m: what is the sum?": [r'\dfrac{q^{m+1}}{1-q}', r'\dfrac{q^m}{1+q}', r'\dfrac{1}{1-q}', r'\dfrac{q^{m-1}}{1-q}', r'\dfrac{q^m}{q-1}']}[key]
    for mu in muts:
        planted += 1
        try: r = f(mu)
        except Exception: r = False
        caught += (not r)
        if r: print("   NOT CAUGHT:", mu)
print(f"{len(cases)} cards, shown formulas wrong: {bad}; planted {planted}, caught {caught}")
raise SystemExit(1 if bad or caught != planted else 0)
