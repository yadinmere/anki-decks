# Checks the equations exactly as SHOWN on the card (parsed from the Back's LaTeX) against true kinematics.
import re, sys, random
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
sys.path.insert(0, '.')
t = sp.Symbol('t')
TOK = [(r'\ddot r', ' rdd '), (r'\ddot\theta', ' thdd '), (r'\dot r', ' rd '), (r'\dot\theta', ' thd '),
       (r'\hat\imath', ' I '), (r'\hat\jmath', ' J '), (r'\hat r', ' RH '), (r'\hat\theta', ' TH '),
       (r'\vec r', ' (rr*RH) '), (r'\sin\theta', ' sin(th) '), (r'\cos\theta', ' cos(th) '), (r'\omega', ' thd '),
       (r'\,', ' '), (r'\ ', ' '), ('^', '**'), ('{', '('), ('}', ')')]
def to_vec(tex, vals):
    s = tex
    for a, b in TOK: s = s.replace(a, b)
    s = re.sub(r'\br\b', ' rr ', s)
    e = parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,),
                   local_dict={n: sp.Symbol(n) for n in 'rdd thdd rd thd I J RH TH rr th'.split()})
    th = vals['th']
    comp = []
    for unit in ({'I': 1, 'J': 0, 'RH': sp.cos(th), 'TH': -sp.sin(th)}, {'I': 0, 'J': 1, 'RH': sp.sin(th), 'TH': sp.cos(th)}):
        sub = {sp.Symbol(k): v for k, v in unit.items()}; sub.update({sp.Symbol(k): v for k, v in vals.items()})
        comp.append(float(e.subs(sub)))
    return comp
def truth(rf, thf, t0):
    x, y = rf*sp.cos(thf), rf*sp.sin(thf)
    d = lambda f, n: float(sp.diff(f, t, n).subs(t, t0))
    vals = dict(rr=float(rf.subs(t, t0)), rd=d(rf, 1), rdd=d(rf, 2), th=float(thf.subs(t, t0)), thd=d(thf, 1), thdd=d(thf, 2))
    v = [d(x, 1), d(y, 1)]; a = [d(x, 2), d(y, 2)]
    return vals, v, a
def segs(back):
    math = ''.join(re.findall(r'\\\((.*?)\\\)', back))
    parts = [p for p in math.split('=')]
    return parts[0].strip(), [p.strip() for p in parts[1:]]
def norm(u): n = (u[0]**2 + u[1]**2)**.5; return [u[0]/n, u[1]/n]
def close(p, q): return all(abs(a - b) < 1e-9*max(1, abs(b)) for a, b in zip(p, q))

# cases: (front substring, motion kind, which vector)
CASES = [("Velocity in polar coordinates?", "general", "v"), ("Acceleration vector in polar coordinates?", "general", "a"),
         ("Circular motion (\\(r\\) constant): velocity", "circle", "v"), ("Circular motion (\\(r\\) constant): acceleration", "circle", "a"),
         ("Uniform circular motion: acceleration vector", "uniform", "a"), ("\\(\\vec a\\) in terms of the position", "uniform", "a"),
         ("Counterclockwise circular motion: unit vector", "ccw", "vhat"), ("Uniform circular motion: unit vector of", "uniform", "ahat")]
def run(cards):
    bad = []; rnd = random.Random(7)
    for key, kind, which in CASES:
        c = [c for c in cards if key in c['front']]; assert len(c) == 1, key; c = c[0]
        lhs, rhss = segs(c['back'])
        for _ in range(25):
            t0 = rnd.uniform(0.1, 2.0); p = [rnd.uniform(0.3, 1.5) for _ in range(6)]
            rf = p[0] + p[1]*t + p[2]*t**2 if kind == "general" else sp.Float(p[0])
            if kind == "uniform": thf = (p[3] if rnd.random() < .5 else -p[3])*t + p[4]
            elif kind == "ccw": thf = p[3]*t + p[4]*t**2 + p[5]
            else: thf = p[3]*t + (p[4] - .9)*t**2 + p[5]*t**3 - .4
            vals, v, a = truth(rf, thf, t0)
            target = {'v': v, 'a': a, 'vhat': norm(v), 'ahat': norm(a)}[which]
            for rhs in rhss:
                got = to_vec(rhs, vals)
                if not close(got, target): bad.append(f"{key}: '{rhs}' gives {got}, true {target}"); break
            else: continue
            break
    return bad
if __name__ == "__main__":
    from cards import cards
    bad = run(cards)
    print(f"{len(CASES)} cards checked from shown text, {len(bad)} problems"); [print(' -', b) for b in bad]
    # mutation test: plant wrong versions of the shown text, every one must be caught
    import copy
    MUT = [("Acceleration vector in polar", "- r\\dot\\theta^2", "+ r\\dot\\theta^2"), ("Acceleration vector in polar", "2\\dot r", "\\dot r"),
           ("Acceleration vector in polar", "\\,\\hat r\\)", "\\,\\hat\\theta\\)"),
           ("Circular motion (\\(r\\) constant): velocity", "r\\omega\\,\\hat\\theta", "r\\omega\\,\\hat r"),
           ("Circular motion (\\(r\\) constant): acceleration", "-r\\dot\\theta^2", "r\\dot\\theta^2"),
           ("Uniform circular motion: acceleration vector", "-\\omega^2 r", "-\\omega r"), ("in terms of the position", "-\\omega^2", "\\omega^2"),
           ("Counterclockwise", "-\\sin\\theta\\,\\hat\\imath + \\cos", "\\sin\\theta\\,\\hat\\imath + \\cos"),
           ("Counterclockwise", "\\cos\\theta\\,\\hat\\jmath", "\\sin\\theta\\,\\hat\\jmath"),
           ("Uniform circular motion: unit vector", "-\\cos\\theta\\,\\hat\\imath - \\sin", "\\cos\\theta\\,\\hat\\imath + \\sin"),
           ("Uniform circular motion: unit vector", "\\hat a = -\\hat r", "\\hat a = \\hat r")]
    missed = 0
    for key, old, new in MUT:
        cs = copy.deepcopy(cards); c = [c for c in cs if key in c['front']][0]
        assert old in c['back'], (key, old); c['back'] = c['back'].replace(old, new, 1)
        if not run(cs): missed += 1; print('  MUTATION MISSED:', key, old, '->', new)
    print(f"mutation test: {len(MUT) - missed}/{len(MUT)} planted errors caught")
    sys.exit(1 if bad or missed else 0)
