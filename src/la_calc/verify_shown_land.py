# Nov 20: checks the formulas of the Landesman-audit cards (calc_land.py) exactly as SHOWN on the cards: the Back's
# LaTeX is parsed and compared with expected expressions written separately here; then errors are planted.
import re, sys, random, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
from sympy.core.function import AppliedUndef
import calc_cards
S = sp.Symbol
PRE = [(r"\left(\dfrac fg\right)'", 'D'), (r"(fg)'", 'D'), (r"(F\circ f)'(x_0)", 'D'), (r"(f^{-1})'(y_0)", 'D'),
       (r"F'(f(x_0))", 'A'), (r"f'(x_0)", 'B'), (r"f'(a)", 'A'), (r"g'(a)", 'B'), (r"f^{(n+1)}(c)", 'K'), (r"R_n(x)", 'R'),
       (r"f'", 'F_{1}'), (r"g'", 'G_{1}'), (r'\text{arccot}', 'acot'), (r'\infty', '60'), (r'\displaystyle', ''), (r'\dfrac', r'\frac'),
       (r'\frac1x', r'\frac{1}{x}'), (r'\left', ''), (r'\right', ''), (r'\cdot', '*'), (r'\,', ' '), (r'\cos^2 x', r'(\cos{x})^{2}')]
def side(t):
    for a, b in PRE: t = t.replace(a, b)
    e = parse_latex(t)
    e = e.replace(lambda z: isinstance(z, AppliedUndef) and len(z.args) == 1 and z.func.__name__ not in ('acot',), lambda z: S(z.func.__name__)*z.args[0])
    e = e.replace(lambda z: isinstance(z, AppliedUndef) and z.func.__name__ == 'acot', lambda z: sp.acot(z.args[0]))
    return e.subs({S('pi'): sp.pi, S('e'): sp.E, S('i'): sp.I})
def top_eq(seg):   # position of the first '=' outside braces (so "n=0" in a sum's lower limit is ignored)
    d = 0
    for i, ch in enumerate(seg):
        d += (ch == '{') - (ch == '}')
        if ch == '=' and d == 0: return i
    return -1
def value(seg, rhs_only):
    k = top_eq(seg)
    if k < 0: return side(seg)
    if rhs_only: return side(seg[k + 1:])
    return side(seg[:k]) - side(seg[k + 1:])
x, a, m, n, al = S('x'), S('a'), S('m'), S('n'), S('alpha')
f, g = S('f'), S('g')
CASES = [  # (english front key, back math segment, rhs only?, expected)
 ("Product rule?", 0, False, S('D') - (S('F_{1}')*g + f*S('G_{1}'))),
 ("Quotient rule?", 0, False, S('D') - (S('F_{1}')*g - f*S('G_{1}'))/g**2),
 ("Chain rule?", 0, False, S('D') - S('A')*S('B')),
 ("Derivative of an inverse function at y0 = f(x0)?", 0, False, S('D') - 1/S('B')),
 ("Power rule (x^alpha)'?", 0, True, al*x**(al - 1)),
 ("(ln x)'?", 0, True, 1/x),
 ("(a^x)'?", 0, True, a**x*sp.log(a)),
 ("(tan x)'?", 0, True, 1/sp.cos(x)**2),
 ("Derivative of arccot x?", 0, True, -1/(1 + x**2)),
 ("f(a) = g(a) = 0, both differentiable at a, g'(a) != 0: limit of f/g?", 0, True, S('A')/S('B')),
 ("Lagrange remainder R_n(x) = f(x) - P_n(x)?", 0, False, S('R') - S('K')/sp.factorial(n + 1)*(x - S('x_{0}'))**(n + 1)),
 ("Maclaurin series of sin x?", 0, True, sp.sin(x)),
 ("Maclaurin series of cos x?", 0, True, sp.cos(x)),
 ("Maclaurin series of ln(1+x), and where does it equal the function?", 0, True, sp.log(1 + x)),
 ("Euler's formula?", 0, False, sp.Integer(0)),
 ("Meaning of a^(m/n) (a > 0, n natural)?", 0, False, sp.Integer(0)),
 ("Meaning of a^(m/n) (a > 0, n natural)?", 0, True, a**(m/n)),
]
def byfront(cards): return {c['guid_front']: c for c in cards if 'guid_front' in c}
def segs(c):   # a formula split over two lines ("... <br> = ...") is joined back into one segment
    out = []
    for z in re.findall(r'\\\((.*?)\\\)', c['back']):
        if z.lstrip().startswith('=') and out: out[-1] += ' ' + z
        else: out.append(z)
    return out
def same(e1, e2, rng):
    syms = sorted((e1.free_symbols | e2.free_symbols), key=str)
    for _ in range(12):
        vals = {s_: rng.choice([0.3, 0.45, 0.7, 0.85]) if str(s_) in ('x',) else (rng.choice([2, 3, 4]) if str(s_) in ('n', 'm') else rng.uniform(0.3, 2.0)) for s_ in syms}
        try:
            u, v = complex(sp.N(e1.subs(vals))), complex(sp.N(e2.subs(vals)))
        except Exception: return False
        if abs(u - v) > 1e-6*max(1, abs(v)): return False
    return True
def run(cards, rng):
    bf = byfront(cards); bad = []
    for key, i, rhs, exp in CASES:
        got = value(segs(bf[key])[i], rhs)
        if not same(got, exp, rng): bad.append(f"{key}: shown {segs(bf[key])[i]!r} -> {got}, expected {exp}")
    return bad
if __name__ == "__main__":
    rng = random.Random(3); cards = calc_cards.cards
    bad = run(cards, rng)
    print(f"shown-formula check (Landesman cards): {len(CASES)} formulas, {len(bad)} mismatches"); [print(' -', b) for b in bad]
    MUT = [('+', '-'), ('-', '+'), ('2', '3'), ('n+1', 'n'), (r'\alpha-1', r'\alpha+1'), (r'\ln a', r'\ln x'), (r'\cos', r'\sin'),
           ('(-1)^n', '(-1)^{n+1}'), ('2n+1', '2n'), ('{m}', '{2m}'), ('^m', '^{m+1}'), ('g^2', 'g'), (r'i\sin', r'\sin'), ('1 + x^2', '1 - x^2')]
    caught = missed = 0; ml = []
    bf = byfront(cards)
    for key, i, rhs, exp in CASES:
        seg = segs(bf[key])[i]
        for a_, b_ in MUT:
            if a_ not in seg: continue
            mut = seg.replace(a_, b_, 1)
            try: got = value(mut, rhs); hit = not same(got, exp, rng)
            except Exception: hit = True
            if hit: caught += 1
            else: missed += 1; ml.append((key, seg, mut))
    print(f"planted errors: {caught} caught, {missed} not caught"); [print('   not caught:', z) for z in ml]
    sys.exit(1 if bad else 0)
