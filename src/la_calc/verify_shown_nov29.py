# Nov 29: checks the formulas of the calc_nov29.py cards exactly as SHOWN on the cards (parsed from the
# LaTeX text), then plants errors in the shown text; each must be caught.
import re, random, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards

by = {c['guid_front']: c for c in calc_cards.cards}
R = random.Random(29)
n, x, h, L, A1 = sp.symbols('n x h L A1')
def segs(t): return re.findall(r'\\\((.*?)\\\)', t)
def P(t):
    t = t.replace(r'\dfrac', r'\frac').replace(r'\left', '').replace(r'\right', '')
    t = re.sub(r'\\frac(\d)(\d)', r'\\frac{\1}{\2}', t)
    t = re.sub(r'\\frac(\d)([a-z])', r'\\frac{\1}{\2}', t)
    t = re.sub(r'\\frac ([a-z])([a-z])', r'\\frac{\1}{\2}', t)
    return parse_latex(t)
def card(f): return by[f]

tel = card("How do you write a_n using a_1 and the differences?")
bnd = card("If |a_{n+1} - a_n| <= L for all n: how fast can |a_n| grow?")
mono = card("Ratio test |a_{n+1}/a_n| -> q < 1: what does it give about monotonicity?")
rec = card("Recursive sequence a_{n+1} = g(a_n): how to prove monotonicity without induction?")
fix = card("Recursive sequence with L = g(L): why look at c_n = a_n - L?")
om = card("How do you get lim (1 - 1/n)^n from the limit of (1 + 1/n)^n?")
qb = card("How do you prove q^n -> 0 for 0 < |q| < 1?")
ab = card("a^n / b^n -> ? when |a| < |b|")
oi = card("Limit of (1 + a_n)^{b_n} with a_n -> 0: what does it depend on?")


def tel_ok(t):     # a_n = a_1 + \displaystyle\sum_{k=1}^{n-1}(a_{k+1} - a_k), evaluated on random sequences
    m = re.fullmatch(r'a_n = a_\{?(\d)\}? \+ \\displaystyle\\sum_\{k=(\d)\}\^\{n-(\d)\}\(a_\{k\+(\d)\} - a_k\)', t.strip())
    if not m: return False
    a0, lo, off, sh = map(int, m.groups())
    for _ in range(50):
        seq = [R.randint(-50, 50) for _ in range(30)]
        a = lambda i: seq[i - 1] if 1 <= i <= 30 else None
        for N in range(1, 25):
            terms = [a(k + sh) - a(k) for k in range(lo, N - off + 1)] if a(a0) is not None else None
            if terms is None or any(v is None for v in terms) or a(N) != a(a0) + sum(terms): return False
    return True

def bnd_ok(t):     # |a_n| \le |a_1| + (n-1)L must hold for every sequence with steps <= L, and be reached by a_n = nL
    rhs = P(t.split(r'\le')[1].replace('|a_1|', 'B')).subs(sp.Symbol('B'), A1)
    f = sp.lambdify((A1, n, L), rhs)
    for _ in range(200):
        Lv = R.uniform(0.1, 3); a = [R.uniform(-5, 5)]
        for _ in range(30): a.append(a[-1] + Lv*R.uniform(-1, 1))
        if any(abs(a[k - 1]) > f(abs(a[0]), k, Lv) + 1e-9 for k in range(1, 31)): return False
    return all(abs(f(7, k, 7) - 7*k) < 1e-9 for k in range(1, 30))        # tight for a_n = nL

def mono_ok(frac, nshown):   # \frac{n^2}{2^n} increases up to n = 3, then decreases
    e = P(frac); k = int(re.search(r'\d+', nshown).group())
    v = [e.subs(n, i) for i in range(1, 60)]
    return all(v[i] < v[i + 1] for i in range(k - 1)) and all(v[i] > v[i + 1] for i in range(k - 1, 58))

def rec_ok(recur, diff):     # a_{n+1} = \frac{a_n}{2} + 1  and  a_n - a_{n+1} = \frac{a_n - 2}{2}
    g = P(recur.split('=')[1].replace('a_n', 'x'))
    d = P(diff.split('=')[1].replace('a_n', 'x'))
    return sp.simplify(x - g - d) == 0

def fix_ok(recur, Lshown, cshown):   # L = g(L), and c = a - L satisfies c_{n+1} = (shown) c_n
    g = P(recur.split('=')[1].replace('a_n', 'x'))
    Lv = P(Lshown.split('=')[1]); coef = P(cshown.split('=')[1].replace('c_n', ''))
    c = sp.Symbol('c')
    return sp.simplify(g.subs(x, Lv) - Lv) == 0 and sp.simplify(g.subs(x, c + Lv) - Lv - coef*c) == 0

def om_ok(ident, lim):       # 1 - \frac1n = \dfrac{1}{1 + \frac{1}{n-1}}, limit \frac1e
    l, r = ident.split('=')
    okk = sp.simplify(P(l) - P(r)) == 0
    return okk and sp.simplify(P(lim).subs(sp.Symbol('e'), sp.E) - sp.limit((1 - 1/n)**n, n, sp.oo)) == 0

def qb_ok(qdef, bound):      # |q| = \frac{1}{1+h};  |q|^n \le \frac{1}{1+nh}
    qv = P(qdef.split('=')[1])
    b = P(bound.split(r'\le')[1].split(r'\to')[0])
    for hv in (0.05, 0.3, 1, 4):
        for k in range(1, 200):
            if float(qv.subs(h, hv))**k > float(b.subs({n: k, h: hv})) + 1e-12: return False
    hq = sp.simplify(1/qv - 1)                       # the h that the shown |q| defines
    return sp.limit(b, n, sp.oo) == 0 and sp.simplify(hq - h) == 0 and sp.simplify(b - 1/(1 + n*hq)) == 0

def ab_ok(av, bv, shown):    # a = -3, b = 2: a < b and the shown (a/b)^n is that ratio and does not go to 0
    a = int(av.split('=')[1]); b = int(bv.split('=')[1])
    e = P(shown)
    return a < b and abs(a) > abs(b) and all(sp.nsimplify(e.subs(n, k)) == sp.Rational(a, b)**k for k in range(1, 8))

def oi_ok(ex):               # "\left(1 + \frac1n\right)^{2n} \to e^2" etc.: shown value = true limit
    parts = [p.strip() for p in re.split(r'\\to|=', ex)]
    lim = sp.limit(P(parts[0]), n, sp.oo)
    return all(sp.simplify(P(p).subs(sp.Symbol('e'), sp.E) - lim) == 0 for p in parts[1:])

T = segs(tel['back'])[0]; B = segs(bnd['back'])[0]
MF, MN = segs(mono['why'])[2], segs(mono['why'])[3]
RR, RD = segs(rec['why'])[0], segs(rec['why'])[1]
FR, FL, FC = segs(fix['why'])
OI, OL = segs(om['back'])
QD, QB = segs(qb['back'])[0], segs(qb['back'])[2]
AA, AB, AS = segs(ab['why'])[1], segs(ab['why'])[2], segs(ab['why'])[4]
E1, E2 = segs(oi['why'])[2], segs(oi['why'])[3]

checks = [("telescoping", lambda: tel_ok(T)), ("bounded differences", lambda: bnd_ok(B)),
          ("n^2/2^n up to n=3", lambda: mono_ok(MF, MN)), ("recursive difference", lambda: rec_ok(RR, RD)),
          ("fixed point c_n", lambda: fix_ok(FR, FL, FC)), ("1 - 1/n flipped", lambda: om_ok(OI, OL)),
          ("Bernoulli bound", lambda: qb_ok(QD, QB)), ("a=-3, b=2", lambda: ab_ok(AA, AB, AS)),
          ("(1+1/n)^{2n}", lambda: oi_ok(E1)), ("(1+1/n^2)^n", lambda: oi_ok(E2))]
bad = [nm for nm, f in checks if not f()]
print(f"{len(checks)} shown formulas checked, {len(bad)} wrong", bad)

MUT = [("telescoping", T, tel_ok, [('{n-1}', '{n-2}'), ('k+1', 'k+2'), ('a_1 +', 'a_2 +'), ('{k=1}', '{k=2}')]),
       ("bounded", B, bnd_ok, [('(n-1)L', 'nL/2'), ('(n-1)L', '(n-2)L'), ('|a_1| +', '|a_1|/2 +')]),
       ("mono", MF, lambda t: mono_ok(t, MN), [('n^2', 'n^3'), ('2^n', '3^n')]),
       ("mono n", MN, lambda t: mono_ok(MF, t), [('3', '4'), ('3', '2')]),
       ("rec diff", RD, lambda t: rec_ok(RR, t), [('- 2}', '- 1}'), ('{2}', '{3}')]),
       ("fixed L", FL, lambda t: fix_ok(FR, t, FC), [('2', '3')]),
       ("fixed c", FC, lambda t: fix_ok(FR, FL, t), [(r'\frac12', r'\frac13')]),
       ("flip", OI, lambda t: om_ok(t, OL), [('{n-1}', '{n+1}'), ('1 - \\frac1n', '1 + \\frac1n')]),
       ("flip lim", OL, lambda t: om_ok(OI, t), [(r'\frac1e', 'e')]),
       ("bernoulli", QB, lambda t: qb_ok(QD, t), [('{1+nh}', '{1+n^2h}')]),
       ("bernoulli q", QD, lambda t: qb_ok(t, QB), [('{1+h}', '{1+2h}')]),
       ("a,b", AA, lambda t: ab_ok(t, AB, AS), [('-3', '-1')]),
       ("ex1", E1, oi_ok, [('e^2', 'e'), ('{2n}', '{n}')]),
       ("ex2", E2, oi_ok, [('e^0 = 1', 'e^1 = e')])]
caught = missed = 0
for name, t, f, subs in MUT:
    for a, b in subs:
        assert a in t, (name, a, t)
        m = t.replace(a, b, 1)
        try: r = f(m)
        except Exception: r = False
        if r: missed += 1; print("MISSED", name, a, "->", b)
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} missed")
