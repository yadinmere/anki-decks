import math, re, sys, json, traceback, html
sys.path.insert(0, '.')
from cards import cards

problems = []
def prob(c, msg): problems.append(f"[{c['sub']}] {re.sub('<.*?>', '', c['front'])[:70]} :: {msg}")

# ---------------- 1. units / dimensions ----------------
class DimErr(Exception): pass
class Q:
    __slots__ = ('d',)
    def __init__(s, d=(0, 0, 0)): s.d = tuple(d)
    def __repr__(s): return f"[M^{s.d[0]} L^{s.d[1]} T^{s.d[2]}]"
def q(o): return o if isinstance(o, Q) else Q()
def _add(s, o):
    o = q(o)
    if s.d != o.d: raise DimErr(f"adding {s} and {o}")
    return Q(s.d)
for nm in ('__add__', '__radd__', '__sub__', '__rsub__'): setattr(Q, nm, _add)
Q.__neg__ = lambda s: s
Q.__pos__ = lambda s: s
Q.__mul__ = Q.__rmul__ = lambda s, o: Q(tuple(a + b for a, b in zip(s.d, q(o).d)))
Q.__truediv__ = lambda s, o: Q(tuple(a - b for a, b in zip(s.d, q(o).d)))
Q.__rtruediv__ = lambda s, o: Q(tuple(b - a for a, b in zip(s.d, q(o).d)))
Q.__pow__ = lambda s, n: Q(tuple(a * n for a in s.d))
def dimless(f):
    def g(x):
        if isinstance(x, Q) and any(x.d): raise DimErr(f"{f}() of {x}")
        return Q()
    return g
def sqrt(x): return Q(tuple(a / 2 for a in x.d)) if isinstance(x, Q) else math.sqrt(x)
ns = dict(sin=dimless('sin'), cos=dimless('cos'), tan=dimless('tan'), exp=dimless('exp'), log=dimless('log'), atan=dimless('atan'), sqrt=sqrt)
D = dict(  # (mass, length, time)
    m=(1,0,0), M=(1,0,0), r=(0,1,0), r0=(0,1,0), dr=(0,1,0), x=(0,1,0), y=(0,1,0), h=(0,1,0), l=(0,1,0), s=(0,1,0),
    t=(0,0,1), v=(0,1,-1), v0=(0,1,-1), u=(0,1,-1), a=(0,1,-2), g=(0,1,-2), F=(1,1,-2), k=(1,0,-2), kd=(0,0,-1),
    mu=(0,0,0), th=(0,0,0), al=(0,0,0), omega=(0,0,-1), f=(0,0,-1), thd=(0,0,-1), thdd=(0,0,-2), rd=(0,1,-1), rdd=(0,1,-2),
    alph=(0,0,-2), E=(1,2,-2), Pw=(1,2,-3), p=(1,1,-1), I=(1,2,0), Lang=(1,2,-1), tau=(1,2,-2), beta=(1,0,-1),
    rho=(1,-3,0), Vol=(0,3,0))
dim_checked = 0
for c in cards:
    for lhs, rhs in c['dims']:
        env = dict(ns); env.update({k_: Q(v_) for k_, v_ in D.items()}); env.update({k_: Q(v_) for k_, v_ in c['extra'].items()})
        try:
            L = q(eval(lhs, env)); R_ = q(eval(rhs, env))
            if L.d != R_.d: prob(c, f"UNITS: {lhs} {L} vs {rhs} {R_}")
            dim_checked += 1
        except DimErr as e: prob(c, f"UNITS: {e}")
        except Exception as e: prob(c, f"dims eval error {e!r}")

# sanity test of the units checker itself
for bad in [("v", "a*t*t"), ("F", "m*v"), ("x", "x + t")]:
    env = dict(ns); env.update({k_: Q(v_) for k_, v_ in D.items()})
    try:
        L, R_ = q(eval(bad[0], env)), q(eval(bad[1], env))
        assert L.d != R_.d, "units checker missed " + str(bad)
    except DimErr: pass

# ---------------- 2. truth checks ----------------
truth_checked = 0
for c in cards:
    if c['check'] is None: continue
    try:
        ok = c['check']()
        if ok is not True and ok is not None and not ok: prob(c, f"CHECK returned {ok}")
        truth_checked += 1
    except Exception as e:
        prob(c, "CHECK FAILED: " + (str(e) or repr(e))[:200])

# ---------------- 3. text rules ----------------
def plain(s):
    s = re.sub(r'<.*?>', '', s)
    s = re.sub(r'\\\((.*?)\\\)', lambda m: re.sub(r'\\[a-zA-Z]+|[{}^_]', '', m.group(1)), s)
    return s
fronts = set()
for c in cards:
    key = (c['sub'], c['front'])
    if key in fronts: prob(c, "duplicate front")
    fronts.add(key)
    for fld in ('front', 'back', 'why'):
        s = c[fld]
        if '\\"' in s: prob(c, f"stray backslash-quote in {fld}")
        if s.count(r'\(') != s.count(r'\)'): prob(c, f"unbalanced \\( \\) in {fld}")
        for seg in re.findall(r'\\\((.*?)\\\)', s):
            if seg.count('{') != seg.count('}'): prob(c, f"unbalanced braces in {fld}: {seg}")
    if len(plain(c['back'])) > 110: prob(c, f"answer too long ({len(plain(c['back']))} chars): {plain(c['back'])}")
    if len(re.findall(r'[.!?](\s|$)', plain(c['why']).replace('e.g.', 'eg'))) > 2: prob(c, "why has more than 2 sentences")

# ---------------- report ----------------
print(f"{len(cards)} cards | {truth_checked} truth-checked | {dim_checked} unit equations checked | {len(problems)} problems")
for p in problems: print("  -", p)
json.dump([re.findall(r'\\\((.*?)\\\)', c[f]) for c in cards for f in ('front', 'back', 'why')], open('exprs.json', 'w'))
sys.exit(1 if problems else 0)
