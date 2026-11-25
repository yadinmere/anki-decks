# Nov 25: checks the formulas of the calc_nov25.py cards exactly as SHOWN on the cards (parsed from the
# LaTeX text), then plants errors in the shown text; each must be caught.
import re, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards

by = {c['guid_front']: c for c in calc_cards.cards}
Q, N = sp.symbols('q n')
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t): return parse_latex(t.replace(r'\dfrac', r'\frac').replace(r'\frac12', r'\frac{1}{2}'))

geo = by["Geometric series starting at n = 1: sum q^n = ?"]
har = by["How do you prove with the Cauchy criterion that the harmonic series diverges?"]
geo_b = segs(geo['back'])[1]                    # [0] is |q| < 1
geo_w0, geo_ex = segs(geo['why'])[0], segs(geo['why'])[3]
har_chain = segs(har['why'])[0]

def geo_ok(t):     # shown sum vs the true sum of q^n from n = 1, for several |q| < 1
    e = P(t)
    return all(sp.nsimplify(e.subs(Q, q) - q/(1 - q)) == 0
               for q in (sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(9, 10)))
def w0_ok(t):      # the n = 0 sum minus 1 must equal the n = 1 sum
    return sp.simplify(P(t) - 1 - Q/(1 - Q)) == 0
def ex_ok(t):      # "\sum_{n=1}^{\infty}\frac{1}{2^n} = 1"
    m = re.fullmatch(r'\\sum_\{n=(\d+)\}\^\{\\infty\}(.*?)\s*=\s*(.*)', t.strip())
    return sp.summation(P(m.group(2)).subs(sp.Symbol('n'), N), (N, int(m.group(1)), sp.oo)) == P(m.group(3))
def chain_ok(t):   # "\frac{1}{n+1} + \dots + \frac{1}{2n} \ge n \cdot \frac{1}{2n} = \frac12"
    lhs, rhs = t.split(r'\ge')
    mid, last = rhs.split('=')
    first, lastterm = [P(x) for x in re.findall(r'\\frac\{1\}\{[^}]*\}', lhs)]
    okk = sp.simplify(P(mid) - P(last)) == 0 and sp.simplify(P(last) - sp.Rational(1, 2)) == 0
    for m in range(1, 120):
        terms = [sp.Rational(1, k) for k in range(m + 1, 2*m + 1)]
        okk &= sp.nsimplify(first.subs(N, m)) == terms[0] and sp.nsimplify(lastterm.subs(N, m)) == terms[-1] and min(terms) == sp.nsimplify(P(mid.split(r'\cdot')[1]).subs(N, m))
        okk &= bool(sum(terms) >= sp.nsimplify(P(mid).subs(N, m)))
    return okk

checks = [("geometric back", lambda: geo_ok(geo_b)), ("geometric why 1/(1-q)", lambda: w0_ok(geo_w0)),
          ("geometric example", lambda: ex_ok(geo_ex)), ("harmonic chain", lambda: chain_ok(har_chain))]
bad = [n for n, f in checks if not f()]
print(f"{len(checks)} shown formulas checked, {len(bad)} wrong", bad)

MUT = [("geometric back", geo_b, geo_ok, [('{q}', '{1}'), ('1-q', '1+q')]),
       ("geometric why", geo_w0, w0_ok, [('{1}{1-q}', '{q}{1-q}'), ('1-q', '1+q')]),
       ("geometric example", geo_ex, ex_ok, [('= 1', '= 2'), ('2^n', '3^n')]),
       ("harmonic chain", har_chain, chain_ok, [('{2n}', '{n}'), (r'\frac12', r'\frac13'), ('{n+1}', '{n}'), ('n \\cdot', '2n \\cdot')])]
caught = missed = 0
for name, t, f, subs in MUT:
    for a, b in subs:
        assert a in t, (name, a)
        m = t.replace(a, b, 1)
        try: r = f(m)
        except Exception: r = False
        if r: missed += 1; print("MISSED", name, a, "->", b)
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} missed")
