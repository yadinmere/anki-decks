# Shown-text check for new closed-form cards: the Back's LaTeX itself is parsed and compared with an independent computation.
import re, sys, math, copy
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
import sympy as sp
import calc_cards
def tex2expr(tex, names):
    s = tex
    for a, b in [(r'\dfrac', r'\frac'), (r'\,', ''), (r'\ln', 'log'), (r'\;', '')]: s = s.replace(a, b)
    s = re.sub(r'\^\{([^{}]*)\}', r'^(\1)', s)
    for _ in range(4): s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'(\w)!', r'factorial(\1)', s); s = re.sub(r'\(([^()]*)\)!', r'factorial(\1)', s)
    s = s.replace('{', '(').replace('}', ')')
    return parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application, convert_xor), local_dict={**{n: sp.Symbol(n) for n in names}, 'e': sp.E})
def back_math(c): return re.findall(r'\\\((.*?)\\\)', c['back'])
n, k, q, xx = sp.symbols('n k q x')
CASES = [  # (english front = note key, which math segment of the back, variables, independent value)
    ("Sum 1 + 2 + ... + n?", 0, ['n'], lambda v: sum(range(1, v['n'] + 1)), [dict(n=m) for m in (1, 2, 7, 30)]),
    ("Finite geometric sum?", 0, ['q', 'n', 'a_1'], lambda v: sum(sp.Rational(v['a_1'])*sp.Rational(v['q'])**j for j in range(v['n'])), [dict(q=sp.Rational(1, 3), n=5, a_1=1), dict(q=-2, n=4, a_1=3), dict(q=5, n=1, a_1=sp.Rational(-2, 7))]),
    ("Binomial coefficient n choose k?", 0, ['n', 'k'], lambda v: math.comb(v['n'], v['k']), [dict(n=6, k=2), dict(n=9, k=9), dict(n=5, k=0), dict(n=10, k=3)]),
    ("Sum of all binomial coefficients of n?", 0, ['n'], lambda v: sum(math.comb(v['n'], j) for j in range(v['n'] + 1)), [dict(n=m) for m in (0, 1, 5, 9)]),
    ("Sum of the alternating harmonic series?", 0, [], lambda v: (sum((-1)**(j + 1)/j for j in range(1, 2000001)) + sum((-1)**(j + 1)/j for j in range(1, 2000002)))/2, [dict()]),
    ("Limit of (1 + x/n)^n?", 0, ['x'], lambda v: sp.limit((1 + sp.Rational(v['x'])/n)**n, n, sp.oo), [dict(x=1), dict(x=-2), dict(x=sp.Rational(1, 2))]),
]
def geo(c):   # geometric series: second math segment of the back is the sum
    e = tex2expr(back_math(c)[1], ['q', 'a_1'])
    return all(abs(float(e.subs({q: v, sp.Symbol('a_1'): a}) - 0) - a*sum(v**j for j in range(600))) < 1e-9 for v in (0.5, -0.6, 0.9) for a in (1, -3, 0.5))
def run(cards):
    bad = []
    byfront = {c['guid_front']: c for c in cards if 'guid_front' in c}
    for key, seg, names, truth, pts in CASES:
        c = byfront[key]; e = tex2expr(back_math(c)[seg], names)
        for v in pts:
            got = e.subs({sp.Symbol(a): b for a, b in v.items()})
            if abs(sp.N(got - truth(v))) > 1e-9: bad.append(f"{key}: shown {back_math(c)[seg]} gives {got} at {v}, true {truth(v)}"); break
    if not geo(byfront["Geometric series: when does it converge, and to what?"]): bad.append("geometric series sum")
    return bad
if __name__ == "__main__":
    cards = calc_cards.cards
    bad = run(cards); print(f"{len(CASES) + 1} new formula cards checked from shown text, {len(bad)} problems"); [print(' -', b) for b in bad]
    MUT = [("Sum 1 + 2 + ... + n?", "n(n+1)", "n(n-1)"), ("Finite geometric sum?", "1 - q^n", "1 - q^{n+1}"), ("Binomial coefficient n choose k?", "(n-k)!", "(n+k)!"),
           ("Sum of all binomial coefficients of n?", "2^n", "n^2"), ("Sum of the alternating harmonic series?", r"\ln 2", r"\ln 3"), ("Limit of (1 + x/n)^n?", "e^x", "e^{2x}"),
           ("Geometric series: when does it converge, and to what?", r"\dfrac{a_1}{1-q}", r"\dfrac{a_1}{1+q}")]
    missed = 0
    for key, old, new in MUT:
        cs = copy.deepcopy([{k_: v_ for k_, v_ in c.items() if k_ != 'check'} for c in cards]); c = [c for c in cs if c.get('guid_front') == key][0]
        assert old in c['back'], (key, old, c['back']); c['back'] = c['back'].replace(old, new, 1)
        if not run(cs): missed += 1; print("  MUTATION MISSED:", key)
    print(f"mutation test: {len(MUT) - missed}/{len(MUT)} planted errors caught")
    sys.exit(1 if bad or missed else 0)
