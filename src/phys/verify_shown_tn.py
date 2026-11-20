# Shown-text check for the a_t / a_n cards: the Back's LaTeX is translated to numpy and compared
# with independent numbers (finite-difference speed change, perpendicular part, 3-point circle radius).
import re, sys, copy
import numpy as np
sys.path.insert(0, '.')
import cards as C
class Vec(np.ndarray):
    def __xor__(s, o): return np.cross(s, o).view(Vec)
def tr(tex):
    s = tex
    for a, b in [(r'\dfrac', r'\frac'), (r'\left', ''), (r'\right', ''), (r'\vec a', 'A'), (r'\vec v', 'V'), (r'\cdot', '@'), (r'\times', '^'),
                 (r'\rho', 'rho'), ('a_t', 'at'), ('a_n', 'an'), (r'\sqrt', 'sqrt'), (r'\,', ''), (' ', '')]:
        s = s.replace(a, b)
    for _ in range(3): s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'\|([^|]*)\|', r'norm(\1)', s)
    s = s.replace('{', '(').replace('}', ')').replace('^2', '**2')
    s = re.sub(r'\)(?=[A-Za-z(])', ')*', s)
    s = re.sub(r'(?<![A-Za-z])v(?![A-Za-z])', '(norm(V))', s); s = re.sub(r'(?<![A-Za-z])a(?![A-Za-z])', '(norm(A))', s)
    return s
def ev(expr, env): return eval(expr, {'norm': np.linalg.norm, 'sqrt': np.sqrt}, env)
KEYS = ["Tangential acceleration \\(a_t\\) from", "Normal acceleration \\(a_n\\) from \\(\\vec a\\)", "Normal acceleration \\(a_n\\) from \\(|\\vec a|\\)",
        "Normal acceleration \\(a_n\\) from the speed"]
def run(cards):
    bad = []
    for key in KEYS:
        c = [c for c in cards if key in c['front']]; assert len(c) == 1, key; c = c[0]
        math = re.findall(r'\\\((.*?)\\\)', c['back'])[0]; lhs, rhs = math.split('=')
        for P, V, A_, t0 in C._tn_cases():
            v_, a_ = C._num(V, t0), C._num(A_, t0); h = 1e-5
            at_true = (np.linalg.norm(C._num(V, t0 + h)) - np.linalg.norm(C._num(V, t0 - h))) / (2*h)
            an_true = np.linalg.norm(a_ - (a_ @ v_) / (v_ @ v_) * v_)
            env = dict(A=a_.view(Vec), V=v_.view(Vec), at=at_true, rho=C._osc_radius(P, t0))
            got = ev(tr(rhs), env); want = at_true if 'a_t' in lhs else an_true
            if not abs(got - want) < 1e-4 * max(1, abs(want)): bad.append(f"{key}: {rhs} -> {got} vs {want}"); break
    return bad
if __name__ == "__main__":
    bad = run(C.cards); print(f"{len(KEYS)} a_t/a_n cards checked from shown text, {len(bad)} problems"); [print(' -', b) for b in bad]
    MUT = [(KEYS[0], r"\vec a\cdot\vec v}{|\vec v|}", r"\vec a\cdot\vec v}{|\vec v|^2}"), (KEYS[0], r"\vec a\cdot\vec v", r"|\vec a||\vec v|"),
           (KEYS[1], r"|\vec a\times\vec v|}{|\vec v|}", r"|\vec a\times\vec v|}{|\vec a|}"), (KEYS[2], "a^2 - a_t^2", "a^2 + a_t^2"),
           (KEYS[3], r"\dfrac{v^2}{\rho}", r"\dfrac{v}{\rho}"), (KEYS[3], r"\dfrac{v^2}{\rho}", r"\dfrac{v^2}{\rho^2}")]
    missed = 0
    for key, old, new in MUT:
        cs = copy.deepcopy(C.cards); c = [c for c in cs if key in c['front']][0]; assert old in c['back'], (key, old)
        c['back'] = c['back'].replace(old, new, 1)
        if not run(cs): missed += 1; print('  MUTATION MISSED:', old, '->', new)
    print(f"mutation test: {len(MUT) - missed}/{len(MUT)} planted errors caught")
    sys.exit(1 if bad or missed else 0)
