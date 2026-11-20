# Nov 20 (i): checks the new Math Methods formulas exactly as SHOWN on the cards (the LaTeX of the Back is parsed)
# against expressions written separately here; then plants errors to prove the check catches them.
# For identities (both sides are functions of x) the expected value of LHS - RHS is 0 at random points.
import re, sys, random
import sympy as sp
from sympy.parsing.latex import parse_latex
from sympy.core.function import AppliedUndef
sys.path.insert(0, '.')
from cards import cards

SUBS = [(r"y_1'", 'P'), (r"y_2'", 'Q'), (r'\dfrac{\partial z}{\partial y}', 'Z_{y}'), (r'\dfrac{\partial z}{\partial x}', 'Z_{x}'),
        (r'\left', ''), (r'\right', ''), (r'\dfrac', r'\frac'), (r'\tfrac', r'\frac'),
        (r'\,', ' '), (r'\displaystyle', ''), (r'\vec', ''), (r'\cdot', r' \cdot ')]
def prep(tex):
    for a_, b_ in SUBS: tex = tex.replace(a_, b_)
    return tex
def side(tex):
    tex = prep(tex)
    e = parse_latex(tex)
    e = e.replace(lambda q: isinstance(q, AppliedUndef) and len(q.args) == 1, lambda q: sp.Symbol(q.func.__name__)*q.args[0])
    return e.subs({sp.Symbol('e'): sp.E, sp.Symbol('i'): sp.I, sp.Symbol('pi'): sp.pi})
RHS_ONLY = {"\\(\\displaystyle\\int\\frac{dx}{\\sqrt{a^2 + x^2}}\\)"}
def value(seg, prefix=None):
    if prefix in RHS_ONLY: return side(seg.split('=')[-1])
    if seg.count('=') == 1:
        l, r = seg.split('=')
        return side(l) - side(r)
    return side(seg)

S = sp.Symbol
x, a, b, c, d, C = S('x'), S('a'), S('b'), S('c'), S('d'), S('C')
IDENT = 0
CASES = [   # (front start, segment index, expected value of LHS - RHS (or of the expression))
 ("Distance from the origin to the plane", 0, sp.Abs(d)/sp.sqrt(a**2 + b**2 + c**2)),
 ("How do you get the law of cosines", 1, S('B')**2 - S('A')**2 - S('C')**2 + 2*S('A')*S('C')),
 ("\\(\\dfrac{d}{dx}\\arcsin x\\)", 0, 1/sp.sqrt(1 - x**2)),
 ("\\(\\dfrac{d}{dx}\\arctan x\\)", 0, 1/(1 + x**2)),
 ("Hyperbolic sine and cosine", 0, IDENT),
 ("Hyperbolic sine and cosine", 1, IDENT),
 ("Inverse of \\(\\sinh x\\)", 0, IDENT),
 ("Euler's formula", 0, IDENT),
 ("\\(\\cos x\\) and \\(\\sin x\\) written with exponentials", 0, IDENT),
 ("\\(\\cos x\\) and \\(\\sin x\\) written with exponentials", 1, IDENT),
 ("\\(\\displaystyle\\int\\frac{x\\,dx}{x^2 + a^2}", 0, sp.log(x**2 + a**2)/2 + C),
 ("\\(\\displaystyle\\int\\ln x\\,dx\\)", 1, x*sp.log(x) - x + C),
 ("\\(\\displaystyle\\int\\frac{dx}{\\sqrt{a^2 + x^2}}\\)", 1, sp.asinh(x/a) + C),
 ("Wronskian", 0, S('W') - (S('y_{1}')*S('Q') - S('P')*S('y_{2}'))),
 ("\\(z = f(x + ay)\\)", 0, S('Z_{y}') - a*S('Z_{x}')),
]
def find(prefix):
    hits = [c_ for c_ in cards if c_['front'].startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]
def same(got, exp, rng):
    syms = sorted(got.free_symbols | (exp.free_symbols if hasattr(exp, 'free_symbols') else set()), key=str)
    if exp != IDENT and got.free_symbols != exp.free_symbols: return False
    for _ in range(25):
        vals = {s_: rng.uniform(0.2, 0.9) for s_ in syms}
        g_ = complex(sp.N(got.subs(vals))); e_ = complex(sp.N(sp.sympify(exp).subs(vals)))
        if abs(g_ - e_) > 1e-9*max(1, abs(e_)): return False
    return True

rng = random.Random(3); bad = []
for prefix, i, exp in CASES:
    segs = re.findall(r'\\\((.*?)\\\)', find(prefix)['back'])
    try: got = value(segs[i], prefix)
    except Exception as e_: bad.append(f"{prefix} [{i}]: could not parse {segs[i]!r}: {e_}"); continue
    if not same(got, exp, rng): bad.append(f"{prefix} [{i}]: shown {segs[i]!r} -> {got} vs expected {exp}")
print(f"shown-formula check (Math Methods, Nov 20): {len(CASES)} formulas, {len(bad)} mismatches")
for b_ in bad: print("  -", b_)

MUT = [('+', '-'), ('-', '+'), ('2', '3'), ('1', '2'), ('x', 'a'), (r'\cos', r'\sin'), (r'\sin', r'\cos'), ('i', ''), ('^2', '^3'), (r'\ln', r'\log_{2}')]
caught = missed = 0; missed_list = []
for prefix, i, exp in CASES:
    seg = re.findall(r'\\\((.*?)\\\)', find(prefix)['back'])[i]
    for a_, b_ in MUT:
        if a_ not in seg: continue
        mut = seg.replace(a_, b_, 1)
        if mut == seg: continue
        try: got = value(mut, prefix)
        except Exception: caught += 1; continue
        if same(got, exp, rng): missed += 1; missed_list.append((prefix, seg, mut))
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} not caught")
for m_ in missed_list: print("   not caught:", m_)
sys.exit(1 if bad else 0)
