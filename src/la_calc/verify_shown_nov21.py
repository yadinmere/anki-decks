# Nov 21: checks the formulas of the calc_nov21.py cards exactly as SHOWN on the cards. Each relation (=, \le, \lt)
# is taken from the card's text, parsed from LaTeX, and tested at many random points with x, y >= 0. Then errors are
# planted in the shown text, and each must be caught.
import re, random, warnings
warnings.filterwarnings("ignore")
import sympy as sp
from sympy.parsing.latex import parse_latex
import calc_cards

R = random.Random(21)
X, Y, T = sp.symbols('x y t')
def clean(t):
    t = t.replace(r'\left', '').replace(r'\right', '').replace('a_n', 'x').replace(r'\cdot', '*')
    t = re.sub(r'(?<![A-Za-z\\])a(?![A-Za-z_])', 'y', t)
    return t
SQ = sp.sqrt
def sides_match(seg, exp):
    # the two sides as shown must equal sides written separately here (catches true-but-different statements too)
    m = re.search(r'\\le(?![a-z])|\\lt(?![a-z])|=', seg)
    L, Rr = parse_latex(clean(seg[:m.start()])), parse_latex(clean(seg[m.end():]))
    f = sp.lambdify((X, Y, T), [L - exp[0], Rr - exp[1]], 'math')
    for _ in range(200):
        x, y, t = R.uniform(0, 3)**3, R.uniform(0, 3)**3, R.uniform(-5, 5)
        if any(abs(v) > 1e-9*(1 + x + y + t*t) for v in f(x, y, t)): return False
    return m.group(0) == exp[2]
def holds(seg):
    m = re.search(r'\\le(?![a-z])|\\lt(?![a-z])|=', seg)
    if not m: raise ValueError("no relation in " + seg)
    rel = m.group(0); L, Rr = clean(seg[:m.start()]), clean(seg[m.end():])
    f = sp.lambdify((X, Y, T), parse_latex(L) - parse_latex(Rr), 'math')
    for _ in range(400):
        x, y, t = R.uniform(0, 3)**R.choice((1, 3, 6)), R.uniform(0, 3)**R.choice((1, 3, 6)), R.uniform(-5, 5)
        v = f(x, y, t)
        if rel == '=' and abs(v) > 1e-9*(1 + x + y + t*t): return False
        if rel in (r'\le', r'\lt') and v > 1e-9*(1 + x + y): return False
    return True

# (english front, field, index of the math segment in that field, expected (left side, right side, relation))
D = SQ(X) - SQ(Y)
WANT = [("How do you turn a difference of square roots into x - y (conjugate)?", 'back', (1, 2), (D*(SQ(X) + SQ(Y)), X - Y, '=')),
        ("For x, y >= 0: |sqrt x - sqrt y| compared with sqrt x + sqrt y?", 'back', 0, (sp.Abs(D), SQ(X) + SQ(Y), r'\le')),
        ("For x, y >= 0: bound (sqrt x - sqrt y)^2 by |x - y|?", 'back', 0, (D**2, sp.Abs(X - Y), r'\le')),
        ("For x, y >= 0: bound (sqrt x - sqrt y)^2 by |x - y|?", 'why', 1, (sp.Abs(D), SQ(sp.Abs(X - Y)), r'\le')),
        ("Why write t^2 as |t||t| before bounding one factor?", 'why', 0, (T**2, sp.Abs(T)**2, '=')),
        ("If a_n >= 0 and a_n -> a, also when a = 0: limit of sqrt(a_n)?", 'why', 0, (sp.Abs(D), SQ(sp.Abs(X - Y)), r'\le'))]
by = {c['guid_front']: c for c in calc_cards.cards}
segs = []
EXP = {}
for key, fld, i, e in WANT:
    found = re.findall(r'\\\((.*?)\\\)', by[key][fld])
    s = ' '.join(found[j] for j in i) if isinstance(i, tuple) else found[i]   # a formula split over two lines
    segs.append((key, s)); EXP[s] = e
bad = [(k, s) for k, s in segs if not (holds(s) and sides_match(s, EXP[s]))]
print(f"{len(segs)} shown relations checked, {len(bad)} wrong")
for b in bad: print("  WRONG:", b)

MUT = [(r'\le ', r'\ge '), (' - ', ' + '), (' + ', ' - '), ('^2', '^3'), (r'\sqrt{|x - y|}', '|x - y|'), (r'\sqrt{|a_n - a|}', '|a_n - a|')]
caught = missed = 0
for k, s in segs:
    for a, b in MUT:
        if a not in s: continue
        for j in [m.start() for m in re.finditer(re.escape(a), s)]:
            mut = s[:j] + b + s[j + len(a):]
            try: res = holds(mut) and sides_match(mut, EXP[s])
            except Exception: res = False
            if res: missed += 1; print("  not caught:", k, mut)
            else: caught += 1
print(f"planted errors: {caught} caught, {missed} not caught")

# Nov 21 (c): the indeterminate-forms card must show exactly the seven forms, each once
def forms(t):
    t = re.sub(r'\\\(|\\\)|<br>|<[^>]*>|\\ |\s', '', t)
    t = t.replace(r'\frac00', '0/0').replace(r'\frac\infty\infty', 'inf/inf').replace(r'\infty', 'inf').replace(r'\cdot', '*')
    return [f for f in t.split(',') if f]
WANT7 = sorted(['inf-inf', '0*inf', '0/0', 'inf/inf', '1^inf', '0^0', 'inf^0'])
back = by["Which limit forms are indeterminate (no substituting)?"]['back']
got = sorted(forms(back))
print("indeterminate forms shown:", got, "OK" if got == WANT7 else "WRONG")
bad7 = 0
for a, b in [('1^\\infty', '1^0'), ('0^0', '0^1'), ('\\infty^0', '\\infty^1'), ('\\infty - \\infty', '\\infty + \\infty'), ('0 \\cdot', '1 \\cdot')]:
    if sorted(forms(back.replace(a, b, 1))) != WANT7: bad7 += 1
print(f"forms card: {bad7}/5 planted errors caught")
