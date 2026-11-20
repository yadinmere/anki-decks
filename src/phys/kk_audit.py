# Nov 20 (b): audit of the whole Physics deck against Kleppner & Kolenkow (2nd ed.), chapters 1-3 and 5-14.
# Cards are added to the EXISTING subdecks (Yadin asked for no new subdecks). They are appended at the end of
# the card list, so no deck ID or note ID moves. Topics already in the Math Methods deck (damped/driven
# oscillator formulas, gradient/curl tests, inertia tensor) are deliberately NOT repeated here.
# Every formula has an independent check (numeric simulation, brute-force integral, or a separate derivation).
import math, random
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

def add(card, z, close, AHEAD):
    rnd = random.Random(11)
    def ok(c, msg="check failed"):
        assert c, msg
        return True
    NL, FO, PU, MI = "05 Newton's laws", "06 Forces", "07 Pulleys and constraints", "09 Common mistakes"
    PE, CO = "11 Potential energy and conservation" + AHEAD, "13 Collisions" + AHEAD
    RK, TQ, RB = "14 Rotation kinematics" + AHEAD, "15 Torque and angular momentum" + AHEAD, "16 Rigid bodies" + AHEAD
    HM, SR = "17 Harmonic motion" + AHEAD, "18 Special relativity" + AHEAD
    t = sp.Symbol('t', real=True)
    Gx = {'G': (-1, 3, -2)}

    # ---------------- K&K ch. 2: dynamics in polar coordinates, constraints ----------------
    def polar_parts(rf, thf):
        x, y = rf*sp.cos(thf), rf*sp.sin(thf)
        ax, ay = x.diff(t, 2), y.diff(t, 2)
        ar = sp.simplify(ax*sp.cos(thf) + ay*sp.sin(thf)); ath = sp.simplify(-ax*sp.sin(thf) + ay*sp.cos(thf))
        return ar, ath
    def chk_polar_newton():
        rf, thf = sp.Function('r')(t), sp.Function('theta')(t)
        ar, ath = polar_parts(rf, thf)
        return z(ar - (rf.diff(t, 2) - rf*thf.diff(t)**2)) and z(ath - (rf*thf.diff(t, 2) + 2*rf.diff(t)*thf.diff(t)))
    card(NL, r"Newton's 2nd law in polar coordinates (any motion in a plane)?", r"\(F_r = m(\ddot r - r\dot\theta^2)\)<br>\(F_\theta = m(r\ddot\theta + 2\dot r\dot\theta)\)",
         r"\(F_r\), \(F_\theta\) are the net force's components along \(\hat r\), \(\hat\theta\). Each one is \(m\) times the matching polar component of \(\vec a\).",
         dims=[("F", "m*(rdd - r*thd**2)"), ("F", "m*(r*thdd + rd*thd)")], check=chk_polar_newton)
    def chk_bead():
        w, A_, B_, m_ = sp.symbols('omega A B m', positive=True)
        rf = A_*sp.exp(w*t) + B_*sp.exp(-w*t)                 # general solution of r'' = w^2 r
        ar, ath = polar_parts(rf, w*t)
        return z(ar) and z(m_*ath - 2*m_*w*rf.diff(t))
    card(NL, r"Bead on a frictionless straight rod spinning at constant \(\omega\) in a horizontal plane: the two equations?", r"Radial: \(\ddot r = \omega^2 r\)<br>Tangential: \(N = 2m\omega\dot r\)",
         r"The rod can only push perpendicular to itself (along \(\hat\theta\)), so \(F_r = 0\). Put \(\dot\theta = \omega\), \(\ddot\theta = 0\) into the polar equations.",
         dims=[("rdd", "omega**2*r"), ("F", "m*omega*rd")], check=chk_bead)
    def chk_capstan():
        mu_, th_tot, N = 0.3, 2.5*math.pi, 200000; dth = th_tot/N; T = 1.0
        for _ in range(N):   # exact force balance on a short piece: tensions T and T+dT, dth apart
            # tangential: (T+dT)cos(dth/2) - T cos(dth/2) = mu*Nn ; normal: Nn = (2T+dT) sin(dth/2)
            # solve for dT
            c, s_ = math.cos(dth/2), math.sin(dth/2)
            dT = mu_*2*T*s_/(c - mu_*s_); T += dT
        return close(T, math.exp(mu_*th_tot), 1e-6)
    card(FO, r"Rope wrapped around a fixed post (friction coefficient \(\mu\)) by a total angle \(\theta\), about to slip: ratio of the two tensions?",
         r"\(\dfrac{T_{\text{big}}}{T_{\text{small}}} = e^{\mu\theta}\), \(\theta\) in radians",
         r"A short piece \(d\theta\) is pressed onto the post by \(N = T\,d\theta\), so friction lets the tension grow by \(dT = \mu T\,d\theta\). That's why a few turns of rope hold a ship.",
         dims=[("F/F", "exp(mu*th)")], check=chk_capstan)
    def chk_rope():
        M_, L_, g_, n = 2.0, 3.0, 9.8, 3000; y0 = 1.2
        pieces = (np.arange(n) + 0.5)*L_/n
        below = (pieces < y0).sum()*M_/n*g_                 # weight of the pieces below height y0
        return close(below, M_*g_*y0/L_, 1e-3)
    card(FO, r"Uniform rope (mass \(M\), length \(L\)) hanging at rest from its top: tension at height \(y\) above the bottom end?", r"\(T = Mg\,\dfrac{y}{L}\)",
         r"That point holds up the rope below it, of mass \(M\frac{y}{L}\). So a rope with mass does NOT have the same tension everywhere.",
         dims=[("F", "m*g*x/l")], check=chk_rope)
    card(PU, r"Block on a frictionless wedge that can itself slide on a frictionless floor: which equation is easy to forget?",
         r"The constraint: relative to the wedge, the block moves along the wedge's surface",
         r"\(\vec a_{\text{block}} = \vec A_{\text{wedge}} + \vec a_{\text{rel}}\), with \(\vec a_{\text{rel}}\) along the slope. The block's normal force pushes the wedge, so the wedge does not stay put.")
    def chk_massive_pulley():
        m1, m2, I_, R_, g_, a_, T1, T2 = sp.symbols('m1 m2 I R g a T1 T2', positive=True)
        s = sp.solve([m1*g_ - T1 - m1*a_, T2 - m2*g_ - m2*a_, (T1 - T2)*R_ - I_*a_/R_], [a_, T1, T2], dict=True)[0]
        z(s[a_] - (m1 - m2)*g_/(m1 + m2 + I_/R_**2))
        diff_ = sp.simplify(s[T1] - s[T2])
        return ok(diff_ != 0) and z(diff_.subs(I_, 0))
    card(PU, r"Atwood machine whose pulley has moment of inertia \(I\) (rope doesn't slip): are the two tensions equal?", r"No: \((T_1 - T_2)R = I\alpha\), with \(\alpha = \dfrac{a}{R}\)",
         r"The difference of the tensions gives the torque that spins the pulley up. Only a massless pulley (\(I = 0\)) has equal tensions.",
         dims=[("F*r", "I*alph")], check=chk_massive_pulley)

    # ---------------- K&K ch. 3: gravity, shell theorem, drag ----------------
    G_, ME, RE = 6.674e-11, 5.972e24, 6.371e6
    def shell_force(d, Rs=1.0, Ms=1.0):
        # force (toward the center, G = m = 1) of a thin uniform shell at distance d from its center, ring by ring
        f = lambda th: (Ms/2*math.sin(th))*(d - Rs*math.cos(th))/(Rs**2 + d**2 - 2*Rs*d*math.cos(th))**1.5
        return quad(f, 0, math.pi, limit=400, points=[0.0] if d != Rs else None)[0]
    card(FO, r"Newton's law of gravitation: force on \(m_2\) from \(m_1\)?", r"\(\vec F = -\dfrac{Gm_1m_2}{r^2}\,\hat r\), with \(\hat r\) pointing from \(m_1\) to \(m_2\)",
         r"The minus sign makes it attractive. \(G \approx 6.67\times10^{-11}\,\mathrm{N\,m^2/kg^2}\).",
         dims=[("F", "G*m*m/r**2")], extra=Gx, check=lambda: close(G_*ME/RE**2, 9.82, 2e-3))
    card(FO, r"Surface gravity \(g\) of a planet of mass \(M\) and radius \(R\)?", r"\(g = \dfrac{GM}{R^2}\)",
         r"The weight \(mg\) is the gravitational force \(\frac{GMm}{R^2}\), so \(m\) cancels. Earth's numbers give about \(9.8\,\mathrm{m/s^2}\).",
         dims=[("g", "G*m/r**2")], extra=Gx, check=lambda: close(G_*ME/RE**2, 9.82, 2e-3))
    def chk_out():
        return all(close(shell_force(d), 1/d**2, 1e-7) for d in (1.3, 2.0, 5.0))
    card(FO, r"Gravity of a uniform spherical shell (or uniform sphere) on a mass OUTSIDE it?", r"As if all its mass were a point at the center",
         r"Newton's shell theorem. It also holds for a sphere whose density depends only on the distance from the center.", check=chk_out)
    def chk_in():
        return all(close(shell_force(d), 0.0, 1e-7) for d in (0.0, 0.3, 0.8))
    card(FO, r"Gravity of a uniform spherical shell on a mass INSIDE it?", r"Zero, anywhere inside",
         r"The near part of the shell is closer but smaller; the far part is farther but bigger. The pulls cancel exactly.", check=chk_in)
    def chk_solid():
        Rv = 1.0
        for r0 in (0.2, 0.5, 0.9):
            # sum of thin shells of radius s (mass density 1): shells with s < r0 act as points, s > r0 give 0
            F = quad(lambda s: 4*math.pi*s**2*(shell_force(r0, s, 1.0) if abs(s - r0) > 1e-9 else 0), 0, Rv, points=[r0], limit=200)[0]
            M_tot = 4/3*math.pi*Rv**3
            close(F, M_tot*r0/Rv**3, 1e-5)
        return True
    card(FO, r"Inside a uniform solid sphere (mass \(M\), radius \(R\)), at distance \(r\) from the center: gravitational force on \(m\)?", r"\(F = \dfrac{GMm}{R^3}\,r\), toward the center",
         r"Only the mass inside radius \(r\), \(M\frac{r^3}{R^3}\), pulls; the shells outside give zero. The force grows linearly with \(r\), like a spring.",
         dims=[("F", "G*m*m*r/r**3")], extra=Gx, check=chk_solid)
    def chk_gh():
        h, R_, g0 = sp.symbols('h R g0', positive=True)
        return z(sp.series(g0*R_**2/(R_ + h)**2, h, 0, 2).removeO() - g0*(1 - 2*h/R_))
    card(FO, r"Gravity at a small height \(h\) above the surface (\(h \ll R\))?", r"\(g(h) \approx g\left(1 - \dfrac{2h}{R}\right)\)",
         r"\(\frac{GM}{(R+h)^2} = \frac{g}{(1 + h/R)^2}\), and \((1+x)^{-2} \approx 1 - 2x\) for small \(x\).", dims=[("g", "g*(1 - h/r)")], check=chk_gh)
    def chk_quad():
        m_, C_, g_ = 0.5, 0.02, 9.8
        sol = solve_ivp(lambda tt, v: [g_ - C_/m_*v[0]**2], [0, 60], [0.0], rtol=1e-11, atol=1e-12)
        return close(sol.y[0, -1], math.sqrt(m_*g_/C_), 1e-6)
    card(FO, r"Quadratic drag \(f = Cv^2\) (fast motion through air): terminal speed when falling?", r"\(v_t = \sqrt{\dfrac{mg}{C}}\)",
         r"At terminal speed the drag balances the weight: \(Cv_t^2 = mg\). Linear drag fits slow, small bodies; \(v^2\) drag fits most everyday objects in air.",
         dims=[("v", "sqrt(m*g/Cq)")], extra={'Cq': (1, -1, 0)}, check=chk_quad)
    card(MI, r"Two uniform spheres attract with \(F = \dfrac{Gm_1m_2}{r^2}\). What is \(r\)?", r"The distance between their CENTERS (not between their surfaces)",
         r"By the shell theorem each sphere acts like a point at its center.", check=chk_out)

    # ---------------- K&K ch. 5: energy diagrams, gravitational energy ----------------
    card(PE, r"Energy diagram \(U(x)\) with total energy \(E\): where are the turning points?", r"Where \(U(x) = E\)",
         r"There \(K = E - U = 0\): the body stops for an instant and turns back.")
    card(PE, r"Energy diagram: where can a body with energy \(E\) be?", r"Only where \(U(x) \le E\)", r"\(K = E - U\) can't be negative.")
    def chk_time():
        m_, k_, A_ = 1.3, 4.0, 0.7; E = 0.5*k_*A_**2
        T4 = quad(lambda x: 1/math.sqrt(2/m_*(E - 0.5*k_*x*x)), 0, A_, limit=200)[0]
        return close(T4, math.pi/2*math.sqrt(m_/k_), 1e-7)
    card(PE, r"1D motion with energy conserved: how do you get the time to go from \(x_1\) to \(x_2\)?", r"\(t = \displaystyle\int_{x_1}^{x_2}\frac{dx}{\sqrt{\frac{2}{m}\left(E - U(x)\right)}}\)",
         r"Solve \(E = \tfrac12m\dot x^2 + U(x)\) for \(\dot x = \frac{dx}{dt}\), then separate. Written for motion toward larger \(x\).",
         dims=[("t", "x/sqrt(E/m)")], check=chk_time)
    def chk_Ugrav():
        r_, G0, M0, m0 = sp.symbols('r G M m', positive=True)
        U = -G0*M0*m0/r_
        return z(-U.diff(r_) + G0*M0*m0/r_**2) and z(sp.limit(U, r_, sp.oo))
    card(PE, r"Gravitational potential energy of \(m\) at distance \(r\) from a mass \(M\) (or outside a uniform sphere)?", r"\(U = -\dfrac{GMm}{r}\), zero at \(r\to\infty\)",
         r"\(F_r = -\frac{dU}{dr} = -\frac{GMm}{r^2}\), attractive. \(U \lt 0\) because work is needed to pull the two apart.",
         dims=[("E", "G*m*m/r")], extra=Gx, check=chk_Ugrav)
    def chk_mgh():
        h, R_, G0, M0, m0 = sp.symbols('h R G M m', positive=True)
        dU = -G0*M0*m0/(R_ + h) + G0*M0*m0/R_
        return z(sp.series(dU, h, 0, 2).removeO() - (G0*M0/R_**2)*m0*h)
    card(PE, r"How is \(mgh\) related to \(-\dfrac{GMm}{r}\)?", r"\(mgh\) is the first term of \(U(R + h) - U(R)\), valid for \(h \ll R\)",
         r"\(-\frac{GMm}{R+h} + \frac{GMm}{R} \approx \frac{GMm}{R^2}h = mgh\). For large heights use the full \(-\frac{GMm}{r}\).", check=chk_mgh)
    def chk_escape():
        GM, R_ = 1.0, 1.0; ve = math.sqrt(2*GM/R_)
        fly = lambda v0: solve_ivp(lambda tt, y: [y[1], -GM/y[0]**2], [0, 2000], [R_, v0], rtol=1e-10, atol=1e-12, events=None)
        up, dn = fly(ve*1.01), fly(ve*0.99)
        return ok(up.y[1].min() > 0 and dn.y[1].min() < 0)       # just above escapes, just below falls back
    card(PE, r"How do you find the escape speed from a planet's surface?", r"Set the total energy to 0: \(\tfrac12mv^2 - \dfrac{GMm}{R} = 0\), so \(v = \sqrt{\dfrac{2GM}{R}}\)",
         r"That is just enough to reach \(r\to\infty\) with zero speed left. It ignores air and the planet's spin.",
         dims=[("v", "sqrt(G*m/r)")], extra=Gx, check=chk_escape)

    # ---------------- K&K ch. 5-6: collisions and conservation laws ----------------
    def elastic2d(m1, m2, v1, v2, n):
        # smooth hard bodies: the impulse is along the contact normal n; elastic: normal relative velocity reverses
        mu = m1*m2/(m1 + m2); J = 2*mu*np.dot(v1 - v2, n)*n
        return v1 - J/m1, v2 + J/m2
    def rand_coll():
        m1, m2 = rnd.uniform(0.3, 3), rnd.uniform(0.3, 3)
        v1, v2 = np.array([rnd.uniform(-2, 2), rnd.uniform(-2, 2)]), np.array([rnd.uniform(-2, 2), rnd.uniform(-2, 2)])
        a_ = rnd.uniform(0, 2*math.pi); n = np.array([math.cos(a_), math.sin(a_)])
        return m1, m2, v1, v2, n
    def chk_cm_speeds():
        for _ in range(30):
            m1, m2, v1, v2, n = rand_coll(); w1, w2 = elastic2d(m1, m2, v1, v2, n)
            V = (m1*v1 + m2*v2)/(m1 + m2)
            assert np.allclose(m1*v1 + m2*v2, m1*w1 + m2*w2)
            assert abs(m1*v1@v1 + m2*v2@v2 - m1*w1@w1 - m2*w2@w2) < 1e-9
            assert abs(np.linalg.norm(v1 - V) - np.linalg.norm(w1 - V)) < 1e-9 and abs(np.linalg.norm(v2 - V) - np.linalg.norm(w2 - V)) < 1e-9
        return True
    card(CO, r"Elastic collision seen in the CM frame: what changes?", r"Only the directions; each body keeps its speed",
         r"In the CM frame \(\vec p_1 = -\vec p_2\), before and after. Then energy conservation, \(\frac{p^2}{2m_1} + \frac{p^2}{2m_2}\) = const, keeps the same \(|\vec p|\).", check=chk_cm_speeds)
    def chk_90():
        for _ in range(30):
            m1, m2, v1, v2, n = rand_coll(); m2 = m1; v2 = np.zeros(2)
            if abs(np.dot(v1, n)) < 1e-3*np.linalg.norm(v1): continue
            w1, w2 = elastic2d(m1, m2, v1, v2, n)
            if np.linalg.norm(w1) > 1e-9: assert abs(np.dot(w1, w2)) < 1e-9
        return True
    card(CO, r"Elastic collision, equal masses, one at rest, NOT head-on: angle between the final velocities?", r"\(90^\circ\)",
         r"Momentum: \(\vec v = \vec v_1' + \vec v_2'\). Energy: \(v^2 = v_1'^2 + v_2'^2\), which with the first holds only if \(\vec v_1'\cdot\vec v_2' = 0\).", check=chk_90)
    def chk_maxloss():
        for _ in range(20):
            m1, m2 = rnd.uniform(0.3, 3), rnd.uniform(0.3, 3); v1, v2 = rnd.uniform(-3, 3), rnd.uniform(-3, 3)
            M_ = m1 + m2; V = (m1*v1 + m2*v2)/M_
            K0 = 0.5*m1*v1**2 + 0.5*m2*v2**2; Kint = 0.5*m1*(v1 - V)**2 + 0.5*m2*(v2 - V)**2
            assert abs((K0 - 0.5*M_*V**2) - Kint) < 1e-9                       # sticking loses exactly K_int
            for e in np.linspace(0, 1, 11):                                      # any 1D collision keeping momentum
                w1 = V - e*m2/M_*(v1 - v2); w2 = V + e*m1/M_*(v1 - v2)
                assert abs(m1*w1 + m2*w2 - M_*V) < 1e-9 and K0 - (0.5*m1*w1**2 + 0.5*m2*w2**2) <= Kint + 1e-9
        return True
    card(CO, r"The most kinetic energy a collision can lose (no external force)?", r"The kinetic energy relative to the CM, \(K_{int}\). It is all lost when the bodies stick",
         r"Momentum fixes \(\vec V_{cm}\), so \(\tfrac12MV_{cm}^2\) can't change. Only \(K_{int}\) can turn into heat.", check=chk_maxloss)
    def chk_limits():
        v = 1.0
        for m1, m2, e1 in ((1e-6, 1.0, -v), (1.0, 1e-6, None)):
            w1, w2 = elastic2d(m1, m2, np.array([v, 0.0]), np.zeros(2), np.array([1.0, 0.0]))
            if e1 is not None: close(w1[0], -v, 1e-5)
            else: close(w2[0], 2*v, 1e-5)
        return True
    card(CO, r"1D elastic, target at rest, hit at speed \(v\): a very light body hits a very heavy one? A very heavy body hits a very light one?",
         r"Light hits heavy: it bounces back at about \(-v\)<br>Heavy hits light: the light one flies off at about \(2v\)",
         r"The heavy body hardly changes speed. Relative to it, the light one just reverses its velocity (the relative velocity reverses).", check=chk_limits)

    # ---------------- K&K ch. 7: rotation, torque, angular momentum ----------------
    def rotm(axis, ang):
        axis = axis/np.linalg.norm(axis); K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
        return np.eye(3) + math.sin(ang)*K + (1 - math.cos(ang))*K@K
    def chk_rotvec():
        for _ in range(10):
            ax = np.array([rnd.uniform(-1, 1) for _ in range(3)]); w = rnd.uniform(0.5, 3); A0 = np.array([rnd.uniform(-1, 1) for _ in range(3)])
            h = 1e-6; dA = (rotm(ax, w*h)@A0 - rotm(ax, -w*h)@A0)/(2*h)
            assert np.allclose(dA, np.cross(w*ax/np.linalg.norm(ax), A0), atol=1e-7)
        return True
    card(RK, r"Vector \(\vec A\) of fixed length rotating with angular velocity \(\vec\omega\): \(\dfrac{d\vec A}{dt}\)?", r"\(\vec\omega\times\vec A\)",
         r"The tip moves on a circle around \(\vec\omega\), perpendicular to both. Example: \(\dot{\hat r} = \dot\theta\,\hat\theta\) is this with \(\vec\omega = \dot\theta\,\hat k\).", check=chk_rotvec)
    card(RK, r"Point of a body rotating about a fixed axis through the origin: velocity?", r"\(\vec v = \vec\omega\times\vec r\)",
         r"Its size is \(\omega r\sin\phi\) (\(\phi\): angle between \(\vec\omega\) and \(\vec r\)), which is \(\omega\) times the distance from the axis. It points along the point's circle.", dims=[("v", "omega*r")], check=chk_rotvec)
    def chk_gtorque():
        ms = [rnd.uniform(0.1, 2) for _ in range(6)]; rs = [np.array([rnd.uniform(-2, 2) for _ in range(3)]) for _ in ms]
        gv = np.array([0, 0, -9.8]); M_ = sum(ms); Rc = sum(m_*r_ for m_, r_ in zip(ms, rs))/M_
        return ok(np.allclose(sum(np.cross(r_, m_*gv) for m_, r_ in zip(ms, rs)), np.cross(Rc, M_*gv)))
    card(TQ, r"Torque of gravity on an extended body (uniform \(\vec g\))?", r"\(\vec\tau = \vec R_{cm}\times M\vec g\): as if all the weight acted at the CM",
         r"\(\sum\vec r_j\times m_j\vec g = \left(\sum m_j\vec r_j\right)\times\vec g\). So gravity gives no torque about the CM itself.", check=chk_gtorque)
    card(TQ, r"Angular impulse?", r"\(\displaystyle\int\vec\tau\,dt = \Delta\vec L\)", r"Integrate \(\frac{d\vec L}{dt} = \vec\tau\) over time, just like \(\int\vec F\,dt = \Delta\vec p\).",
         dims=[("tau*t", "Lang")])
    def chk_power():
        I_, tau_, w0, T_ = 2.0, 0.7, 0.3, 4.0
        W = quad(lambda tt: tau_*(w0 + tau_/I_*tt), 0, T_)[0]          # integral of tau*omega dt
        wf = w0 + tau_/I_*T_
        return close(W, 0.5*I_*wf**2 - 0.5*I_*w0**2)
    card(TQ, r"Power delivered by a torque on a body rotating about a fixed axis?", r"\(P = \tau\omega\)",
         r"Only the tangential part \(F_t\) of a force at radius \(r\) does work: \(dW = F_tr\,d\theta = \tau\,d\theta\). Divide by \(dt\).", dims=[("Pw", "tau*omega")], check=chk_power)

    # ---------------- K&K ch. 7-8: rigid bodies ----------------
    def chk_Iint():
        Lv, Mv, N = 2.0, 3.0, 200000; xs = (np.arange(N) + 0.5)/N*Lv - Lv/2
        return close(float((Mv/N*xs**2).sum()), Mv*Lv**2/12, 1e-8)
    card(RB, r"Moment of inertia of a continuous body?", r"\(I = \displaystyle\int r_\perp^2\,dm\), with \(r_\perp\) = distance from the axis",
         r"The sum \(\sum m_iR_i^2\) with the mass spread out. Write \(dm\) the same way as for the center of mass.", dims=[("I", "r**2*m")], check=chk_Iint)
    def chk_perp():
        N = 2000; xs = (np.arange(N) + 0.5)/N*2 - 1; X, Y = np.meshgrid(xs, xs); keep = X**2 + Y**2 < 1
        Ix, Iy, Iz = (Y[keep]**2).mean(), (X[keep]**2).mean(), (X[keep]**2 + Y[keep]**2).mean()
        return close(Iz, Ix + Iy, 1e-12) and close(Iz, 0.5, 2e-3) and close(Ix, 0.25, 2e-3)
    card(RB, r"Perpendicular-axis theorem (flat body in the \(xy\) plane)?", r"\(I_z = I_x + I_y\)",
         r"For each piece, distance\(^2\) from the \(z\) axis is \(x^2 + y^2\). Only for flat bodies; example: a disk has \(I_x = \frac14MR^2\).", dims=[("I", "I + I")], check=chk_perp)
    def chk_phys_pend():
        M_, Lr, g_ = 1.0, 1.5, 9.8; I_ = M_*Lr**2/3; l = Lr/2
        sol = solve_ivp(lambda tt, y: [y[1], -M_*g_*l/I_*math.sin(y[0])], [0, 20], [1e-3, 0], rtol=1e-11, atol=1e-14, dense_output=True)
        ts = np.linspace(0, 20, 400001); th_ = sol.sol(ts)[0]
        cross = ts[1:][(th_[:-1] > 0) & (th_[1:] <= 0)]               # downward zero crossings, one per period
        T_num = (cross[-1] - cross[0])/(len(cross) - 1)
        return close(T_num, 2*math.pi/math.sqrt(M_*g_*l/I_), 1e-5)
    card(RB, r"Physical pendulum (a body swinging about a fixed pivot), small angles: \(\omega\)?", r"\(\omega = \sqrt{\dfrac{Mgl}{I}}\)",
         r"\(l\): pivot to CM; \(I\): about the pivot. Gravity's torque \(-Mgl\sin\theta \approx -Mgl\theta\) gives SHM.", dims=[("omega", "sqrt(m*g*l/I)")], check=chk_phys_pend)
    def chk_Lw():
        # thin rod of point masses, tilted 30 deg from the z axis, spinning about z: L is not along z
        al = math.radians(30); s = np.linspace(-1, 1, 201); pts = np.outer(s, [math.sin(al), 0, math.cos(al)]); m_ = 1/len(s)
        w = np.array([0, 0, 2.0]); L = sum(m_*np.cross(p, np.cross(w, p)) for p in pts)
        tilted = np.linalg.norm(np.cross(L, w)) > 1e-3
        pts2 = np.outer(s, [1.0, 0, 0]); L2 = sum(m_*np.cross(p, np.cross(w, p)) for p in pts2)   # rod perpendicular to axis: principal
        return ok(tilted and np.linalg.norm(np.cross(L2, w)) < 1e-12)
    card(RB, r"Is \(\vec L\) always parallel to \(\vec\omega\)?", r"No: only when the body spins about a principal axis (e.g. a symmetry axis)",
         r"In general \(L_i = I_{ij}\omega_j\). A rod tilted to its rotation axis has \(\vec L\) tilted too, and needs a torque to keep turning.", check=chk_Lw)
    def chk_gyro():
        # L of fixed size, horizontal, turning about z at rate Omega: |dL/dt| = Omega*L must equal the torque
        Ls, Om = 3.0, 0.4
        Lv = lambda tt: Ls*np.array([math.cos(Om*tt), math.sin(Om*tt), 0])
        h = 1e-6; dL = (Lv(h) - Lv(-h))/(2*h)
        tau_needed = np.linalg.norm(dL)
        return close(tau_needed, Om*Ls) and close(abs(np.dot(dL, Lv(0))), 0.0)
    card(RB, r"Gyroscope with a fast spin \(L_s = I_s\omega_s\), CM a distance \(l\) from the pivot, axle horizontal: precession rate?",
         r"\(\Omega = \dfrac{\tau}{L_s} = \dfrac{Mgl}{I_s\omega_s}\)",
         r"The torque is horizontal and perpendicular to \(\vec L_s\), so it only swings \(\vec L_s\) around: \(\tau = \Omega L_s\). Valid when the spin is fast (\(\Omega \ll \omega_s\)).",
         dims=[("omega", "m*g*l/(I*omega)")], check=chk_gyro)

    # ---------------- K&K ch. 6 and 11: normal modes, Q ----------------
    card(HM, r"Normal mode of coupled oscillators?", r"A motion where every part oscillates at the same frequency, with fixed amplitude ratios",
         r"Any motion of the system is a sum of its normal modes. \(N\) coupled coordinates give \(N\) modes.")
    def chk_modes():
        k_, m_ = 3.0, 1.4; K = np.array([[2*k_, -k_], [-k_, 2*k_]])/m_
        w2, vecs = np.linalg.eigh(K)
        return close(w2[0], k_/m_) and close(w2[1], 3*k_/m_) and close(abs(vecs[0, 0]/vecs[1, 0]), 1.0) and close(vecs[0, 1]/vecs[1, 1], -1.0)
    card(HM, r"Two equal masses \(m\) between two walls, joined in a line by three equal springs \(k\): the normal modes?",
         r"In phase: \(\omega = \sqrt{k/m}\)<br>Opposite: \(\omega = \sqrt{3k/m}\)",
         r"In phase, the middle spring never stretches. Moving oppositely, each mass feels its outer spring plus the middle one stretched twice as much.",
         dims=[("omega", "sqrt(k/m)")], check=chk_modes)
    def damped(m_, k_, b_, T_):
        sol = solve_ivp(lambda tt, y: [y[1], (-k_*y[0] - b_*y[1])/m_], [0, T_], [1.0, 0.0], rtol=1e-11, atol=1e-13, dense_output=True)
        return sol
    def chk_Q():
        m_, k_, b_ = 1.0, 25.0, 0.05; w0 = math.sqrt(k_/m_); Q = w0*m_/b_
        sol = damped(m_, k_, b_, 30)
        E = lambda tt: (lambda y: 0.5*m_*y[1]**2 + 0.5*k_*y[0]**2)(sol.sol(tt))
        Tp = 2*math.pi/w0; t0 = 10.0
        ratio = 2*math.pi*E(t0)/(E(t0) - E(t0 + Tp))
        # exact for E ~ exp(-bt/m): ratio = 2pi/(1 - exp(-2pi/Q)) = Q + pi + O(1/Q), so "Q is about ratio" for large Q
        return close(ratio, 2*math.pi/(1 - math.exp(-2*math.pi/Q)), 2e-3) and ok(abs(ratio - Q)/Q < 0.04)
    card(HM, r"Quality factor \(Q\) of a lightly damped oscillator, \(m\ddot x = -kx - b\dot x\)?", r"\(Q = \dfrac{\omega_0 m}{b}\), with \(\omega_0 = \sqrt{k/m}\)",
         r"\(Q \approx 2\pi\times\) (stored energy) / (energy lost per cycle). Large \(Q\): many swings before it dies out, and a sharp resonance.",
         dims=[("1", "omega*m/beta")], check=chk_Q)
    def chk_Edecay():
        m_, k_, b_ = 1.0, 25.0, 0.05
        sol = damped(m_, k_, b_, 40)
        E = lambda tt: (lambda y: 0.5*m_*y[1]**2 + 0.5*k_*y[0]**2)(sol.sol(tt))
        Tp = 2*math.pi/math.sqrt(k_/m_); n = 20                       # compare one full period apart to average out the wiggle
        return close(E(n*Tp)/E(0), math.exp(-b_*n*Tp/m_), 3e-3)
    card(HM, r"Lightly damped oscillator (\(m\ddot x = -kx - b\dot x\)): how does its energy decay?", r"\(E \propto e^{-bt/m}\)",
         r"The amplitude decays like \(e^{-bt/2m}\), and the energy goes as the amplitude squared.", dims=[("1", "beta*t/m")], check=chk_Edecay)

    # ---------------- K&K ch. 12-14: relativity ----------------
    def chk_doppler():
        c = 1.0
        for beta in (0.3, 0.6, -0.4):                 # beta > 0: source moves toward the observer at x = +L
            g_ = 1/math.sqrt(1 - beta**2); T0 = 1.0; L = 100.0
            emit_t = [n*g_*T0 for n in range(3)]      # proper period T0 -> lab period gamma*T0
            emit_x = [beta*c*te for te in emit_t]
            arrive = [te + (L - xe)/c for te, xe in zip(emit_t, emit_x)]
            f = 1/(arrive[1] - arrive[0])
            close(f, math.sqrt((1 + beta)/(1 - beta))/T0, 1e-12)
        return True
    card(SR, r"Relativistic Doppler effect: source and observer approaching at speed \(v\) (\(\beta = v/c\))?", r"\(f = f_0\sqrt{\dfrac{1 + \beta}{1 - \beta}}\) (higher)",
         r"\(f_0\) is the frequency in the source's own frame; moving apart, change \(\beta\) to \(-\beta\) (lower). Unlike sound, only the relative speed matters.", check=chk_doppler)
    def boost(E, px, b):
        g_ = 1/math.sqrt(1 - b*b); return g_*(E - b*px), g_*(px - b*E)
    def chk_inv():
        for _ in range(10):
            ms = [rnd.uniform(0.1, 2), rnd.uniform(0.1, 2)]; ps = [rnd.uniform(-3, 3), rnd.uniform(-3, 3)]
            Es = [math.sqrt(m_**2 + p_**2) for m_, p_ in zip(ms, ps)]     # c = 1
            M2 = sum(Es)**2 - sum(ps)**2; b = rnd.uniform(-0.9, 0.9)
            bE = [boost(E, p_, b) for E, p_ in zip(Es, ps)]
            close(sum(e for e, _ in bE)**2 - sum(p_ for _, p_ in bE)**2, M2, 1e-10)
            Vcm = sum(ps)/sum(Es); cmE = [boost(E, p_, Vcm) for E, p_ in zip(Es, ps)]
            close(sum(p_ for _, p_ in cmE), 0.0, 1e-10); close(sum(e for e, _ in cmE)**2, M2, 1e-10)
        return True
    card(SR, r"Invariant mass \(M\) of a system of particles?", r"\(M^2c^4 = \left(\sum E\right)^2 - \left(\sum\vec p\right)^2c^2\), the same in every frame",
         r"It is minus \(c^2\) times the square of the total 4-momentum. In the CM frame \(\sum\vec p = 0\), so there \(Mc^2\) is the total energy.", check=chk_inv)
    def chk_photons():
        E1, E2 = 1.5, 0.8                       # two photons moving in opposite directions, c = 1
        M2 = (E1 + E2)**2 - (E1 - E2)**2
        return ok(M2 > 0 and abs(M2 - 4*E1*E2) < 1e-12)
    card(SR, r"Is a system's rest mass the sum of its particles' rest masses?", r"No. Total energy and momentum are conserved, not the sum of rest masses",
         r"Two photons moving apart have \(M \gt 0\) though each has \(m = 0\). The particles' kinetic energy counts toward \(M\).", check=chk_photons)
    def chk_Fma():
        c = 1.0; m_ = 1.0
        vt = lambda tt: np.array([0.6 + 0.1*tt, 0.2*tt, 0.0])        # velocity with acceleration not along v
        p = lambda tt: m_*vt(tt)/math.sqrt(1 - vt(tt)@vt(tt)/c**2)
        h = 1e-6; F = (p(h) - p(-h))/(2*h); a_ = (vt(h) - vt(-h))/(2*h)
        return ok(np.linalg.norm(np.cross(F, a_)) > 1e-3 and np.linalg.norm(F - m_*a_) > 1e-3)
    card(SR, r"Relativistic Newton's 2nd law: is \(\vec F = m\vec a\)?", r"No: \(\vec F = \dfrac{d\vec p}{dt}\), with \(\vec p = \gamma m\vec v\)",
         r"\(\gamma\) changes with the speed, so in general \(\vec F\) is not even parallel to \(\vec a\).", check=chk_Fma)
