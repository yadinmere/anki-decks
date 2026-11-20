# Nov 20: checks the K&K ch.4 formulas exactly as SHOWN on the cards (the Back's LaTeX is parsed),
# against expected expressions written separately here, then plants errors to prove the check catches them.
import re, sys, random
import sympy as sp
from sympy.parsing.latex import parse_latex
sys.path.insert(0, '.')
from cards import cards

S = sp.Symbol
SUBS = [  # LaTeX pieces -> plain symbols (applied before parsing)
    (r'\ddot r', ' Q_{2} '), (r'\dot r', ' Q_{1} '), (r'\ddot\theta', ' H_{2} '), (r'\dot\theta', ' H_{1} '),
    (r"\vec a\,'", ' B_{p} '), (r'F_{\text{ext}}', 'F'), (r'g_{\text{eff}}', 'G_{e}'), (r'U_{\text{eff}}', 'V_{e}'),
    (r'v_{\text{rot}}', 'v_{r}'), (r'a_{\text{rot}}', 'a_{r}'), (r'v_{\text{in}}', 'v_{i}'), (r'a_{\text{in}}', 'a_{i}'),
    (r'\dfrac{dA}{dt}', 'A_{d}'), (r'r_{\min}', 'r_{n}'), (r'r_{\max}', 'r_{x}'), (r'v_{\min}', 'v_{n}'), (r'v_{\max}', 'v_{x}'),
    (r'r_\perp', 'r_{p}'), (r'S\,(v', r'S \cdot (v'), (r'\ddot{\vec r}', ' R_{2} '), (r'\times', ' '),
    (r'T_{\text{big}}', 'T_{b}'), (r'T_{\text{small}}', 'T_{s}'), (r'g(h)', 'g_{h}'), (r'\approx', '='), (r'\hat r', 'U_{r}'),
    (r'\dfrac{d\vec v}{dt}', 'a'), (r'\dfrac{dv}{dt}', 'a'), (r'\dfrac{dM}{dt}', 'D'), (r'\dfrac{dm}{dt}', 'D'),
    (r'\vec u_{\text{rel}}', 'u'), (r'\vec F_{\text{ext}}', 'F'), (r'F_{\text{avg}}', 'F'),
    (r'\Delta x_{\text{person}}', 'P'), (r'\Delta x_{\text{boat}}', 'B'), (r'M(t)', 'W'),
    (r'\vec R_{cm}', 'C'), (r'\vec R_M', 'Y'), (r'\vec R_m', 'Z'), (r'\vec r_1', 'p'), (r'\vec r_2', 'q'), (r'\vec r_3', 's'),
    (r'\vec r', 'r'), (r"v'", 'w'), (r'\left', ''), (r'\right', ''), (r'\dfrac', r'\frac'), (r'\tfrac', r'\frac'),
    (r'\,', ' '), (r'\ ', ' '), (r'\displaystyle', ''), (r'\vec', ''),
]
def prep(tex):
    for a, b in SUBS: tex = tex.replace(a, b)
    return tex
from sympy.core.function import AppliedUndef
def side(expr_tex):
    e = parse_latex(prep(expr_tex))
    # "m(v + w)" and "\pi(R^2 - z^2)" parse as function calls: they are products here
    e = e.replace(lambda x: isinstance(x, AppliedUndef) and len(x.args) == 1, lambda x: sp.Symbol(x.func.__name__)*x.args[0])
    return e.subs({sp.Symbol('pi'): sp.pi, sp.Symbol('e'): sp.E})
def lhs_minus_rhs(seg):
    l, r = seg.split('=', 1) if seg.count('=') == 1 else (None, seg)
    return (side(l) - side(r)) if l is not None else side(r)

m, M, v, g, h, t, R, u, D, F, a = map(S, 'm M v g h t R u D F a'.split())
m1, m2, v1, v2, v0, K1, K2 = S('m_{1}'), S('m_{2}'), S('v_{1}'), S('v_{2}'), S('v_{0}'), S('K_{1}'), S('K_{2}')
M0, Mf, vf, W = S('M_{0}'), S('M_{f}'), S('v_{f}'), S('W')
x1, x2, X, P, B, C, Y, Z = map(S, ['x_{1}', 'x_{2}', 'X', 'P', 'B', 'C', 'Y', 'Z'])
rho, A, J, n, w, z, r, p, q, s_, th, V = S('rho'), S('A'), S('J'), S('n'), S('w'), S('z'), S('r'), S('p'), S('q'), S('s'), S('theta'), S('V')
lam, sig, L, Vol = S('lambda'), S('sigma'), S('L'), S('V')

# (front start, segment index in the Back, expected value of LHS - RHS, or of the whole segment if it has no '=')
CASES = [
 ("Horizontal recoil", 0, V + m*v0/(M + m)),
 ("Two bodies, \\(\\vec r = ", 0, m2/(m1 + m2)*r),             # RHS only (the primed LHS is not parsed)
 ("Two bodies, \\(\\vec r = ", 1, -m1/(m1 + m2)*r),
 ("Center of mass of a body with a piece cut out", 0, C - (M*Y - m*Z)/(M - m)),
 ("Two bodies at rest push apart (no external force)", 0, v1/v2 - m2/m1),
 ("Two bodies at rest push apart: which one", 0, K1/K2 - m2/m1),
 ("A ball hits a smooth wall at angle", 0, 2*m*v*sp.cos(th)),
 ("A ball dropped from height", 0, v - sp.sqrt(2*g*h)),
 ("A ball dropped from height", 1, w - sp.sqrt(2*g*S("h'"))),
 ("A ball dropped from height", 2, S('I') - m*(v + w)),
 ("Impulse of gravity", 0, m*S('g')*t),
 ("A ball hits a wall head-on", 0, 2*m*v),
 ("Uniform thin semicircular wire", 0, 2*R/sp.pi),
 ("Uniform semicircular disk", 0, 4*R/(3*sp.pi)),
 ("Uniform solid hemisphere of radius", 0, 3*R/8),
 ("Uniform thin hemispherical shell", 0, R/2),
 ("Uniform solid cone", 0, h/4),
 ("Uniform flat triangle", 0, C - (p + q + s_)/3),
 ("Uniform solid hemisphere: which slices", 0, S('dm') - rho*sp.pi*(R**2 - z**2)*S('dz')),
 ("Area element \\(dA\\)", 0, S('dA') - r*S('dr')*S('dtheta')),
 ("Uniform body of mass", 0, lam - M/L),
 ("Uniform body of mass", 1, sig - M/A),
 ("Uniform body of mass", 2, rho - M/Vol),
 ("Person walks along a boat", 0, m*P + M*B),
 ("A shell splits in two", 0, m1*x1 + m2*x2 - (m1 + m2)*X),
 ("Body of mass \\(M(t)\\)", 0, M*a - F - u*D),
 ("Sand falls straight down", 0, F - v*D),
 ("Rocket equation", 0, M*a + u*D),
 ("Thrust of a rocket", 0, u*sp.Abs(D)),
 ("Rocket in free space", 0, vf - v0 - u*sp.log(M0/Mf)),
 ("Rocket rising straight up", 0, v - (u*sp.log(M0/W) - g*t)),
 ("A stream (mass per second", 0, D*v),
 ("A stream (mass per second", 1, 2*D*v),
 ("Balls of mass \\(m\\) hit a wall", 0, F - 2*n*m*v),
 ("Jet of fluid", 0, D - rho*A*v),
 ("Same jet stopped", 0, F - rho*A*v**2),
 ("Momentum flux of a stream", 0, J - rho*v**2),
 ("Stream with momentum flux", 0, J*A),
 ("Stream with momentum flux", 1, 2*J*A),
]
S2 = lambda n: S(n)
CASES += [
 ("Newton's 2nd law in polar coordinates", 0, S('F_{r}') - m*(S('Q_{2}') - r*S('H_{1}')**2)),
 ("Newton's 2nd law in polar coordinates", 1, S('F_{theta}') - m*(r*S('H_{2}') + 2*S('Q_{1}')*S('H_{1}'))),
 ("Bead on a frictionless straight rod", 0, S('Q_{2}') - S('omega')**2*r),
 ("Bead on a frictionless straight rod", 1, S('N') - 2*m*S('omega')*S('Q_{1}')),
 ("Rope wrapped around a fixed post", 0, S('T_{b}')/S('T_{s}') - sp.exp(S('mu')*th)),
 ("Uniform rope (mass", 0, S('T') - M*g*S('y')/L),
 ("Newton's law of gravitation", 0, S('F') + S('G')*m1*m2/r**2*S('U_{r}')),
 ("Surface gravity", 0, g - S('G')*M/R**2),
 ("Inside a uniform solid sphere", 0, F - S('G')*M*m*r/R**3),
 ("Gravity at a small height", 0, S('g_{h}') - g*(1 - 2*h/R)),
 ("Quadratic drag", 0, S('v_{t}') - sp.sqrt(m*g/S('C'))),
 ("Gravitational potential energy of \\(m\\)", 0, S('U') + S('G')*M*m/r),
 ("How do you find the escape speed", 0, m*v**2/2 - S('G')*M*m/R),
 ("How do you find the escape speed", 1, v - sp.sqrt(2*S('G')*M/R)),
 ("Atwood machine whose pulley", 0, (S('T_{1}') - S('T_{2}'))*R - S('I')*S('alpha')),
 ("Atwood machine whose pulley", 1, S('alpha') - a/R),
 ("Power delivered by a torque", 0, S('P') - S('tau')*S('omega')),
 ("Physical pendulum", 0, S('omega') - sp.sqrt(M*g*S('l')/S('I'))),
 ("Two equal masses \\(m\\) between two walls", 0, S('omega') - sp.sqrt(S('k')/m)),
 ("Two equal masses \\(m\\) between two walls", 1, S('omega') - sp.sqrt(3*S('k')/m)),
 ("Quality factor", 0, S('Q') - S('omega_{0}')*m/S('b')),
 ("Relativistic Doppler", 0, S('f') - S('f_{0}')*sp.sqrt((1 + S('beta'))/(1 - S('beta')))),
]
RHS_ONLY = {"Two bodies, \\(\\vec r = ", "Uniform thin semicircular wire", "Uniform semicircular disk", "Uniform solid hemisphere of radius",
            "Uniform thin hemispherical shell", "Uniform solid cone"}

S3 = S
Om, gam, mu_ = S('Omega'), S('gamma'), S('mu')
CASES += [   # Nov 20 (i): tutorial gaps, K&K ch. 9 and ch. 10
 ("Wind at speed", 0, F - rho*S('S')*(v - S('v_{s}'))**2),
 ("Rocket losing mass at the rate", 0, M*a - F - gam*u),
 ("Rocket at rest on a rough slope", 0, gam*u - M*g*(sp.sin(th) + S('mu_{s}')*sp.cos(th))),
 ("Body sliding on the outside of a smooth sphere", 1, m*g*sp.cos(th) - S('N') - m*v**2/R),
 ("Frame accelerating at", 0, m*S('B_{p}') - F + m*A),
 ("Effective gravity in a frame", 0, S('G_{e}') - g + A),
 ("Pendulum of length \\(L\\) in a car", 0, S('T') - 2*sp.pi*sp.sqrt(L/S('G_{e}'))),
 ("Pendulum of length \\(L\\) in a car", 1, S('G_{e}') - sp.sqrt(g**2 + A**2)),
 ("Velocity of a body: inertial frame", 0, S('v_{i}') - S('v_{r}') - Om*r),
 ("Acceleration: inertial frame", 0, S('a_{i}') - S('a_{r}') - 2*Om*S('v_{r}')),
 ("Acceleration: inertial frame", 1, Om*Om*r),
 ("Newton's 2nd law in a frame rotating", 0, m*S('a_{r}') - F + 2*m*Om*S('v_{r}')),
 ("Newton's 2nd law in a frame rotating", 1, -m*Om*Om*r),
 ("Centrifugal force in a frame", 0, -m*Om*Om*r),
 ("Centrifugal force in a frame", 1, m*Om**2*S('r_{p}')),
 ("Coriolis force: formula", 0, -2*m*Om*S('v_{r}')),
 ("A body at rest in an inertial frame", 0, m*Om**2*r),
 ("A body at rest in an inertial frame", 1, 2*m*Om**2*r),
 ("A body at rest in an inertial frame", 2, m*Om**2*r),
 ("Water in a bucket", 0, z - Om**2*r**2/(2*g)),
 ("Rotating Earth: how does", 0, Om**2*R),
 ("Foucault pendulum", 0, Om*sp.sin(S('lambda'))),
 ("Two bodies that interact only", 0, r - (p - q)),
 ("Two bodies that interact only", 1, mu_*S('R_{2}') - F),
 ("Two bodies that interact only", 2, mu_ - m1*m2/(m1 + m2)),
 ("Energy of a central-force orbit", 0, S('E') - (mu_*S('Q_{1}')**2/2 + L**2/(2*mu_*r**2) + S('U')*r)),
 ("Effective potential", 0, S('V_{e}') - (S('U')*r + L**2/(2*mu_*r**2))),
 ("Speed of a circular orbit", 0, v - sp.sqrt(S('G')*M/r)),
 ("Circular orbit under gravity", 0, S('K') - S('G')*M*m/(2*r)),
 ("Circular orbit under gravity", 1, S('U') + S('G')*M*m/r),
 ("Circular orbit under gravity", 2, S('E') + S('G')*M*m/(2*r)),
 ("Kepler orbit (", 0, r - S('r_{0}')/(1 + S('epsilon')*sp.cos(th))),
 ("Kepler orbit (", 1, S('r_{0}') - L**2/(mu_*S('k'))),
 ("Kepler orbit: eccentricity", 0, S('epsilon') - sp.sqrt(1 + 2*S('E')*L**2/(mu_*S('k')**2))),
 ("Kepler's second law", 0, S('A_{d}') - L/(2*mu_)),
 ("Kepler's third law", 0, S('T')**2 - 4*sp.pi**2*a**3/(S('G')*(M + m))),
 ("Energy of an elliptical orbit", 0, S('E') + S('G')*M*m/(2*a)),
 ("Ellipse with nearest and farthest", 0, a - (S('r_{n}') + S('r_{x}'))/2),
 ("Orbit: how do the speeds", 0, S('r_{n}')*S('v_{x}') - S('r_{x}')*S('v_{n}')),
]
RHS_ONLY |= set()

def find(prefix):
    hits = [c for c in cards if c['front'].startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]
def value(prefix, seg):
    seg = seg.replace(r'\approx', '=').replace(r'\gt', '=')
    if prefix in RHS_ONLY or ('=' not in seg):
        return side(seg.split('=', 1)[-1])
    return lhs_minus_rhs(seg)
def same(e1, e2, rng):
    if e1.free_symbols != e2.free_symbols: return False
    syms = sorted(e1.free_symbols | e2.free_symbols, key=str)
    for _ in range(25):
        vals = {s: rng.uniform(0.3, 2.0) for s in syms}
        a_, b_ = complex(e1.subs(vals).evalf()), complex(e2.subs(vals).evalf())
        if abs(a_ - b_) > 1e-9*max(1, abs(b_)): return False
    return True

rng = random.Random(5); bad = []
for prefix, i, exp in CASES:
    segs = re.findall(r'\\\((.*?)\\\)', find(prefix)['back'])
    got = value(prefix, segs[i])
    if not same(got, exp, rng): bad.append(f"{prefix} [{i}]: shown {segs[i]!r} -> {got} vs expected {exp}")
print(f"shown-formula check: {len(CASES)} formulas, {len(bad)} mismatches")
for b in bad: print("  -", b)

# planted errors: each mutation of a shown formula must be caught (unless it doesn't change the math)
MUT = [(r'm_2', r'm_1'), (r'm_1', r'm_2'), ('+', '-'), ('-', '+'), ('2', '3'), ('3', '5'), ('8', '4'), ('4', '2'),
       (r'\pi', '2'), (r'^2', '^3'), (r'\ln', r'\log_{2}'), ('v', 'u'), ('M', 'm')]
caught = missed = 0; missed_list = []
for prefix, i, exp in CASES:
    seg = re.findall(r'\\\((.*?)\\\)', find(prefix)['back'])[i]
    for a_, b_ in MUT:
        if a_ not in seg: continue
        mut = seg.replace(a_, b_, 1)
        try: got = value(prefix, mut)
        except Exception: caught += 1; continue
        if same(got, exp, rng): missed += 1; missed_list.append((prefix, seg, mut))
        else: caught += 1
print(f"planted errors: {caught} caught, {missed} not caught")
for x in missed_list: print("   not caught:", x)
sys.exit(1 if bad else 0)
