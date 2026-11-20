# Nov 20: Kleppner & Kolenkow chapter 4 (Momentum), written as two new subdecks at the END of the deck
# (new subdecks must come last so the existing deck IDs don't move).
#   20 = sections 4.1-4.6 (systems, center of mass, CM coordinates, conservation, impulse)
#   21 = sections 4.7-4.10 (flow of mass, rockets, momentum flow and flux)
# Every formula has an independent check: a numeric simulation, a brute-force sum / grid integral,
# or a sympy derivation done a different way from the card.
import math, random
import numpy as np
import sympy as sp
from scipy.integrate import quad, dblquad, tplquad

def add(card, z, close):
    S = "20 Momentum, center of mass, impulse (K&K 4.1-4.6)"
    T = "21 Mass flow, rockets, momentum flux (K&K 4.7-4.10)"
    rnd = random.Random(7)
    t, R, L, h, g = sp.symbols('t R L h g', positive=True)
    def ok(cond, msg="check failed"):
        assert cond, msg
        return True

    # ---------------- 4.1-4.2 systems of particles ----------------
    card(S, r"\(\vec F_{jk}\) in a system of particles?", r"The force on particle \(j\) exerted by particle \(k\) (an internal force)",
         r"By the 3rd law \(\vec F_{kj} = -\vec F_{jk}\). So when you add the forces on all the particles, the internal ones cancel in pairs.")
    card(S, r"What decides whether a force is internal or external?", r"Which bodies you chose to include in the system",
         r"The rope between two blocks is internal if both blocks are in the system, external if you take one block alone.")
    def chk_int():
        # two blocks pushed apart by a compressed spring (internal force), no external force
        m1_, m2_, k_, x0_ = 1.3, 0.7, 50.0, 0.1
        F = k_*x0_; dt = 1e-5; v1 = v2 = 0.0; x = x0_
        for _ in range(30000):
            f = k_*max(x, 0.0); v1 -= f/m1_*dt; v2 += f/m2_*dt; x -= (v2 - v1)*dt
        P = m1_*v1 + m2_*v2; K = 0.5*m1_*v1**2 + 0.5*m2_*v2**2
        return ok(abs(P) < 1e-9 and K > 0.1)
    card(S, r"Can internal forces change a system's total momentum? Its total kinetic energy?", r"Momentum: no<br>Kinetic energy: yes",
         r"Internal forces cancel when you add them, but their work does not. An explosion turns chemical energy into kinetic energy.", check=chk_int)
    card(S, r"Total momentum is conserved. Is each body's momentum constant?", r"No, only the sum",
         r"Internal forces move momentum from one body to another; what one gains, the other loses.")

    # ---------------- 4.3 center of mass ----------------
    def rod_check():
        Lv = 2.0; lam = lambda x: 3.0*x + 0.5
        X_int = quad(lambda x: x*lam(x), 0, Lv)[0] / quad(lam, 0, Lv)[0]
        N = 200000; xs = (np.arange(N) + 0.5)*Lv/N; ms = lam(xs)*Lv/N      # many point masses
        return close(X_int, float((ms*xs).sum()/ms.sum()), 1e-8)
    card(S, r"Center of mass of a continuous body?", r"\(\vec R_{cm} = \dfrac{1}{M}\displaystyle\int\vec r\,dm\)",
         r"The sum \(\sum m_j\vec r_j\) becomes an integral when the mass is spread out. \(M = \int dm\) is the total mass.",
         dims=[("r", "r*m/m")], check=rod_check)
    card(S, r"\(dm\) for a thin rod, a thin sheet, a solid?", r"Rod: \(dm = \lambda\,dx\)<br>Sheet: \(dm = \sigma\,dA\)<br>Solid: \(dm = \rho\,dV\)",
         r"\(\lambda\), \(\sigma\), \(\rho\) are the mass per unit length, per unit area and per unit volume.",
         dims=[("m", "lam*x"), ("m", "sig*Ar"), ("m", "rho*Vol")], extra={'lam': (1, -1, 0), 'sig': (1, -2, 0), 'Ar': (0, 2, 0)})
    card(S, r"Uniform body of mass \(M\) (length \(L\), area \(A\) or volume \(V\)): \(\lambda\), \(\sigma\) and \(\rho\)?", r"\(\lambda = \dfrac{M}{L}\), \(\sigma = \dfrac{M}{A}\), \(\rho = \dfrac{M}{V}\)",
         r"Uniform means the same mass in every piece of the same size, so divide the mass by the length, area or volume.",
         dims=[("lam", "m/l"), ("sig", "m/Ar"), ("rho", "m/Vol")], extra={'lam': (1, -1, 0), 'sig': (1, -2, 0), 'Ar': (0, 2, 0)})
    card(S, r"Center-of-mass integral: the key step?", r"Write \(dm\) in terms of one variable (e.g. \(dm = \lambda\,dx\)) with limits that cover the whole body",
         r"Then \(\int\vec r\,dm\) is an ordinary integral. Find \(M = \int dm\) the same way, or from the density.")
    card(S, r"How do you compute the vector \(\vec R_{cm}\) in practice?", r"One component at a time: \(X = \dfrac1M\displaystyle\int x\,dm\), and the same for \(Y\), \(Z\)",
         r"Use symmetry first: often some components are zero without any integral.")
    def chk_sym():
        # uniform half-disk x^2+y^2<R^2, y>0 is symmetric about the y axis -> X = 0
        X = dblquad(lambda y, x: x, -1, 1, lambda x: 0, lambda x: math.sqrt(1 - x*x))[0]
        return close(X, 0.0, 1e-9)
    card(S, r"Symmetry shortcut for the center of mass?", r"If the body AND its density are symmetric about a plane or an axis, the CM lies on it",
         r"Each piece on one side has a mirror piece on the other side, so their contributions across it cancel.", check=chk_sym)
    card(S, r"Must the center of mass be inside the body?", r"No: a ring's CM is at its empty center",
         r"The CM is a mass-weighted average position, not a point of material.")
    def chk_comp():
        # L shape: rod 1 along x from 0..2 (mass 2), rod 2 along y from 0..1 at x=2 (mass 1), uniform lambda=1
        X_parts = (2*1.0 + 1*2.0)/3; Y_parts = (2*0.0 + 1*0.5)/3
        X_int = (quad(lambda x: x, 0, 2)[0] + quad(lambda y: 2.0, 0, 1)[0]) / 3
        Y_int = (0 + quad(lambda y: y, 0, 1)[0]) / 3
        return close(X_parts, X_int) and close(Y_parts, Y_int)
    card(S, r"Center of mass of a body made of several parts?", r"Treat each part as a point mass at its own CM: \(\vec R_{cm} = \dfrac{\sum M_i\vec R_i}{\sum M_i}\)",
         r"\(M_i\), \(\vec R_i\): mass and CM of part \(i\). The integral over the whole body splits into one integral per part.",
         dims=[("r", "m*r/m")], check=chk_comp)
    def chk_hole():
        # uniform disk radius 1 at origin with a hole of radius 1/2 centered at (1/2, 0): grid integral
        N = 3000; xs = (np.arange(N) + 0.5)/N*2 - 1; X, Y = np.meshgrid(xs, xs)
        keep = (X**2 + Y**2 < 1) & ((X - 0.5)**2 + Y**2 > 0.25)
        grid = X[keep].mean()
        M_, m_ = math.pi, math.pi/4
        formula = (M_*0 - m_*0.5)/(M_ - m_)                     # = -1/6
        return close(grid, formula, 2e-3) and close(formula, -1/6)
    card(S, r"Center of mass of a body with a piece cut out?", r"Treat the hole as a NEGATIVE mass: \(\vec R_{cm} = \dfrac{M\vec R_M - m\vec R_m}{M - m}\)",
         r"\(M\), \(\vec R_M\): the full body before cutting; \(m\), \(\vec R_m\): the removed piece. Full body = what's left + the piece, so subtract the piece.",
         dims=[("r", "(m*r - m*r)/(m - m)")], check=chk_hole)
    card(S, r"Non-uniform rod from \(x = 0\) to \(L\), density \(\lambda(x)\): center of mass?", r"\(X = \dfrac{\int_0^L x\,\lambda(x)\,dx}{\int_0^L \lambda(x)\,dx}\)",
         r"The denominator is the mass \(M\). Where \(\lambda\) is larger, \(X\) is pulled toward that end.",
         dims=[("x", "x*lam*x/(lam*x)")], extra={'lam': (1, -1, 0)}, check=rod_check)
    def chk_dA():
        return close(dblquad(lambda r_, th_: r_, 0, 2*math.pi, 0, 1.5)[0], math.pi*1.5**2)
    card(S, r"Area element \(dA\) in polar coordinates (for a 2D center-of-mass integral)?", r"\(dA = r\,dr\,d\theta\)",
         r"A small patch has sides \(dr\) and \(r\,d\theta\) (a piece of arc). Forgetting the \(r\) is a common mistake.",
         dims=[("Ar", "r*r")], extra={'Ar': (0, 2, 0)}, check=chk_dA)
    def chk_arc():
        th_ = sp.Symbol('theta')
        Y = sp.integrate(R*sp.sin(th_)*R, (th_, 0, sp.pi)) / (sp.pi*R)
        z(Y - 2*R/sp.pi)
        pts = np.linspace(0, math.pi, 400001); pts = (pts[1:] + pts[:-1])/2
        return close(float(np.sin(pts).mean()), 2/math.pi, 1e-9)
    card(S, r"Thin wire arc (circle of radius \(R\)): how do you write \(dm\) and the position of the piece?", r"\(dm = \lambda R\,d\theta\), at \((R\cos\theta,\ R\sin\theta)\)",
         r"An arc of angle \(d\theta\) has length \(R\,d\theta\). Then integrate over \(\theta\).",
         dims=[("m", "lam*r*th")], extra={'lam': (1, -1, 0)}, check=chk_arc)
    card(S, r"Uniform thin semicircular wire of radius \(R\): center of mass?", r"On the symmetry axis, \(\dfrac{2R}{\pi}\) from the circle's center",
         r"\(\frac{1}{\pi R}\int_0^\pi R\sin\theta\,R\,d\theta = \frac{2R}{\pi}\). It is outside the wire, in the empty middle.",
         dims=[("r", "r")], check=chk_arc)
    def chk_semidisk():
        Y = sp.integrate(sp.integrate(sp.Symbol('r')*sp.sin(sp.Symbol('th'))*sp.Symbol('r'), (sp.Symbol('r'), 0, R)), (sp.Symbol('th'), 0, sp.pi)) / (sp.pi*R**2/2)
        z(Y - 4*R/(3*sp.pi))
        N = 3000; xs = (np.arange(N) + 0.5)/N*2 - 1; ys = (np.arange(N//2) + 0.5)/(N//2)
        X, Yg = np.meshgrid(xs, ys); keep = X**2 + Yg**2 < 1
        return close(float(Yg[keep].mean()), 4/(3*math.pi), 1e-3)
    card(S, r"Uniform semicircular disk (half a flat disk) of radius \(R\): center of mass?", r"On the symmetry axis, \(\dfrac{4R}{3\pi}\) from the center",
         r"Smaller than the wire's \(\frac{2R}{\pi}\): the disk also has mass near the center.", dims=[("r", "r")], check=chk_semidisk)
    def chk_tri():
        P = [np.array([rnd.uniform(-2, 2), rnd.uniform(-2, 2)]) for _ in range(3)]
        A_, B_, C_ = P
        area = 0.5*abs((B_ - A_)[0]*(C_ - A_)[1] - (B_ - A_)[1]*(C_ - A_)[0])
        # independent: integrate over the triangle with barycentric parametrisation r = A + s(B-A) + u(C-A)
        cx = dblquad(lambda u, s: (A_ + s*(B_ - A_) + u*(C_ - A_))[0], 0, 1, 0, lambda s: 1 - s)[0]*2*area/area
        cy = dblquad(lambda u, s: (A_ + s*(B_ - A_) + u*(C_ - A_))[1], 0, 1, 0, lambda s: 1 - s)[0]*2*area/area
        cen = (A_ + B_ + C_)/3
        two_thirds = A_ + 2/3*((B_ + C_)/2 - A_)
        return close(cx, cen[0]) and close(cy, cen[1]) and np.allclose(two_thirds, cen)
    card(S, r"Uniform flat triangle with corners \(\vec r_1, \vec r_2, \vec r_3\): center of mass?", r"\(\vec R_{cm} = \dfrac{\vec r_1 + \vec r_2 + \vec r_3}{3}\), where the medians meet",
         r"It lies \(\tfrac23\) of the way from each corner to the middle of the opposite side.", dims=[("r", "r")], check=chk_tri)
    def chk_hemi():
        zz = sp.Symbol('z')
        Z = sp.integrate(zz*sp.pi*(R**2 - zz**2), (zz, 0, R)) / sp.integrate(sp.pi*(R**2 - zz**2), (zz, 0, R))
        z(Z - 3*R/8)
        # independent: spherical coordinates, numeric
        num = tplquad(lambda r_, th_, ph_: r_*math.cos(th_)*r_**2*math.sin(th_), 0, 2*math.pi, 0, math.pi/2, 0, 1)[0]
        den = 2*math.pi/3
        return close(num/den, 3/8, 1e-7)
    card(S, r"Uniform solid hemisphere: which slices make the CM integral easy?", r"Thin disks parallel to the flat face: \(dm = \rho\,\pi(R^2 - z^2)\,dz\)",
         r"Every point of a slice has the same height \(z\) above the flat face, so \(\int z\,dm\) is a 1D integral. The slice's radius comes from \(r^2 + z^2 = R^2\).",
         dims=[("m", "rho*r**2*x")], check=chk_hemi)
    card(S, r"Uniform solid hemisphere of radius \(R\): center of mass?", r"On the axis, \(\dfrac{3R}{8}\) from the flat face",
         r"Slices near the flat face are bigger, so the CM sits below \(\frac{R}{2}\).", dims=[("r", "r")], check=chk_hemi)
    def chk_shell():
        th_ = sp.Symbol('th')
        Z = sp.integrate(R*sp.cos(th_)*2*sp.pi*R**2*sp.sin(th_), (th_, 0, sp.pi/2)) / (2*sp.pi*R**2)
        z(Z - R/2)
        v = np.random.default_rng(1).normal(size=(400000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        return close(float(np.abs(v[:, 2]).mean()), 0.5, 5e-3)
    card(S, r"Uniform thin hemispherical shell (a bowl) of radius \(R\): center of mass?", r"On the axis, \(\dfrac{R}{2}\) from the rim's plane",
         r"Higher than the solid hemisphere's \(\frac{3R}{8}\): the shell has no mass near the flat face's center.", dims=[("r", "r")], check=chk_shell)
    def chk_cone():
        zz = sp.Symbol('z')     # z measured from the base; radius shrinks linearly to 0 at the tip
        rad = R*(1 - zz/h)
        Z = sp.integrate(zz*rad**2, (zz, 0, h)) / sp.integrate(rad**2, (zz, 0, h))
        z(Z - h/4)
        rng = np.random.default_rng(2); p = rng.uniform([-1, -1, 0], [1, 1, 1], size=(800000, 3))
        inside = np.hypot(p[:, 0], p[:, 1]) < 1 - p[:, 2]
        return close(float(p[inside, 2].mean()), 0.25, 5e-3)
    card(S, r"Uniform solid cone of height \(h\): center of mass?", r"On the axis, \(\dfrac{h}{4}\) above the base",
         r"Most of the volume is near the wide base. Slice it into disks whose radius shrinks linearly toward the tip.", dims=[("h", "h")], check=chk_cone)

    card(S, r"No external force on a system: how does its center of mass move?", r"In a straight line at constant velocity (it stays put if it starts at rest)",
         r"\(M\ddot{\vec R}_{cm} = \sum\vec F_{\text{ext}} = 0\). The parts can move in any way.")
    def chk_boat():
        mp, Mb, Lr = sp.symbols('m_p M_b L', positive=True); dxb = sp.Symbol('dxb')
        sol = sp.solve(mp*(Lr + dxb) + Mb*dxb, dxb)[0]          # person moves L relative to the boat
        z(sol + mp*Lr/(mp + Mb))
        # independent numeric: simulate walking with internal force only
        mpv, Mbv, Lv = 70.0, 210.0, 3.0; xp, xb, vp, vb = 0.0, 0.0, 0.0, 0.0; dt = 1e-4
        T_ = 2.0
        for i in range(int(T_/dt)):
            tt = i*dt; arel = Lv*2*math.pi/T_**2*math.sin(2*math.pi*tt/T_)   # relative acceleration, starts and ends at rest
            F = arel*mpv*Mbv/(mpv + Mbv)                                      # internal force giving that relative acceleration
            vp += F/mpv*dt; vb -= F/Mbv*dt; xp += vp*dt; xb += vb*dt
        return close(xp - xb, Lv, 1e-3) and close(xb, -mpv*Lv/(mpv + Mbv), 1e-3) and close(mpv*xp + Mbv*xb, 0, 1e-6)
    card(S, r"Person walks along a boat on frictionless water: how do you find how far the boat moves?", r"The CM doesn't move: \(m\,\Delta x_{\text{person}} + M\,\Delta x_{\text{boat}} = 0\)",
         r"\(m\): person, \(M\): boat; both \(\Delta x\) are measured relative to the water, not to the boat. Water friction is ignored, so nothing external acts horizontally.",
         dims=[("m*x", "m*x")], check=chk_boat)
    card(S, r"Person walks a distance \(L\) along the boat. Is the person's displacement relative to the water \(L\)?", r"No: it's \(L + \Delta x_{\text{boat}}\) (with signs)",
         r"\(L\) is measured relative to the boat, which moves the other way. Mixing frames is the classic mistake here.", check=chk_boat)
    def chk_explode():
        g_ = 9.8; v0x, v0y = 6.0, 8.0; m1_, m2_ = 1.0, 3.0
        T_top = v0y/g_; T_fl = 2*T_top; X_orig = v0x*T_fl
        x_top = v0x*T_top
        d = 2.5                                           # horizontal internal impulse at the top: equal and opposite
        v1 = v0x + d/m1_; v2 = v0x - d/m2_                # both keep v_y = 0 at the top -> land together
        x1 = x_top + v1*T_top; x2 = x_top + v2*T_top
        return close((m1_*x1 + m2_*x2)/(m1_ + m2_), X_orig)
    card(S, r"A shell splits in two in midair, and both pieces land at the same time on level ground. Where are they?", r"Their CM lands where the whole shell would have: \(m_1x_1 + m_2x_2 = (m_1 + m_2)X\)",
         r"\(X\): the landing point with no explosion. The split is internal, and until the landing only gravity acts.",
         dims=[("m*x", "m*x")], check=chk_explode)
    card(S, r"A baton is thrown spinning through the air (no air drag): how does its center of mass move?", r"Along a parabola, like a point mass; the rest of the baton spins around it",
         r"The only external force is gravity: \(M\ddot{\vec R}_{cm} = M\vec g\).")

    # ---------------- 4.4 center-of-mass coordinates ----------------
    def rand_sys(n=5):
        ms = [rnd.uniform(0.2, 3) for _ in range(n)]; rs = [np.array([rnd.uniform(-2, 2) for _ in range(3)]) for _ in range(n)]
        vs = [np.array([rnd.uniform(-2, 2) for _ in range(3)]) for _ in range(n)]
        M_ = sum(ms); Rc = sum(m_*r_ for m_, r_ in zip(ms, rs))/M_; Vc = sum(m_*v_ for m_, v_ in zip(ms, vs))/M_
        return ms, rs, vs, M_, Rc, Vc
    card(S, r"Center-of-mass coordinates: \(\vec r_j\,'\)?", r"\(\vec r_j\,' = \vec r_j - \vec R_{cm}\): position of particle \(j\) measured from the CM",
         r"So \(\vec r_j = \vec R_{cm} + \vec r_j\,'\): the motion splits into the CM's motion plus motion around the CM.", dims=[("r", "r - r")])
    def chk_sum0():
        ms, rs, vs, M_, Rc, Vc = rand_sys()
        return ok(np.allclose(sum(m_*(r_ - Rc) for m_, r_ in zip(ms, rs)), 0))
    card(S, r"\(\sum_j m_j\vec r_j\,' = \;?\)", r"\(\vec 0\)", r"\(\sum m_j(\vec r_j - \vec R_{cm}) = M\vec R_{cm} - M\vec R_{cm}\). The CM is at the origin of its own coordinates.", check=chk_sum0)
    def chk_p0():
        ms, rs, vs, M_, Rc, Vc = rand_sys()
        return ok(np.allclose(sum(m_*(v_ - Vc) for m_, v_ in zip(ms, vs)), 0))
    card(S, r"Total momentum measured in the CM frame?", r"Zero: \(\sum_j m_j\vec v_j\,' = 0\)",
         r"Differentiate \(\sum m_j\vec r_j\,' = 0\). That's why collisions look simplest in the CM frame.", check=chk_p0)
    def chk_two():
        r1, r2 = sp.Matrix(sp.symbols('a1 a2 a3')), sp.Matrix(sp.symbols('b1 b2 b3')); m1_, m2_ = sp.symbols('m1 m2', positive=True)
        Rc = (m1_*r1 + m2_*r2)/(m1_ + m2_); rr = r1 - r2
        return z(sp.simplify((r1 - Rc) - m2_/(m1_ + m2_)*rr).norm()) and z(sp.simplify((r2 - Rc) + m1_/(m1_ + m2_)*rr).norm())
    card(S, r"Two bodies, \(\vec r = \vec r_1 - \vec r_2\): their positions \(\vec r_1\,'\), \(\vec r_2\,'\) from the CM?", r"\(\vec r_1\,' = \dfrac{m_2}{m_1 + m_2}\,\vec r\)<br>\(\vec r_2\,' = -\dfrac{m_1}{m_1 + m_2}\,\vec r\)",
         r"They point in opposite directions, and the LIGHTER body is farther from the CM.", dims=[("r", "m*r/(m + m)")], check=chk_two)
    card(S, r"Two bodies orbit each other, no external force: what does each one do?", r"Each moves around their common CM, always on opposite sides of it",
         r"\(m_1\vec r_1\,' = -m_2\vec r_2\,'\) at every moment. A star wobbles around its CM with a planet, which is how some planets are found.", check=chk_two)

    # ---------------- 4.5 conservation of momentum ----------------
    card(S, r"Before writing momentum conservation, what do you decide?", r"The system, and the two moments (before and after) you compare",
         r"Then check that no net external force (or impulse) acts on that system between the two moments, in an inertial frame.")
    card(S, r"Short collision or explosion: which external forces may you ignore?", r"Ordinary-sized ones like gravity. NOT forces from a wall, floor or pivot that takes part in the collision",
         r"Impulse = force \(\times\) time, so an ordinary force over a tiny time gives a tiny impulse. A surface that takes part in the collision pushes (and rubs) very hard during that time.")
    card(S, r"A ball falls toward the Earth. Is momentum conserved for the ball? For ball + Earth?", r"Ball alone: no<br>Ball + Earth: yes",
         r"Gravity is external to the ball but internal to ball + Earth. The Earth gets the opposite momentum, but its huge mass makes its velocity tiny.")
    card(S, r"A gun on a frictionless floor fires a shell upward at an angle. Which momentum component is conserved?", r"Only the horizontal one",
         r"During the firing the floor pushes up hard (a big vertical external impulse); nothing pushes horizontally.")
    def chk_recoil():
        mm, MM, u0, V = sp.symbols('m M v0 V')
        sol = sp.solve(mm*(u0 + V) + MM*V, V)[0]
        return z(sol + mm*u0/(MM + mm)) and ok(sp.simplify(sol - (-mm*u0/MM)) != 0)
    card(S, r"Horizontal recoil: a shell \(m\) leaves at speed \(v_0\) RELATIVE TO the gun \(M\), all at rest at first. The gun's velocity?", r"\(V = -\dfrac{m v_0}{M + m}\)",
         r"The shell's ground velocity is \(v_0 + V\), so \(m(v_0 + V) + MV = 0\). Using \(v_0\) as the ground speed would give the wrong \(-mv_0/M\).",
         dims=[("v", "m*v0/(m + m)")], check=chk_recoil)
    card(S, r"Speeds given RELATIVE to another moving body: what must you do before using momentum conservation?", r"Convert them all to velocities in one inertial frame (e.g. the ground)",
         r"\(\vec P = \sum m_j\vec v_j\) needs every velocity measured in the same inertial frame.")
    def chk_apart():
        m1_, m2_, v1, v2 = sp.symbols('m1 m2 v1 v2')
        s = sp.solve(m1_*v1 + m2_*v2, v2)[0]
        z(sp.simplify(v1/(-s) - m2_/m1_))
        K1, K2 = m1_*v1**2/2, m2_*s**2/2
        return z(sp.simplify(K1/K2 - m2_/m1_))
    card(S, r"Two bodies at rest push apart (no external force): ratio of their speeds?", r"\(\dfrac{v_1}{v_2} = \dfrac{m_2}{m_1}\), in opposite directions",
         r"\(m_1\vec v_1 + m_2\vec v_2 = 0\): equal momenta, so the lighter body moves faster.", check=chk_apart)
    def chk_Kp():
        mm, vv = sp.symbols('m v', positive=True)
        return z(mm*vv**2/2 - (mm*vv)**2/(2*mm))
    card(S, r"Two bodies at rest push apart: which one gets more kinetic energy?", r"The lighter one: \(\dfrac{K_1}{K_2} = \dfrac{m_2}{m_1}\)",
         r"Both get the same \(p\), and \(K = \frac{p^2}{2m}\). A bullet gets far more energy than the gun.", check=chk_apart)

    # ---------------- 4.6 impulse ----------------
    card(S, r"Impulse on a body is the area under which graph?", r"\(F(t)\), between the start and end times",
         r"\(\vec I = \int_{t_1}^{t_2}\vec F\,dt\). For a vector, each component has its own graph and area.", dims=[("p", "F*t")])
    card(S, r"Average force during a collision?", r"\(\vec F_{\text{avg}} = \dfrac{\Delta\vec p}{\Delta t}\)",
         r"It's the constant force that would give the same impulse in the same time.", dims=[("F", "p/t")],
         check=lambda: close(quad(lambda tt: 50*math.sin(math.pi*tt/0.01), 0, 0.01)[0]/0.01, 2*50/math.pi))
    card(S, r"Same change of momentum spread over a longer time: what happens to the force?", r"The average force gets smaller",
         r"\(F_{\text{avg}} = \Delta p/\Delta t\). That's why you bend your knees when you land, and why airbags work.")
    card(S, r"Direction of the impulse (and of the average force) on a body?", r"Along \(\Delta\vec p = \vec p_f - \vec p_i\)",
         r"Not along \(\vec p_i\) or \(\vec p_f\). A ball bouncing off a wall gets an impulse pointing away from the wall.")
    card(S, r"A ball hits a wall head-on at speed \(v\) and bounces back at speed \(v\): \(|\Delta\vec p|\)?", r"\(2mv\) (not 0)",
         r"The velocity goes from \(+v\) to \(-v\): momentum is a vector, so the change is \(-v - (+v)\) times \(m\).", dims=[("p", "m*v")],
         check=lambda: close(abs(1.5*(-2.0) - 1.5*2.0), 2*1.5*2.0))
    card(S, r"A ball sticks to a wall vs bounces back from it: which gives the wall a bigger impulse?", r"Bouncing back (up to twice as much)",
         r"Sticking: \(\Delta p = mv\). Bouncing at the same speed: \(2mv\), because the wall also has to send it back.")
    def chk_angle():
        for _ in range(20):
            th_ = rnd.uniform(0, 1.5); v_ = rnd.uniform(0.5, 3); m_ = rnd.uniform(0.2, 2)
            vin = np.array([v_*math.sin(th_), -v_*math.cos(th_)])      # wall is the x axis, normal = y
            vout = np.array([vin[0], -vin[1]])
            assert abs(np.linalg.norm(m_*(vout - vin)) - 2*m_*v_*math.cos(th_)) < 1e-12
        return True
    card(S, r"A ball hits a smooth wall at angle \(\theta\) from the wall's normal and bounces elastically: \(|\Delta\vec p|\)?", r"\(2mv\cos\theta\), pointing straight out of the wall",
         r"A smooth wall only pushes perpendicular to itself, so only the perpendicular component (\(v\cos\theta\)) reverses.",
         dims=[("p", "m*v*cos(th)")], check=chk_angle)
    def chk_bounce():
        hh, h2, mm, gg = sp.symbols('h h2 m g', positive=True)
        v_dn, v_up = sp.sqrt(2*gg*hh), sp.sqrt(2*gg*h2)
        return z(mm*v_up - mm*(-v_dn) - mm*(v_up + v_dn))
    card(S, r"A ball dropped from height \(h\) bounces back up to \(h'\). How do you get the floor's impulse?", r"\(v = \sqrt{2gh}\) and \(v' = \sqrt{2gh'}\) from energy, then \(I = m(v + v')\), upward",
         r"The velocity reverses, so the speeds add. Gravity's impulse during the short contact is ignored.", dims=[("p", "m*sqrt(g*h)")], check=chk_bounce)
    card(S, r"Impulse of gravity on a body during a time \(t\)?", r"\(m\vec g\,t\)",
         r"A constant force gives \(\int\vec F\,dt = \vec F\,t\). So a projectile's momentum changes only vertically.", dims=[("p", "m*g*t")],
         check=lambda: z(sp.integrate(sp.Symbol('m')*g, (t, 0, sp.Symbol('T'))) - sp.Symbol('m')*g*sp.Symbol('T')))
    card(S, r"Two bodies collide: how do the impulses they give each other compare?", r"Equal in size, opposite in direction",
         r"By the 3rd law the forces are opposite at every instant, and they act for the same time.")
    card(S, r"Force \(\times\) time gives the change of what? Force \(\times\) distance?", r"Force \(\times\) time: momentum (impulse)<br>Force \(\times\) distance: kinetic energy (work)",
         r"For the net force: \(\int\vec F\,dt = \Delta\vec p\) and \(\int\vec F\cdot d\vec r = \Delta K\).", dims=[("F*t", "p"), ("F*x", "E")])
    card(S, r"Do you need the force at every instant to find a collision's impulse?", r"No: the impulse equals \(\Delta\vec p\), from the velocities before and after",
         r"The details of \(F(t)\) during the collision are usually unknown. \(\Delta\vec p\) gives the total anyway.")

    # =====================================================================
    # ---------------- 4.7 momentum and the flow of mass ----------------
    card(T, r"Body gaining or losing mass: why not just write \(\vec F = \dfrac{d}{dt}(M\vec v)\)?", r"Newton's law holds for a FIXED set of particles; mass that arrives or leaves carries momentum too",
         r"\(\frac{d}{dt}(M\vec v)\) ignores the momentum of that mass. Include it in the system instead.")
    card(T, r"Method for any mass-flow problem (sand into a cart, rockets)?", r"System = body + the bit \(\Delta m\). Write \(\vec P(t)\) and \(\vec P(t + \Delta t)\), then \(\vec F_{\text{ext}} = \lim\dfrac{\Delta\vec P}{\Delta t}\)",
         r"Both moments must contain the same particles. Terms like \(\Delta m\,\Delta v\) vanish in the limit.")
    def chk_general():
        Mv, dM, dv, dt_ = sp.symbols('M dM dv dt'); v, urel, F = sp.symbols('v u_rel F')
        # gaining: dm arrives with lab velocity v + u_rel
        gain = (Mv + dM)*(v + dv) - (Mv*v + dM*(v + urel))
        # losing (dM < 0): the piece -dM leaves with lab velocity v + u_rel
        lose = (Mv + dM)*(v + dv) + (-dM)*(v + urel) - Mv*v
        for dP in (gain, lose):
            # first order: F dt = dP  ->  M dv/dt = F + u_rel dM/dt (drop dM*dv)
            first = sp.expand(dP).subs(dM*dv, 0)
            z(first - (Mv*dv - urel*dM))
        return True
    card(T, r"Body of mass \(M(t)\) gaining or losing mass: equation of motion?", r"\(M\dfrac{d\vec v}{dt} = \vec F_{\text{ext}} + \vec u_{\text{rel}}\dfrac{dM}{dt}\)",
         r"\(\vec u_{\text{rel}}\): velocity of the arriving or leaving mass RELATIVE TO the body. \(\frac{dM}{dt} \gt 0\) when gaining mass, \(\lt 0\) when losing.",
         dims=[("m*a", "F + v*mdot")], extra={'mdot': (1, 0, -1)}, check=chk_general)
    def sand_sim():
        # push with F = v*rate; each grain (zero horizontal velocity) sticks: momentum conserved in the merge.
        # If the card is right, the speed stays at v.
        v0_, rate, M_, dt = 2.0, 0.3, 5.0, 1e-5; v_ = v0_; F = v0_*rate
        for _ in range(200000):
            v_ += F/M_*dt
            dm = rate*dt; v_ = M_*v_/(M_ + dm); M_ += dm
        return v_, v0_
    card(T, r"Sand falls straight down into a cart moving at constant speed \(v\): horizontal force needed?", r"\(F = v\dfrac{dM}{dt}\)",
         r"The sand arrives with no horizontal velocity and must be brought up to \(v\). In the general equation \(u_{\text{rel}} = -v\) and \(\dot v = 0\).",
         dims=[("F", "v*mdot")], extra={'mdot': (1, 0, -1)}, check=lambda: close(*sand_sim()))
    def chk_power():
        vv, Md = sp.symbols('v Mdot', positive=True)
        P_in = (vv*Md)*vv; dK = sp.Rational(1, 2)*Md*vv**2          # d/dt (M v^2/2) at constant v
        return z(P_in - 2*dK)
    card(T, r"Cart loaded with sand at constant speed: does the pushing force's power all become kinetic energy?", r"No: only half. The other half becomes heat",
         r"Power \(Fv = v^2\frac{dM}{dt}\), but the kinetic energy grows by \(\tfrac12v^2\frac{dM}{dt}\). Each grain is dragged up to speed by friction, an inelastic process.",
         check=chk_power)
    def leak_sim():
        v_, M_, dt, F = 3.0, 10.0, 1e-3, 0.0
        P = M_*v_
        for _ in range(5000):
            dm = 0.001; P -= dm*v_; M_ -= dm          # each bit leaves with the cart's own velocity
            v_ = P/M_
        return close(v_, 3.0, 1e-12)
    card(T, r"A cart leaks sand through a hole in its floor, no horizontal external force. Does its speed change?", r"No",
         r"The sand leaves with the cart's own velocity, so \(\vec u_{\text{rel}} = 0\) and \(M\dot{\vec v} = 0\).", check=leak_sim)

    # ---------------- 4.8 rockets ----------------
    def rocket_sim(g_=0.0):
        # many small discrete ejections: each piece leaves at speed u backward RELATIVE TO the rocket
        u, M0, Mf, rate = 2.0, 10.0, 3.0, 1.0
        N = 200000; dm = (M0 - Mf)/N; dt = dm/rate; M_, v = M0, 0.0
        for _ in range(N):
            v += -g_*dt
            # momentum conservation in the frame moving with the rocket: (M-dm) dv = dm*u
            v += dm*u/(M_ - dm); M_ -= dm
        return v, u, M0, Mf, (M0 - Mf)/rate
    def chk_tsi():
        v, u, M0, Mf, T_ = rocket_sim()
        return close(v, u*math.log(M0/Mf), 1e-4)
    card(T, r"Rocket equation (exhaust speed \(u\) relative to the rocket, no external force)?", r"\(M\dfrac{dv}{dt} = -u\dfrac{dM}{dt}\)",
         r"The exhaust leaves backward, \(u_{\text{rel}} = -u\). Since \(\frac{dM}{dt} \lt 0\), the right side is positive: the rocket speeds up.",
         dims=[("m*a", "v*mdot")], extra={'mdot': (1, 0, -1)}, check=chk_tsi)
    card(T, r"Thrust of a rocket?", r"\(u\left|\dfrac{dM}{dt}\right|\), forward",
         r"Each second the exhaust carries away momentum \(u|\dot M|\) backward (relative to the rocket); the rocket gets the same forward.",
         dims=[("F", "v*mdot")], extra={'mdot': (1, 0, -1)}, check=chk_tsi)
    card(T, r"Rocket in free space: speed gained burning from mass \(M_0\) to \(M_f\)?", r"\(v_f - v_0 = u\ln\dfrac{M_0}{M_f}\)",
         r"Separate variables: \(dv = -u\frac{dM}{M}\), integrate from \(M_0\) to \(M_f\). It doesn't depend on how fast the fuel burns.",
         dims=[("v", "v0*log(m/m)")], check=chk_tsi)
    def chk_grav():
        g_ = 0.098                                   # thrust u*rate = 2 exceeds the weight M*g at all times
        v, u, M0, Mf, T_ = rocket_sim(g_)
        return close(v, u*math.log(M0/Mf) - g_*T_, 1e-4)
    card(T, r"Rocket rising straight up in uniform gravity, starting from rest: \(v(t)\)?", r"\(v = u\ln\dfrac{M_0}{M(t)} - gt\)",
         r"Gravity adds \(-Mg\): \(M\dot v = -u\dot M - Mg\). It only lifts off if the thrust \(u|\dot M|\) exceeds the weight.",
         dims=[("v", "v0*log(m/m) - g*t")], check=chk_grav)
    card(T, r"Can a rocket go faster than its own exhaust speed \(u\)?", r"Yes, once \(\dfrac{M_0}{M_f} \gt e \approx 2.7\)",
         r"Then \(\ln\frac{M_0}{M_f} \gt 1\). \(u\) is measured relative to the rocket, which keeps moving faster.",
         check=lambda: ok(math.log(2.8) > 1 > math.log(2.7)))
    card(T, r"Rocket problems: is the exhaust speed \(u\) relative to the ground?", r"No, relative to the rocket. The exhaust's ground velocity is \(v - u\) (forward positive)",
         r"Using \(u\) as a ground velocity is the most common mistake. The equation needs the velocity relative to the rocket.")

    # ---------------- 4.9-4.10 momentum flow and flux ----------------
    def chk_stream():
        # balls of mass m every 1/n seconds hit a wall; compare time-averaged force with rate*dv
        m_, n_, v_ = 0.05, 40.0, 3.0
        for e in (0.0, 1.0):                         # stick (e=0) or bounce back elastically (e=1)
            dv = v_ + e*v_
            total_impulse = sum(m_*dv for _ in range(400))
            assert abs(total_impulse/(400/n_) - n_*m_*dv) < 1e-9
        return True
    card(T, r"A steady stream hits a surface: force on the surface?", r"(Mass per second) \(\times\) (change in velocity of each bit): \(F = \dfrac{dm}{dt}\,|\Delta\vec v|\)",
         r"Each second the surface takes that much momentum out of the stream. By the 3rd law it feels that force.",
         dims=[("F", "mdot*v")], extra={'mdot': (1, 0, -1)}, check=chk_stream)
    card(T, r"A stream (mass per second \(\dfrac{dm}{dt}\), speed \(v\)) hits a wall head-on. Force if it stops? If it bounces straight back at \(v\)?", r"Stops: \(\dfrac{dm}{dt}\,v\)<br>Bounces back: \(2\dfrac{dm}{dt}\,v\)",
         r"Bouncing reverses the velocity, so each bit's \(\Delta v\) is \(2v\) instead of \(v\).", dims=[("F", "mdot*v")], extra={'mdot': (1, 0, -1)}, check=chk_stream)
    card(T, r"Balls of mass \(m\) hit a wall, \(n\) per second, at speed \(v\), each bouncing straight back at \(v\): average force?", r"\(F_{\text{avg}} = 2nmv\)",
         r"Each ball gives the wall an impulse \(2mv\), and there are \(n\) of them per second. This is how a gas presses on its container.",
         dims=[("F", "n*m*v")], extra={'n': (0, 0, -1)}, check=chk_stream)
    def chk_jet():
        rho_, A_, v_, T_ = 1000.0, 2e-4, 5.0, 3.0
        vol = A_*(v_*T_)                              # cylinder of length v*T passes in time T
        return close(rho_*vol/T_, rho_*A_*v_) and close(rho_*vol/T_*v_, rho_*A_*v_**2)
    card(T, r"Jet of fluid (density \(\rho\), cross-section area \(A\), speed \(v\)): mass per second?", r"\(\dfrac{dm}{dt} = \rho A v\)",
         r"In a time \(dt\) a cylinder of length \(v\,dt\), volume \(Av\,dt\), passes any point.", dims=[("mdot", "rho*Ar*v")], extra={'mdot': (1, 0, -1), 'Ar': (0, 2, 0)}, check=chk_jet)
    card(T, r"Same jet stopped head-on by a wall (no bounce): force on the wall?", r"\(F = \rho A v^2\)",
         r"\(\frac{dm}{dt}\,v\) with \(\frac{dm}{dt} = \rho Av\). Double the speed and the force is 4 times bigger.", dims=[("F", "rho*Ar*v**2")], extra={'Ar': (0, 2, 0)}, check=chk_jet)
    card(T, r"Momentum flux of a stream (density \(\rho\), speed \(v\))?", r"\(J = \rho v^2\): momentum carried per unit area per unit time",
         r"\(\rho v\) is the mass crossing each m² per second, and each kg carries momentum \(v\).", dims=[("J", "rho*v**2")], extra={'J': (1, -1, -2)}, check=chk_jet)
    card(T, r"Units of momentum flux?", r"\(\mathrm{N/m^2}\), the same as pressure", r"Momentum per time is force, so momentum per area per time is force per area.",
         dims=[("J", "F/Ar")], extra={'J': (1, -1, -2), 'Ar': (0, 2, 0)})
    card(T, r"Stream with momentum flux \(J\) hits an area \(A\) head-on: force if absorbed? if reflected straight back?", r"Absorbed: \(JA\)<br>Reflected: \(2JA\)",
         r"Reflecting reverses the momentum, so twice as much is transferred.", dims=[("F", "J*Ar")], extra={'J': (1, -1, -2), 'Ar': (0, 2, 0)}, check=chk_stream)
    card(T, r"Why does a fire hose push back on the person holding it?", r"The nozzle speeds the water up, so it pushes the water forward; the water pushes back",
         r"The force is (mass per second) \(\times\) (gain in speed). By the 3rd law it acts backward on the nozzle.")
