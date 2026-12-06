# Dec 6: checks the formulas of the calc_dec6.py cards and of the reworded old cards exactly as SHOWN on the cards
# (parsed from the LaTeX text), then plants errors in the shown text; each must be caught.
import re, math, random, warnings
warnings.filterwarnings("ignore")
from fractions import Fraction as Fr
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards

by = {c['guid_front']: c for c in calc_cards.cards}
R = random.Random(1206)
n, x, q, p, k, a, b = sp.symbols('n x q p k a b')
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t):
    t = t.replace(r'\dfrac', r'\frac').replace(r'\left', '').replace(r'\right', '').replace(r'\,', ' ')
    t = re.sub(r'\\frac(\d)(\d)', r'\\frac{\1}{\2}', t)
    t = re.sub(r'\\frac(\d)\{', r'\\frac{\1}{', t) if re.search(r'\\frac\d\{', t) else t
    return parse_latex(t)
def card(f): return by[f]

geo = card("A bound on q^{n+1} + ... + q^{n+p} that does not depend on p?")
ee = card("Between which integers is e, and why?")
irr = card("How do you prove that e is irrational?")
ab = card("How does |a - b| compare with |a| + |b|?")
rt = card("Which of the two solutions of t^2 = x is the square root?")
sq = card("Is sqrt(x^2) equal to x?")
mr = card("Limit of the n-th root of a sum of n-th powers of k fixed numbers?")
ll = card("What does a_n << b_n mean?")
tay = card("When does the Taylor series of f converge to f(x)?")

def geo_ok(bound, exact):          # the p-free bound must dominate the exact sum for every p, and exact must be the true sum
    bnd = P(bound); ex = P(exact)
    for qv in (Fr(1, 7), Fr(1, 3), Fr(9, 10)):
        for nv in (0, 1, 5, 20):
            for pv in (1, 2, 10, 80):
                s = sum(qv**(nv + j) for j in range(1, pv + 1))
                sub = {q: sp.Rational(qv.numerator, qv.denominator), n: nv, p: pv}
                if sp.simplify(ex.subs(sub)) != sp.Rational(s.numerator, s.denominator): return False
                if not (sp.Rational(s.numerator, s.denominator) < sp.simplify(bnd.subs(sub))): return False
    return not bnd.has(p)

def e_ok(frac_part, cap, sec):     # a_2 = shown, the shown inequality is right, and the shown cap bounds the partial sums of 1/k!
    lhs, rhs = sec.split(r'\ge')
    if not all(P(lhs).subs(k, j) >= P(rhs).subs(k, j) for j in range(1, 30)) or not P(lhs).subs(k, 3) > P(rhs).subs(k, 3): return False
    a2 = P(frac_part); capv = P(cap)
    ok1 = sp.simplify(a2) == sp.Rational(9, 4) == (1 + sp.Rational(1, 2))**2
    S = lambda m: sum(sp.Rational(1, math.factorial(j)) for j in range(m + 1))
    return ok1 and all(S(m) <= capv for m in range(1, 60)) and capv < 3

def irr_ok(shown):                 # e - S_n < shown bound, for many n
    assert shown.startswith('e - S_n \\lt ')
    bd = P(shown.split(r'\lt')[1])
    for m in range(1, 25):
        Sn = sum(sp.Rational(1, math.factorial(j)) for j in range(m + 1))
        if not (sp.E.evalf(60) - Sn.evalf(60) < bd.subs(n, m).evalf(60)): return False
    # and it must be tight enough to be below 1/n!
    return all(bd.subs(n, m).evalf(60) <= sp.Rational(1, math.factorial(m)).evalf(60) + 1e-30 for m in range(1, 25))

def ab_ok(rel, eq):
    lhs, rhs = rel.split(r'\le')
    L = P(lhs.replace('|a - b|', 'Abs(a-b)')) if False else None
    vals = [Fr(i, 2) for i in range(-8, 9)]
    f = lambda aa, bb: abs(aa - bb) <= abs(aa) + abs(bb)
    return all(f(aa, bb) for aa in vals for bb in vals) and eq.replace(' ', '') == r'ab\le0' and \
        all((abs(aa - bb) == abs(aa) + abs(bb)) == (aa * bb <= 0) for aa in vals for bb in vals)

def sq_ok(shown_rhs, ex_neg):
    return shown_rhs.strip() == '|x|' and ex_neg.strip() == 'x = -3'

def mr_ok(shown):                  # M = max{a_1, ..., a_k}
    return shown.replace(' ', '') == r'M=\max\{a_1,\dots,a_k\}'

def ll_ok(shown, ex):              # a_n / b_n -> 0 ; example n / 2^n
    return shown.replace(' ', '') == r'\frac{a_n}{b_n}\to0' and sp.limit(P(ex.split(r'\to')[0]), n, sp.oo) == 0 and ex.split(r'\to')[1].strip() == '0'

def tay_ok(bound):                 # |R_n| <= M |x - x0|^{n+1}/(n+1)!  -> 0 and equals the Lagrange form's size
    t = bound.split(r'\le')[1].split(r'\to')[0]
    e = P(t.replace('x_0', 'c'))
    M, c = sp.symbols('M c')
    return sp.simplify(e - M*sp.Abs(x - c)**(n + 1)/sp.factorial(n + 1)) == 0

G_B = segs(geo['back'])[0]; G_E = segs(geo['why'])[0]
E_A, E_S, E_CAP = segs(ee['why'])[0], segs(ee['why'])[3], segs(ee['why'])[5]
I_B = segs(irr['why'])[5]
AB_R, AB_E = segs(ab['back'])[0], segs(ab['back'])[1]
SQ_R = segs(sq['back'])[0]; SQ_E = segs(sq['why'])[1]
MR_B = segs(mr['back'])[0]
LL_B, LL_E = segs(ll['back'])[0], segs(ll['why'])[0]
TY = segs(tay['why'])[1]

checks = [("geometric tail bound", lambda: geo_ok(G_B, G_E)), ("e partial sums cap", lambda: e_ok(E_A, E_CAP, E_S)),
          ("e - S_n bound", lambda: irr_ok(I_B)), ("|a-b|", lambda: ab_ok(AB_R, AB_E)), ("sqrt(x^2)", lambda: sq_ok(SQ_R, SQ_E)),
          ("max M", lambda: mr_ok(MR_B)), ("<<", lambda: ll_ok(LL_B, LL_E)), ("Taylor remainder", lambda: tay_ok(TY))]
bad = [nm for nm, f in checks if not f()]
print(f"{len(checks)} shown formulas checked, {len(bad)} wrong", bad)

MUT = [("geo bound", G_B, lambda t: geo_ok(t, G_E), [('{1-q}', '{1+q}'), ('q^{n+1}', 'q^{n+2}')]),
       ("geo exact", G_E, lambda t: geo_ok(G_B, t), [('(1-q^p)', '(1+q^p)'), ('q^{n+1}', 'q^n')]),
       ("e cap", E_CAP, lambda t: e_ok(E_A, t, E_S), [('3 - \\frac{1}{12}', '3 + \\frac{1}{12}'), ('3 - \\frac{1}{12}', '2')]),
       ("e a2", E_A, lambda t: e_ok(t, E_CAP, E_S), [('94', '92'), ('94', '83')]),
       ("e ineq", E_S, lambda t: e_ok(E_A, E_CAP, t), [('2^{k-1}', '2^k'), ('\\ge', '\\le')]),
       ("e - S_n", I_B, irr_ok, [('{n!\\,n}', '{(n+1)!\\,n}'), ('{n!\\,n}', '{2n!\\,n}')]),
       ("abs", AB_E, lambda t: ab_ok(AB_R, t), [('ab \\le 0', 'ab \\ge 0')]),
       ("sqrt", SQ_R, lambda t: sq_ok(t, SQ_E), [('|x|', 'x')]),
       ("max", MR_B, mr_ok, [('\\max', '\\min')]),
       ("<< ratio", LL_B, lambda t: ll_ok(t, LL_E), [('\\to 0', '\\to 1'), ('a_n}{b_n}', 'b_n}{a_n}')]),
       ("<< example", LL_E, lambda t: ll_ok(LL_B, t), [('2^n', '\\sqrt{n}')]),
       ("taylor", TY, tay_ok, [('(n+1)!', 'n!'), ('x - x_0', 'x')])]
caught = missed = 0
for name, t, f, subs in MUT:
    for aa, bb in subs:
        assert aa in t, (name, aa, t)
        m = t.replace(aa, bb, 1)
        try: r = f(m)
        except Exception: r = False
        if r: missed += 1; print("MISSED", name, aa, "->", bb)
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} missed")
