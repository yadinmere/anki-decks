# Nov 22: checks formulas of the calc_nov22.py cards exactly as SHOWN on the cards (parsed from the LaTeX text),
# then plants errors in the shown text; each must be caught.
import re, random, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards

R = random.Random(22)
by = {c['guid_front']: c for c in calc_cards.cards}
A, B, D, N, K, U, V = sp.symbols('a b d n k u v')
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t):
    t = t.replace(r'\left', '').replace(r'\right', '').replace(r'\dfrac', r'\frac')
    t = re.sub(r'(?<![a-z\\])n\s*\(', lambda m: r'n \cdot (', t)
    t = re.sub(r'\\frac([0-9a-z])([0-9a-z])', r'\\frac{\1}{\2}', t)
    return parse_latex(t)

def tel_ok(front_seg, back_seg):
    f = P(front_seg); g = P(back_seg)
    for _ in range(300):
        vals = {A: R.randint(1, 9), B: R.randint(-9, 9), D: R.choice([1, 2, 3, 5, 7, -2]), N: R.randint(1, 30)}
        x = vals[A]*vals[N] + vals[B]
        if x == 0 or x + vals[D] == 0: continue
        if sp.nsimplify(f.subs(vals) - g.subs(vals)) != 0: return False
    return True
def ex_ok(seg):   # the worked example in the Why: left = right as rational functions of k
    l, r = seg.split('=')
    return sp.simplify(P(l) - P(r)) == 0
def recip_ok(seg):  # "\frac1v \le \frac1u" for 0 < u <= v
    l, r = seg.split(r'\le')
    for _ in range(300):
        u = R.uniform(0.01, 50); v = u + R.uniform(0, 50)
        if not float(P(l).subs({U: u, V: v})) <= float(P(r).subs({U: u, V: v})) + 1e-12: return False
    return True
def lim_ok(seg, want):
    return sp.limit(P(seg).subs(sp.Symbol('n'), N), N, sp.oo) == want

tel = by["Telescoping split of 1/((an+b)(an+b+d))?"]
rec = by["Taking reciprocals in 0 < u <= v?"]
sub = by["In a limit, may you replace one part by its limit while another part still depends on n?"]
sw = by["Limit of a sum of similar terms, like sum_{k=1}^{n+1} 1/sqrt(n^2+k)?"]
tel_f, tel_b, tel_ex = segs(tel['front'])[0], segs(tel['back'])[0], segs(tel['why'])[3]
rec_b = segs(rec['back'])[0]
sub_ex = segs(sub['why'])[0]
sw_lo, sw_hi = segs(sw['why'])[2], segs(sw['why'])[3]   # [0] is n + 1, [1] is n, [4] is the limit 1
lo_b = lambda s: (N + 1)*P(s)

checks = [("telescoping back", lambda t=tel_b: tel_ok(tel_f, t)),
          ("telescoping example", lambda t=tel_ex: ex_ok(t)),
          ("reciprocal back", lambda t=rec_b: recip_ok(t)),
          ("partial-substitution example limit 1/2", lambda t=sub_ex: lim_ok(t, sp.Rational(1, 2))),
          ("sum: (n+1)*smallest -> 1", lambda t=sw_lo: sp.limit(lo_b(t), N, sp.oo) == 1),
          ("sum: (n+1)*largest -> 1", lambda t=sw_hi: sp.limit(lo_b(t), N, sp.oo) == 1),
          ("sum: smallest <= largest", lambda: all(float(P(sw_lo).subs(N, m)) <= float(P(sw_hi).subs(N, m)) for m in range(1, 50)))]
bad = [n for n, f in checks if not f()]
print(f"{len(checks)} shown formulas checked, {len(bad)} wrong", bad)

MUT = [("telescoping back", tel_b, lambda t: tel_ok(tel_f, t), [(r'\dfrac1d', r'\dfrac1a'), (' - ', ' + '), ('+ d', '+ a')]),
       ("telescoping example", tel_ex, ex_ok, [(r'\frac15', r'\frac16'), ('5k + 1}\\right', '5k + 2}\\right'), (' - \\frac', ' + \\frac')]),
       ("reciprocal back", rec_b, recip_ok, [(r'\frac1v \le \frac1u', r'\frac1u \le \frac1v')]),
       ("partial sub", sub_ex, lambda t: lim_ok(t, sp.Rational(1, 2)), [('- 1', '- 2'), (r'\frac1n', r'\frac2n')]),
       ("sum lo", sw_lo, lambda t: float(P(t).subs(N, 3)) <= min(1/(9 + k)**0.5 for k in range(1, 5)) + 1e-12, [('n + 1}', 'n}')])]
caught = missed = 0
for name, s, f, muts in MUT:
    for a, b in muts:
        if a not in s: print("  mutation not applicable:", name, a); continue
        m = s.replace(a, b, 1)
        try: r = f(m)
        except Exception: r = False
        if r: missed += 1; print("  not caught:", name, m)
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} not caught")
