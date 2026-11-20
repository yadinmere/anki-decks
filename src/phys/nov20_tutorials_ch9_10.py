# Nov 20 (i): three additions to the Physics deck.
#  (1) Gaps found against the course's tutorials for weeks 4-6 (centre of mass and momentum, variable mass,
#      work and energy, conservative forces, small oscillations). Added INTO the existing subdecks.
#  (2) NEW subdeck 22: K&K chapter 9 (non-inertial frames). The official syllabus of 203-1-1281 lists
#      "inertial and non-inertial frames" (lecture 4) and rotating frames / Coriolis / effective gravity.
#  (3) NEW subdeck 23: K&K chapter 10 (central forces, Kepler). Syllabus lecture 12.
# New subdecks are appended after subdeck 21, so no existing deck ID moves. Cards are appended at the end.
# Every formula has an independent check (numeric simulation, a different derivation, or random-vector tests).
import math, random
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

def add(card, z, close, AHEAD):
    rnd = random.Random(23)
    def ok(c, msg="check failed"):
        assert c, msg
        return True
    W10 = "10 Work, energy and power" + AHEAD
    P11 = "11 Potential energy and conservation" + AHEAD
    H17 = "17 Harmonic motion" + AHEAD
    S20 = "20 Momentum, center of mass, impulse (K&K 4.1-4.6)"
    T21 = "21 Mass flow, rockets, momentum flux (K&K 4.7-4.10)"
    NI = "22 Non-inertial frames (K&K ch. 9)"
    CF = "23 Central forces and orbits (K&K ch. 10)" + AHEAD
    t = sp.Symbol('t', real=True)

    # =====================================================================
    # (1) Tutorial weeks 4-6
    # =====================================================================
    def chk_grab():
        # acrobat (mA) rises with v0, at height h0 grabs a clown (mB, at rest) through a very stiff,
        # strongly damped coupling (a real but short inelastic "grab"), all under gravity.
        mA, mB, v0_, h0, g_ = 60.0, 40.0, 9.0, 2.0, 9.8
        vA = math.sqrt(v0_**2 - 2*g_*h0)
        k_, c_ = 4e7, 2*math.sqrt(4e7*24.0)          # stiff spring-damper between them
        def f(_t, y):
            ya, va, yb, vb = y
            F = -k_*(ya - yb) - c_*(va - vb)          # on A from B
            return [va, -g_ + F/mA, vb, -g_ - F/mB]
        sol = solve_ivp(f, [0, 3.0], [h0, vA, h0, 0.0], max_step=2e-5, rtol=1e-10, atol=1e-12, dense_output=True)
        ycm = (mA*sol.y[0] + mB*sol.y[2])/(mA + mB)
        hf = h0 + (mA/(mA + mB))**2*vA**2/(2*g_)
        rel = abs(sol.sol(0.05)[1] - sol.sol(0.05)[3])                # after the grab they move together
        return ok(rel < 1e-6, "not stuck") and close(ycm.max(), hf, 1e-6)
    card(S20, r"A very short collision in the middle of a longer motion (e.g. an acrobat grabs a clown in midair): how do you split the problem?",
         r"Before and after the grab: ordinary kinematics. During the grab: momentum conservation only",
         r"The grab is so short that gravity's impulse during it is negligible. During the long flights gravity does act, so momentum isn't conserved there.",
         check=chk_grab)
    def chk_meet():
        # two particles attract with F = c/r^3 (internal), m1 starts at 0 with v0 toward m2 at d, at rest
        m1_, m2_, v0_, d_, c_ = 1.0, 3.0, 0.4, 1.0, 0.05
        def f(_t, y):
            x1, u1, x2, u2 = y; r_ = x2 - x1; F = c_/r_**3
            return [u1, F/m1_, u2, -F/m2_]
        hit = lambda _t, y: (y[2] - y[0]) - 1e-3; hit.terminal = True; hit.direction = -1
        sol = solve_ivp(f, [0, 50], [0.0, v0_, d_, 0.0], events=hit, rtol=1e-11, atol=1e-13)
        t1 = sol.t_events[0][0]; x1, _, x2, _ = sol.y_events[0][0]
        Xcm = (m2_*d_ + m1_*v0_*t1)/(m1_ + m2_)
        return ok(abs(x1 - Xcm) < 1e-3 and abs(x2 - Xcm) < 1e-3, "meeting point")   # they are 1e-3 apart at the event
    card(S20, r"Two bodies interact only with each other (force law unknown) and meet: where?",
         r"At the center of mass, which moves at constant velocity: \(X_{cm}(t) = X_{cm}(0) + V_{cm}\,t\)",
         r"Internal forces don't change \(\vec P\), so the CM moves uniformly whatever the force is. When they touch, both are at the CM.",
         dims=[("x", "x + v*t")], check=chk_meet)

    def chk_sail():
        # count air parcels: air at speed v, sail at speed vs, parcels of mass dm per unit length;
        # each parcel that reaches the sail stops relative to it (velocity v -> vs).
        rho_, S_, v_, vs_ = 1.2, 3.0, 10.0, 4.0
        N = 200000; dx = 1e-6                # parcels spaced dx apart, each of mass rho*S*dx
        xs = -np.arange(1, N + 1)*dx                     # air upwind of the sail (sail at 0 at t = 0)
        T = 0.01
        reached = ((xs + v_*T) >= vs_*T).sum()           # parcels that caught up with the sail by time T
        dP = reached*rho_*S_*dx*(v_ - vs_)               # momentum each one gives the sail
        return close(dP/T, rho_*S_*(v_ - vs_)**2, 2e-3)
    card(T21, r"Wind at speed \(v\) hits a sail of area \(S\) moving downwind at \(v_s\), and the air stops relative to the sail. Force on the sail?",
         r"\(F = \rho S\,(v - v_s)^2\)",
         r"Both the mass per second, \(\rho S(v - v_s)\), and each bit's change of velocity, \(v - v_s\), use the speed relative to the sail. So the push dies out as \(v_s\) approaches \(v\).",
         dims=[("F", "rho*Vol/l*(v - u)**2")], check=chk_sail)

    def flatcar(N, m_, M_, u_, after):
        # momentum conservation, solved jump by jump with sympy (u relative to the car after/before the jump)
        V = sp.Symbol('V')
        together = sp.solve(sp.Eq(0, M_*V + N*m_*((V if after else 0) + u_)), V)[0]
        vj = 0
        for j in range(N):
            rest = (N - j)*m_ + M_
            sol = sp.solve(sp.Eq(rest*vj, (rest - m_)*V + m_*((V if after else vj) + u_)), V)[0]
            vj = sol
        return abs(float(together)), abs(float(vj))
    def chk_flatcar():
        for N in (2, 3, 5, 8):
            for m_, M_ in ((70, 300), (70, 50), (1, 1)):
                tog, one = flatcar(N, m_, M_, -2.0, after=True)
                ok(one > tog, f"after-reading N={N}")
        return True
    card(T21, r"\(N\) people jump off the back of a flatcar, each at speed \(u\) relative to the car right AFTER their jump. Which gives the car more speed: all together, or one at a time?",
         r"One at a time",
         r"Each later jumper pushes off a car that is already moving, so the speed-ups add up. It's a rocket that throws its fuel in lumps.",
         check=chk_flatcar)
    def chk_flatcar_before():
        for N in (2, 3, 5):
            tog, one = flatcar(N, 70, 300, -2.0, after=False)
            ok(tog > one, "before-reading")
        tog1, one1 = flatcar(3, 70, 300, -2.0, after=True)
        return ok(one1 > tog1)
    card(S20, r"Someone jumps off a cart at speed \(u\) \"relative to the cart\": relative to its velocity before the jump, or after?",
         r"The problem must say: the jumper's ground velocity is \(v_{\text{before}} + u\) or \(v_{\text{after}} + u\)",
         r"The two readings give different momentum equations. In the week-5 tutorial they even flip which is faster: jumping together or one at a time.",
         check=chk_flatcar_before)
    def chk_rocket_gamma():
        # discrete simulation: rocket throws small lumps backward at speed u relative to itself, plus an external force
        M_, u_, gam, Fx, dt = 100.0, 50.0, 2.0, -30.0, 1e-5
        v = 0.0; Mt = M_
        for _ in range(20000):
            dm = gam*dt
            # momentum before: Mt v; after: (Mt-dm)(v+dv) + dm(v - u)   (lump leaves at v - u, i.e. relative to the old velocity;
            # the difference from "after" is second order in dt)
            v = (Mt*v - dm*(v - u_) + Fx*dt)/(Mt - dm); Mt -= dm
        a_card = (Fx + gam*u_)/Mt
        # finite-difference acceleration at the end
        v2 = (Mt*v - gam*dt*(v - u_) + Fx*dt)/(Mt - gam*dt)
        return close((v2 - v)/dt, a_card, 1e-4)
    card(T21, r"Rocket losing mass at the rate \(\gamma = -\dfrac{dM}{dt} \gt 0\), exhaust at speed \(u\) backward relative to it: equation of motion?",
         r"\(M a = F_{\text{ext}} + \gamma u\) (forward positive)",
         r"\(\gamma u\) is the thrust. It is \(M\frac{dv}{dt} = -u\frac{dM}{dt}\) with the external forces added, written with the week-5 tutorial's \(\gamma\).",
         dims=[("m*a", "F + gamma*u")], extra={'gamma': (1, 0, -1)}, check=chk_rocket_gamma)
    def chk_slope():
        M_, g_, th_, mus, u_ = sp.symbols('M g theta mu_s u', positive=True)
        gam = sp.Symbol('gamma', positive=True)
        # at rest, about to move uphill: friction at its max and pointing DOWN the slope; net force along the slope = 0
        thr = sp.solve(sp.Eq(gam*u_ - M_*g_*sp.sin(th_) - mus*M_*g_*sp.cos(th_), 0), gam)[0]
        return z(thr*u_ - M_*g_*(sp.sin(th_) + mus*sp.cos(th_)))
    card(T21, r"Rocket at rest on a rough slope (angle \(\theta\), coefficient \(\mu_s\)), exhaust pointing downhill: when does it start moving uphill?",
         r"When \(\gamma u \gt Mg(\sin\theta + \mu_s\cos\theta)\)",
         r"The thrust \(\gamma u\) must beat gravity's pull down the slope and the largest static friction, \(\mu_s Mg\cos\theta\). Friction points downhill because the rocket tends to move uphill.",
         dims=[("gamma*u", "m*g*(sin(th) + mu*cos(th))")], extra={'gamma': (1, 0, -1)}, check=chk_slope)

    def chk_varfric():
        # block (M, v0) hits a spring k at x=0, friction coefficient mu = b x: simulate and compare the stop point
        M_, v0_, k_, b_, g_ = 2.0, 3.0, 40.0, 5.0, 9.8
        def f(_t, y):
            x, v = y
            return [v, (-k_*x - b_*x*M_*g_*np.sign(v))/M_]
        stop = lambda _t, y: y[1]; stop.terminal = True; stop.direction = -1
        sol = solve_ivp(f, [0, 10], [0.0, v0_], events=stop, rtol=1e-11, atol=1e-13)
        l_sim = sol.y_events[0][0][0]
        # the card's rule: W_f = -int_0^l mu(x) N dx, plus the spring, equals -K0
        l_card = math.sqrt(M_*v0_**2/(k_ + M_*g_*b_))
        return close(l_sim, l_card, 1e-6)
    card(W10, r"Kinetic friction coefficient that changes with position, \(\mu(x)\): work done by friction as a body slides from \(x_1\) to \(x_2 \gt x_1\)?",
         r"\(W_f = -\displaystyle\int_{x_1}^{x_2}\mu(x)\,N\,dx\)",
         r"\(-\mu N d\) only works when \(\mu N\) is constant. Otherwise add up \(-\mu N\,dx\) over each small piece of the path.",
         check=chk_varfric)
    def chk_axes():
        x, y = sp.symbols('x y')
        Fx, Fy = x + y, y - x
        W = sp.integrate(Fx.subs(y, 1), (x, 1, 4)) + sp.integrate(Fy.subs(x, 4), (y, 1, 2))
        # the same path done by a general parametrization
        s = sp.Symbol('s')
        W2 = sp.integrate((Fx*1).subs({x: 1 + 3*s, y: 1})*3, (s, 0, 1)) + sp.integrate((Fy*1).subs({x: 4, y: 1 + s}), (s, 0, 1))
        return z(W - 8) and z(W2 - 8)
    card(W10, r"Work along a path made of straight pieces parallel to the axes: what simplifies on each piece?",
         r"Where \(y\) is constant, \(dy = 0\): only \(\int F_x\,dx\) counts (and the other way round)",
         r"\(\vec F\cdot d\vec r = F_x\,dx + F_y\,dy\). Put the fixed coordinate's value into \(F_x\) before integrating.",
         check=chk_axes)

    def chk_dome():
        g_, R_ = 9.8, 1.0
        for v0_ in (0.05, 0.6, 0.9):
            # sliding on the sphere: theta'' = (g/R) sin theta, until N = m g cos(theta) - m R theta'^2 hits 0
            def f(_t, y): return [y[1], g_/R_*math.sin(y[0])]
            off = lambda _t, y: g_*math.cos(y[0]) - R_*y[1]**2; off.terminal = True; off.direction = -1
            sol = solve_ivp(f, [0, 20], [0.0, v0_/R_], events=off, rtol=1e-11, atol=1e-13)
            th_sim = sol.y_events[0][0][0]
            th_rule = math.acos((v0_**2/(g_*R_) + 2)/3)    # N = 0 with v^2 from energy
            close(th_sim, th_rule, 1e-6)
        return True
    card(P11, r"Body sliding on the outside of a smooth sphere (radius \(R\)): how do you find where it leaves the surface?",
         r"Set \(N = 0\) in \(mg\cos\theta - N = \dfrac{mv^2}{R}\), with \(v^2\) from energy conservation",
         r"\(\theta\) is measured from the top. Contact ends where the surface would have to pull the body instead of pushing it.",
         dims=[("F", "m*v**2/r")], check=chk_dome)
    def chk_pend_h():
        th_, L_ = sp.symbols('theta L', positive=True)
        h = L_ - L_*sp.cos(th_)                            # height of the bob above the lowest point
        return z(sp.series(h, th_, 0, 4).removeO() - L_*th_**2/2)
    card(H17, r"Pendulum of length \(L\) at angle \(\theta\): height above the lowest point, and its small-angle form?",
         r"\(h = L(1 - \cos\theta) \approx \tfrac12 L\theta^2\)",
         r"\(\cos\theta \approx 1 - \frac{\theta^2}{2}\). So \(U \approx \frac12 mgL\,\theta^2\), the shape of a spring's potential, which is why small swings are SHM.",
         dims=[("x", "l*th**2")], check=chk_pend_h)

    # =====================================================================
    # (2) NEW subdeck 22: non-inertial frames (K&K ch. 9)
    # =====================================================================
    def chk_accframe():
        Rf = [sp.Function(f'R{i}')(t) for i in range(3)]; rp = [sp.Function(f'p{i}')(t) for i in range(3)]
        m_ = sp.Symbol('m', positive=True)
        # inertial position r = R + r'; F = m r''  ->  m r'' ' = F - m R''
        F = [m_*sp.diff(Rf[i] + rp[i], t, 2) for i in range(3)]
        return all(z(m_*rp[i].diff(t, 2) - (F[i] - m_*Rf[i].diff(t, 2))) for i in range(3))
    card(NI, r"Frame accelerating at \(\vec A\) (not rotating) relative to an inertial frame: Newton's 2nd law written in it?",
         r"\(m\vec a\,' = \vec F - m\vec A\)",
         r"\(\vec a = \vec a\,' + \vec A\), and \(\vec F = m\vec a\) holds only in the inertial frame. \(\vec F\) is the sum of the real forces.",
         dims=[("F", "m*a")], check=chk_accframe)
    card(NI, r"Fictitious (inertial) force in a frame accelerating at \(\vec A\)?",
         r"\(\vec F_{\text{fict}} = -m\vec A\), on every body, opposite to the frame's acceleration",
         r"No other body exerts it, so it has no 3rd-law partner. Add it to the real forces only when you work in the accelerating frame.",
         dims=[("F", "m*a")])
    def chk_geff():
        # ground frame: bob hangs at rest in a car accelerating at A (horizontal). T sin = m A, T cos = m g.
        m_, g_, A_ = 1.0, 9.8, 3.0
        T = math.hypot(m_*g_, m_*A_)
        string = np.array([-(m_*A_)/T, -(m_*g_)/T])        # unit vector from pivot to bob (tension points pivot-ward)
        geff = np.array([0.0, -g_]) - np.array([A_, 0.0])   # g - A, with A pointing +x
        return close(float(np.dot(string, geff/np.linalg.norm(geff))), 1.0, 1e-12)
    card(NI, r"Effective gravity in a frame accelerating at \(\vec A\)?",
         r"\(\vec g_{\text{eff}} = \vec g - \vec A\)",
         r"Weight plus the fictitious force: \(m\vec g - m\vec A = m\vec g_{\text{eff}}\). A plumb line or a hanging pendulum lines up with \(\vec g_{\text{eff}}\).",
         dims=[("a", "g - a")], check=chk_geff)
    def chk_car_pend():
        # Lagrangian in the GROUND frame for a pendulum hung from a pivot at x_p = A t^2/2 (independent of g_eff)
        th = sp.Function('theta')(t); L_, g_, A_, m_ = sp.symbols('L g A m', positive=True)
        x = A_*t**2/2 + L_*sp.sin(th); y = -L_*sp.cos(th)
        Lag = m_/2*(x.diff(t)**2 + y.diff(t)**2) - m_*g_*y
        eom = sp.simplify(sp.diff(Lag.diff(th.diff(t)), t) - Lag.diff(th))
        thdd = sp.solve(eom, th.diff(t, 2))[0]
        f_ = sp.lambdify((th, L_, g_, A_), thdd.subs(th.diff(t), 0))
        Lv, gv, Av = 1.0, 9.8, 4.0
        th0 = -math.atan(Av/gv)                                # equilibrium tilt
        sol = solve_ivp(lambda _t, yy: [yy[1], f_(yy[0], Lv, gv, Av)], [0, 20], [th0 + 1e-3, 0.0], rtol=1e-11, atol=1e-13, dense_output=True)
        ts = np.linspace(0, 20, 400001); ys = sol.sol(ts)[0] - th0
        cross = ts[1:][(ys[:-1] < 0) & (ys[1:] >= 0)]
        Tsim = np.mean(np.diff(cross))
        return close(Tsim, 2*math.pi*math.sqrt(Lv/math.hypot(gv, Av)), 1e-5)
    card(NI, r"Pendulum of length \(L\) in a car with constant HORIZONTAL acceleration \(A\): period of small swings?",
         r"\(T = 2\pi\sqrt{\dfrac{L}{g_{\text{eff}}}}\), with \(g_{\text{eff}} = \sqrt{g^2 + A^2}\)",
         r"In the car's frame, \(\vec g\) is replaced by \(\vec g_{\text{eff}} = \vec g - \vec A\), and the pendulum swings about the tilted direction of \(\vec g_{\text{eff}}\).",
         dims=[("t", "sqrt(l/sqrt(g**2 + a**2))")], check=chk_car_pend)
    card(NI, r"Principle of equivalence?",
         r"Locally, a uniform gravitational field can't be told apart from an accelerating frame",
         r"It works because gravitational mass equals inertial mass: weight \(m\vec g\) and the fictitious force \(-m\vec A\) are proportional to the same \(m\).")

    # rotating frames: build the rotation numerically about a RANDOM axis and compare derivatives
    def rot(axis, ang):
        ax = axis/np.linalg.norm(axis); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
        return np.eye(3) + math.sin(ang)*K + (1 - math.cos(ang))*K@K
    Om_vec = np.array([0.3, -0.5, 0.8]); Om = np.linalg.norm(Om_vec)
    def A_rot(tt):   # some vector's components in the rotating frame
        return np.array([math.cos(1.3*tt) + tt, 0.5*tt**2, math.sin(0.7*tt)])
    def A_in(tt): return rot(Om_vec, Om*tt)@A_rot(tt)
    def d(fun, tt, h=1e-5): return (fun(tt + h) - fun(tt - h))/(2*h)
    def d2(fun, tt, h=1e-4): return (fun(tt + h) - 2*fun(tt) + fun(tt - h))/h**2
    def chk_rotderiv():
        for tt in (0.3, 1.1, 2.5):
            Rm = rot(Om_vec, Om*tt)
            lhs = d(A_in, tt)                                      # derivative seen from the inertial frame
            rhs = Rm@d(A_rot, tt) + np.cross(Om_vec, A_in(tt))     # (dA/dt)_rot, expressed in inertial axes, + Omega x A
            ok(np.allclose(lhs, rhs, atol=1e-7), "rotating derivative")
        return True
    card(NI, r"Any vector \(\vec A\), seen from a frame rotating at \(\vec\Omega\): how do its rates of change in the two frames relate?",
         r"\(\left(\dfrac{d\vec A}{dt}\right)_{\text{in}} =\)<br>\(\left(\dfrac{d\vec A}{dt}\right)_{\text{rot}} + \vec\Omega\times\vec A\)",
         r"Even a vector fixed in the rotating frame changes as seen from outside, at the rate \(\vec\Omega\times\vec A\). \"in\" = inertial, \"rot\" = rotating.",
         check=chk_rotderiv)
    card(NI, r"Velocity of a body: inertial frame vs a frame rotating at \(\vec\Omega\) (same origin)?",
         r"\(\vec v_{\text{in}} = \vec v_{\text{rot}} + \vec\Omega\times\vec r\)",
         r"Apply the rule for rates of change in a rotating frame to \(\vec r\).",
         dims=[("v", "omega*r")], check=chk_rotderiv)
    def chk_rotacc():
        for tt in (0.4, 1.7):
            Rm = rot(Om_vec, Om*tt)
            a_in = d2(A_in, tt)
            r_in = A_in(tt); v_rot = Rm@d(A_rot, tt); a_rot = Rm@d2(A_rot, tt)
            rhs = a_rot + 2*np.cross(Om_vec, v_rot) + np.cross(Om_vec, np.cross(Om_vec, r_in))
            ok(np.allclose(a_in, rhs, atol=2e-5), "rotating acceleration")
        return True
    card(NI, r"Acceleration: inertial frame vs a frame rotating at a constant \(\vec\Omega\)?",
         r"\(\vec a_{\text{in}} = \vec a_{\text{rot}} + 2\vec\Omega\times\vec v_{\text{rot}}\)<br>\(+\ \vec\Omega\times(\vec\Omega\times\vec r)\)",
         r"Apply the derivative rule twice. \(\vec\Omega\times\vec v_{\text{rot}}\) appears twice: once from differentiating \(\vec v_{\text{rot}}\), once from differentiating \(\vec\Omega\times\vec r\).",
         dims=[("a", "omega*v"), ("a", "omega*omega*r")], check=chk_rotacc)
    def chk_newton_rot():
        # free particle (F = 0) moving in a straight line in the inertial frame, seen from the rotating frame
        r0, v0_ = np.array([1.0, 0.2, -0.4]), np.array([0.3, 0.7, 0.1])
        def r_rot(tt): return rot(Om_vec, -Om*tt)@(r0 + v0_*tt)     # components in the rotating frame
        for tt in (0.5, 2.0):
            a_r = d2(r_rot, tt); v_r = d(r_rot, tt); rr = r_rot(tt)
            rhs = -2*np.cross(Om_vec, v_r) - np.cross(Om_vec, np.cross(Om_vec, rr))   # Omega has the same components in both frames
            ok(np.allclose(a_r, rhs, atol=2e-5), "Newton in rotating frame")
        return True
    card(NI, r"Newton's 2nd law in a frame rotating at a constant \(\vec\Omega\)?",
         r"\(m\vec a_{\text{rot}} = \vec F - 2m\vec\Omega\times\vec v_{\text{rot}}\)<br>\(-\ m\vec\Omega\times(\vec\Omega\times\vec r)\)",
         r"Put \(m\vec a_{\text{in}} = \vec F\) into the acceleration rule. The two extra terms are the Coriolis force and the centrifugal force.",
         dims=[("F", "m*omega*v"), ("F", "m*omega*omega*r")], check=chk_newton_rot)
    def chk_centrifugal():
        for _ in range(20):
            Om_ = np.array([rnd.uniform(-1, 1) for _ in range(3)]); r_ = np.array([rnd.uniform(-2, 2) for _ in range(3)])
            w2 = Om_@Om_; r_perp = r_ - (r_@Om_)/w2*Om_            # part of r perpendicular to the axis
            ok(np.allclose(-np.cross(Om_, np.cross(Om_, r_)), w2*r_perp), "centrifugal")
        return True
    card(NI, r"Centrifugal force in a frame rotating at \(\vec\Omega\): formula, size and direction?",
         r"\(-m\vec\Omega\times(\vec\Omega\times\vec r)\): size \(m\Omega^2 r_\perp\), pointing straight away from the axis",
         r"\(r_\perp\) is the distance from the rotation axis. It is the outward push you feel in a turning car, described in the car's frame.",
         dims=[("F", "m*omega**2*r")], check=chk_centrifugal)
    def chk_coriolis():
        for _ in range(20):
            Om_ = np.array([rnd.uniform(-1, 1) for _ in range(3)]); v_ = np.array([rnd.uniform(-2, 2) for _ in range(3)])
            ok(abs(np.dot(-2*np.cross(Om_, v_), v_)) < 1e-12, "Coriolis does no work")
            ok(np.allclose(np.cross(Om_, 3.7*Om_), 0), "zero for v parallel to Omega")
        return True
    card(NI, r"Coriolis force: formula, and which bodies feel it?",
         r"\(-2m\vec\Omega\times\vec v_{\text{rot}}\): only bodies that move in the rotating frame",
         r"It is perpendicular to \(\vec v_{\text{rot}}\), so it does no work, it only bends the path. It is also zero for motion parallel to \(\vec\Omega\).",
         dims=[("F", "m*omega*v")], check=chk_coriolis)
    def chk_restbody():
        m_, Om_, r_ = 2.0, 1.5, 0.8
        Omv = np.array([0, 0, Om_]); rv = np.array([r_, 0, 0])
        v_rot = -np.cross(Omv, rv)                                   # body at rest in the inertial frame
        cent = -m_*np.cross(Omv, np.cross(Omv, rv)); cor = -2*m_*np.cross(Omv, v_rot)
        ok(np.allclose(cent, [m_*Om_**2*r_, 0, 0])); ok(np.allclose(cor, [-2*m_*Om_**2*r_, 0, 0]))
        return ok(np.allclose(cent + cor, [-m_*Om_**2*r_, 0, 0]))
    card(NI, r"A body at rest in an inertial frame, at distance \(r\) from the axis of a frame rotating at \(\Omega\): in the rotating frame, what gives it the inward force for its circle?",
         r"Centrifugal \(m\Omega^2 r\) outward plus Coriolis \(2m\Omega^2 r\) inward: net \(m\Omega^2 r\) inward",
         r"In the rotating frame it goes around a circle at speed \(\Omega r\), so it needs a net inward \(m\Omega^2 r\). No real force acts on it at all.",
         dims=[("F", "m*omega**2*r")], check=chk_restbody)
    def chk_bucket():
        r_, g_, W_ = sp.symbols('r g Omega', positive=True)
        zf = sp.Function('z')
        # surface perpendicular to g_eff = (Omega^2 r, -g): slope dz/dr = Omega^2 r / g, z(0) = 0
        sol = sp.dsolve(sp.Eq(zf(r_).diff(r_), W_**2*r_/g_), zf(r_), ics={zf(0): 0}).rhs
        # and independently: the effective potential g z - Omega^2 r^2 / 2 is the same everywhere on the surface
        return z(sol - W_**2*r_**2/(2*g_)) and z(sp.diff(g_*sol - W_**2*r_**2/2, r_))
    card(NI, r"Water in a bucket spinning at a constant \(\Omega\) about its vertical axis: shape of the surface?",
         r"A parabola: \(z = \dfrac{\Omega^2 r^2}{2g}\) above the height at the center",
         r"In the rotating frame the water is at rest, so its surface is perpendicular to \(\vec g_{\text{eff}}\), which has an outward part \(\Omega^2 r\). The slope is \(\frac{dz}{dr} = \frac{\Omega^2 r}{g}\).",
         dims=[("x", "omega**2*r**2/g")], check=chk_bucket)
    def chk_earth_g():
        Om_, R_, g_ = 2*math.pi/86164.0, 6.371e6, 9.8
        frac = Om_**2*R_/g_
        return ok(0.0030 < frac < 0.0040, f"{frac}")
    card(NI, r"Rotating Earth: how does the centrifugal force change the measured \(g\) at the equator? At the poles?",
         r"Equator: smaller by \(\Omega^2 R\) (about 0.3%)<br>Poles: no change",
         r"The centrifugal force, \(m\Omega^2 r_\perp\), is largest at the equator, where it points straight up, and zero on the axis.",
         dims=[("a", "omega**2*r")], check=chk_earth_g)
    def chk_cor_north():
        lam = math.radians(45)
        Omv = np.array([0, math.cos(lam), math.sin(lam)])          # x east, y north, z up
        for v_ in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([-1.0, 0, 0])):
            F = -2*np.cross(Omv, v_)
            right = np.array([v_[1], -v_[0], 0])                    # horizontal right of the velocity
            ok(F@right > 0, "deflects right")
        return True
    card(NI, r"Northern hemisphere: which way does the Coriolis force deflect a body moving horizontally?",
         r"To the right of its motion (to the left in the southern hemisphere)",
         r"Only the vertical part of \(\vec\Omega\) gives a horizontal force on horizontal motion, and it points up in the north. The horizontal part of \(\vec\Omega\) gives only a small up-or-down force.",
         check=chk_cor_north)
    def chk_foucault():
        w0, Wz = 2.0, 0.05                                          # pendulum frequency, vertical part of Omega
        def f(_t, y):
            x, y_, vx, vy = y
            return [vx, vy, -w0**2*x + 2*Wz*vy, -w0**2*y_ - 2*Wz*vx]
        Tend = 30.0
        sol = solve_ivp(f, [0, Tend], [1.0, 0, 0, 0], rtol=1e-11, atol=1e-13, dense_output=True)
        ts = np.linspace(Tend - 2*math.pi/w0, Tend, 20001); xs, ys = sol.sol(ts)[0], sol.sol(ts)[1]
        i = np.argmax(xs**2 + ys**2); ang = math.atan2(ys[i], xs[i]) % math.pi
        expected = (-Wz*ts[i]) % math.pi                            # swing plane turns at -Wz (clockwise seen from above)
        diff_ = min(abs(ang - expected), math.pi - abs(ang - expected))
        return ok(diff_ < 2e-3, f"{ang} vs {expected}")
    card(NI, r"Foucault pendulum at latitude \(\lambda\): how fast does its swing plane turn?",
         r"At \(\Omega\sin\lambda\): one full turn a day at a pole, no turning at the equator",
         r"Only the vertical part of Earth's rotation, \(\Omega\sin\lambda\), bends the swing sideways (through the Coriolis force).",
         dims=[("omega", "omega*sin(th)")], check=chk_foucault)
    def chk_tides():
        G_, Mm, D_, R_ = 1.0, 1.0, 60.0, 1.0
        a_c = G_*Mm/D_**2                                           # Earth's centre falls toward the Moon (+x)
        near = G_*Mm/(D_ - R_)**2 - a_c; far = G_*Mm/(D_ + R_)**2 - a_c
        return ok(near > 0 and far < 0, "near side pulled toward Moon relative to centre, far side away")
    card(NI, r"Why does the Moon raise TWO tidal bulges, one facing it and one on the opposite side?",
         r"Tides come from the DIFFERENCE between the Moon's pull at each point and at Earth's center",
         r"The whole Earth falls toward the Moon. The near side is pulled more than the center and the far side less, so both sides stretch away from the center.",
         check=chk_tides)

    # =====================================================================
    # (3) NEW subdeck 23: central forces and orbits (K&K ch. 10)
    # =====================================================================
    m1_, m2_ = sp.symbols('m1 m2', positive=True)
    def chk_reduced():
        F = sp.Symbol('F')
        a1, a2 = F/m1_, -F/m2_                                     # F = force on 1 from 2
        mu_ = m1_*m2_/(m1_ + m2_)
        return z(mu_*(a1 - a2) - F)
    card(CF, r"Two bodies that interact only with each other: how do you reduce it to a one-body problem?",
         r"Relative coordinate \(\vec r = \vec r_1 - \vec r_2\): \(\mu\ddot{\vec r} = \vec F\), with \(\mu = \dfrac{m_1m_2}{m_1 + m_2}\)",
         r"\(\vec F\) is the force on body 1 from body 2, and \(\mu\) is called the reduced mass. The CM moves at constant velocity, so only \(\vec r\) needs solving.",
         dims=[("m", "m*m/(m + m)")], check=chk_reduced)
    def chk_red_limit():
        for r_ in (10.0, 1e3, 1e6):
            mu_ = 1.0*r_/(1.0 + r_)
            ok(mu_ < 1.0 and abs(mu_ - 1/(1 + 1/r_)) < 1e-12)
        return True
    card(CF, r"Reduced mass when one body is much heavier, \(m_2 \gg m_1\)?",
         r"\(\mu \approx m_1\), slightly less",
         r"\(\mu = \frac{m_1}{1 + m_1/m_2}\). That's why a planet can be treated as orbiting a fixed Sun.", check=chk_red_limit)

    def orbit(U_p, r0, v0, T, n=20001):
        # planar motion of mu = 1 in a central potential U(r), force = -U'(r) r_hat
        def f(_t, y):
            x, y_, vx, vy = y; r_ = math.hypot(x, y_); Fr = -U_p(r_)
            return [vx, vy, Fr*x/r_, Fr*y_/r_]
        sol = solve_ivp(f, [0, T], [r0, 0, 0, v0], rtol=1e-11, atol=1e-13, dense_output=True)
        ts = np.linspace(0, T, n); return ts, sol.sol(ts)
    def chk_conserved():
        U = lambda r_: -1/r_**1.5; Up = lambda r_: 1.5/r_**2.5
        ts, (x, y, vx, vy) = orbit(Up, 1.0, 0.9, 30.0)
        r_ = np.hypot(x, y); L = x*vy - y*vx; E = 0.5*(vx**2 + vy**2) + U(r_)
        return ok(np.ptp(L) < 1e-8 and np.ptp(E) < 1e-8)
    card(CF, r"Central force \(f(r)\hat r\): which two quantities are conserved?",
         r"Angular momentum \(\vec L\) about the force center, and the energy \(E\)",
         r"\(\vec r\times f(r)\hat r = 0\): no torque about the center. And \(f(r)\hat r\) is conservative, with \(U(r) = -\int f(r)\,dr\).",
         check=chk_conserved)
    def chk_plane():
        def f(_t, y):
            r_ = np.linalg.norm(y[:3]); return list(y[3:]) + list(-y[:3]/r_**3)
        y0 = [1.0, 0.2, -0.3, 0.1, 0.8, 0.4]
        sol = solve_ivp(f, [0, 20], y0, rtol=1e-11, atol=1e-13, dense_output=True)
        L0 = np.cross(y0[:3], y0[3:])
        return ok(max(abs(np.dot(sol.sol(s)[:3], L0)) for s in np.linspace(0, 20, 500)) < 1e-8)
    card(CF, r"Why does motion under a central force stay in one plane?",
         r"\(\vec L = \vec r\times\vec p\) is constant, and \(\vec r\) is always perpendicular to it",
         r"So the body never leaves the plane through the force center perpendicular to \(\vec L\).", check=chk_plane)
    def chk_Er():
        rf, thf = sp.Function('r')(t), sp.Function('theta')(t); mu_, L_ = sp.symbols('mu L', positive=True)
        x, y = rf*sp.cos(thf), rf*sp.sin(thf)
        K = mu_/2*(x.diff(t)**2 + y.diff(t)**2)
        K = sp.simplify(K.subs(thf.diff(t), L_/(mu_*rf**2)))
        return z(K - (mu_*rf.diff(t)**2/2 + L_**2/(2*mu_*rf**2)))
    card(CF, r"Energy of a central-force orbit written with \(r\) and \(\dot r\) only?",
         r"\(E = \tfrac12\mu\dot r^2 + \dfrac{L^2}{2\mu r^2} + U(r)\)",
         r"The kinetic energy is \(\frac12\mu(\dot r^2 + r^2\dot\theta^2)\), and \(\dot\theta = \frac{L}{\mu r^2}\). So the sideways part becomes a function of \(r\) alone.",
         dims=[("E", "m*rd**2"), ("E", "Lang**2/(m*r**2)")], check=chk_Er)
    card(CF, r"Effective potential \(U_{\text{eff}}(r)\) of a central-force problem?",
         r"\(U_{\text{eff}} = U(r) + \dfrac{L^2}{2\mu r^2}\)",
         r"With it the radial motion is a 1D problem: \(E = \frac12\mu\dot r^2 + U_{\text{eff}}(r)\). The \(\frac{L^2}{2\mu r^2}\) term (the centrifugal barrier) keeps an orbit with \(L \neq 0\) away from \(r = 0\).",
         dims=[("E", "Lang**2/(m*r**2)")], check=chk_Er)
    def chk_turning():
        U = lambda r_: -1/r_; Up = lambda r_: 1/r_**2
        ts, (x, y, vx, vy) = orbit(Up, 1.0, 1.2, 40.0, 200001)
        r_ = np.hypot(x, y); L = 1.0*1.2; E = 0.5*1.2**2 - 1.0
        Ueff = lambda rr: U(rr) + L**2/(2*rr**2)
        return ok(abs(Ueff(r_.min()) - E) < 1e-6 and abs(Ueff(r_.max()) - E) < 1e-6)
    card(CF, r"Orbit with energy \(E\): how do you find its nearest and farthest distances?",
         r"They are the turning points, where \(U_{\text{eff}}(r) = E\)",
         r"There \(\dot r = 0\), so the velocity is purely sideways. Between them the orbit is allowed, where \(U_{\text{eff}} \le E\).",
         check=chk_turning)
    def chk_circ_cond():
        r_, L_, mu_, k_ = sp.symbols('r L mu k', positive=True)
        Ueff = -k_/r_ + L_**2/(2*mu_*r_**2)
        r0 = sp.solve(sp.diff(Ueff, r_), r_)[0]
        return ok(sp.simplify(sp.diff(Ueff, r_, 2).subs(r_, r0)) > 0) and z(r0 - L_**2/(mu_*k_))
    card(CF, r"Circular orbit of radius \(r_0\): condition on \(U_{\text{eff}}\)?",
         r"\(U_{\text{eff}}'(r_0) = 0\) and \(E = U_{\text{eff}}(r_0)\); stable if \(r_0\) is a minimum",
         r"\(\dot r\) must stay 0, which needs zero radial \"force\" \(-U_{\text{eff}}'\). At a minimum a small push only makes \(r\) oscillate.",
         check=chk_circ_cond)
    def chk_vcirc():
        G_, M_, r_ = 1.0, 3.0, 2.0
        v = math.sqrt(G_*M_/r_)
        ts, (x, y, vx, vy) = orbit(lambda rr: G_*M_/rr**2, r_, v, 30.0)
        return ok(np.ptp(np.hypot(x, y)) < 1e-7)
    card(CF, r"Speed of a circular orbit of radius \(r\) around a mass \(M\) (with \(M \gg m\))?",
         r"\(v = \sqrt{\dfrac{GM}{r}}\)",
         r"Gravity supplies the centripetal force: \(\frac{GMm}{r^2} = \frac{mv^2}{r}\). The mass \(m\) cancels.",
         dims=[("v", "sqrt(G*m/r)")], extra={'G': (-1, 3, -2)}, check=chk_vcirc)
    def chk_Ecirc():
        G_, M_, m_, r_ = sp.symbols('G M m r', positive=True)
        v2 = G_*M_/r_; K = m_*v2/2; U = -G_*M_*m_/r_
        return z(K - G_*M_*m_/(2*r_)) and z(K + U + G_*M_*m_/(2*r_))
    card(CF, r"Circular orbit under gravity: kinetic, potential and total energy?",
         r"\(K = \dfrac{GMm}{2r}\), \(U = -\dfrac{GMm}{r}\), \(E = -\dfrac{GMm}{2r}\)",
         r"So \(K = -\frac12 U\) and \(E = -K\). A bound orbit has negative total energy.",
         dims=[("E", "G*m*m/r")], extra={'G': (-1, 3, -2)}, check=chk_Ecirc)
    def ecc(E, L, k_=1.0, mu_=1.0): return math.sqrt(1 + 2*E*L**2/(mu_*k_**2))
    def chk_shape():
        # launch from r = 1 sideways with different speeds; U = -1/r
        for v_, kind in ((1.2, 'ellipse'), (math.sqrt(2), 'parabola'), (1.7, 'hyperbola')):
            E = 0.5*v_**2 - 1.0; e_ = ecc(E, v_)
            if kind == 'ellipse': ok(E < 0 and e_ < 1)
            if kind == 'parabola': ok(abs(E) < 1e-12 and abs(e_ - 1) < 1e-6)
            if kind == 'hyperbola': ok(E > 0 and e_ > 1)
        ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, 1.7, 40.0)
        return ok(np.hypot(x, y)[-1] > 20)      # E > 0 escapes
    card(CF, r"Orbit under gravity: what decides whether it is an ellipse, a parabola or a hyperbola?",
         r"The energy: \(E \lt 0\) ellipse (a circle at the bottom of \(U_{\text{eff}}\)), \(E = 0\) parabola, \(E \gt 0\) hyperbola",
         r"With \(E \lt 0\) the body is trapped between two turning points. With \(E \ge 0\) there is no far turning point, so it escapes.",
         check=chk_shape)
    def chk_orbit_eq():
        v_ = 1.25; L = v_; E = 0.5*v_**2 - 1.0; e_ = ecc(E, L); r0 = L**2/1.0
        ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, v_, 30.0)
        r_ = np.hypot(x, y); th_ = np.arctan2(y, x)              # start (r = 1) is the nearest point (v > circular)
        ok(np.max(np.abs(r_ - r0/(1 + e_*np.cos(th_)))) < 1e-6)
        ok(np.max(np.abs(r_ - r0/(1 - e_*np.cos(th_ - math.pi)))) < 1e-6)     # K&K's form, theta from the far point
        return True
    card(CF, r"Kepler orbit (\(U = -\dfrac{k}{r}\)): equation of the orbit?",
         r"\(r = \dfrac{r_0}{1 + \epsilon\cos\theta}\), with \(r_0 = \dfrac{L^2}{\mu k}\) and \(\theta\) measured from the nearest point",
         r"K&K writes \(1 - \epsilon\cos\theta\): the same orbit with \(\theta\) measured from the far point instead. For gravity, \(k = GMm\).",
         check=chk_orbit_eq)
    def chk_ecc():
        for v_ in (1.05, 1.3):
            L = v_; E = 0.5*v_**2 - 1.0
            ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, v_, 60.0, 200001)
            r_ = np.hypot(x, y); e_sim = (r_.max() - r_.min())/(r_.max() + r_.min())
            close(e_sim, ecc(E, L), 1e-6)
        return True
    card(CF, r"Kepler orbit: eccentricity \(\epsilon\) in terms of the energy and angular momentum?",
         r"\(\epsilon = \sqrt{1 + \dfrac{2EL^2}{\mu k^2}}\)",
         r"It comes from the two turning points of \(U_{\text{eff}}\). The lowest allowed \(E\) for a given \(L\), the bottom of \(U_{\text{eff}}\), gives \(\epsilon = 0\): a circle.",
         dims=[("1", "E*Lang**2/(m*(E*r)**2)")], check=chk_ecc)
    card(CF, r"Kepler's first law?",
         r"Planets move on ellipses with the Sun at one focus",
         r"It is the bound (\(E \lt 0\)) solution for a \(\frac{1}{r^2}\) force. Strictly, the Sun also moves a little around the common CM.")
    def chk_areal():
        rf, thf = sp.Function('r')(t), sp.Function('theta')(t); mu_ = sp.Symbol('mu', positive=True)
        x, y = rf*sp.cos(thf), rf*sp.sin(thf)
        Lz = mu_*(x*y.diff(t) - y*x.diff(t))
        dA = rf**2*thf.diff(t)/2
        return z(dA - Lz/(2*mu_))
    card(CF, r"Kepler's second law, and why it holds?",
         r"Equal areas in equal times: \(\dfrac{dA}{dt} = \dfrac{L}{2\mu}\), a constant",
         r"In a time \(dt\) the radius sweeps a thin triangle of area \(\frac12 r^2\,d\theta\), and \(r^2\dot\theta = \frac{L}{\mu}\). It holds for ANY central force.",
         check=chk_areal)
    def chk_kepler3():
        G_, M_, m_ = 1.0, 5.0, 1.0
        # full two-body simulation (both move) from rest-frame CM, elliptical orbit
        def f(_t, y):
            d_ = y[0:2] - y[2:4]; r3 = np.linalg.norm(d_)**3
            return list(y[4:6]) + list(y[6:8]) + list(-G_*M_*d_/r3) + list(G_*m_*d_/r3)
        vrel = 1.3*math.sqrt(G_*(M_ + m_)/1.0)
        y0 = [M_/(M_ + m_), 0, -m_/(M_ + m_), 0, 0, vrel*M_/(M_ + m_), 0, -vrel*m_/(M_ + m_)]
        ang = lambda _t, y: (y[1] - y[3]); ang.direction = 1
        sol = solve_ivp(f, [0, 200], y0, events=ang, rtol=1e-11, atol=1e-13, dense_output=True)
        T = np.diff(sol.t_events[0])[0]
        ss = np.linspace(0, T, 20001); dd = sol.sol(ss)[0:2] - sol.sol(ss)[2:4]; rr = np.hypot(*dd)
        a_ = (rr.max() + rr.min())/2
        return close(T**2, 4*math.pi**2*a_**3/(G_*(M_ + m_)), 1e-6)
    card(CF, r"Kepler's third law?",
         r"\(T^2 = \dfrac{4\pi^2}{G(M + m)}\,a^3\), \(a\) = semi-major axis",
         r"For \(m \ll M\) it's \(T^2 \propto a^3\) with the same constant for every planet. Quick check with a circle: \(v = \frac{2\pi a}{T} = \sqrt{\frac{GM}{a}}\).",
         dims=[("t**2", "r**3/(G*m)")], extra={'G': (-1, 3, -2)}, check=chk_kepler3)
    def chk_E_a():
        for v_ in (1.1, 1.3):
            E = 0.5*v_**2 - 1.0
            ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, v_, 80.0, 200001)
            r_ = np.hypot(x, y); a_ = (r_.max() + r_.min())/2
            close(E, -1.0/(2*a_), 1e-6)                          # GMm = 1
        return True
    card(CF, r"Energy of an elliptical orbit with semi-major axis \(a\) (gravity, \(m \ll M\))?",
         r"\(E = -\dfrac{GMm}{2a}\)",
         r"It depends only on \(a\), not on how stretched the ellipse is. For a circle \(a = r\), giving \(-\frac{GMm}{2r}\).",
         dims=[("E", "G*m*m/r")], extra={'G': (-1, 3, -2)}, check=chk_E_a)
    def chk_semimajor():
        ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, 1.3, 80.0, 200001)
        r_ = np.hypot(x, y); i = np.argmax(r_)
        major = np.hypot(x[i] - 1.0, y[i] - 0.0)                  # nearest point (1,0) to farthest point
        return close(major/2, (r_.min() + r_.max())/2, 1e-6)
    card(CF, r"Ellipse with nearest and farthest distances \(r_{\min}\), \(r_{\max}\) from the focus: semi-major axis?",
         r"\(a = \dfrac{r_{\min} + r_{\max}}{2}\)",
         r"The major axis runs from the nearest point to the farthest one, passing through the focus.", check=chk_semimajor)
    def chk_vminmax():
        ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, 1.3, 80.0, 200001)
        r_ = np.hypot(x, y); s_ = np.hypot(vx, vy); i, j = np.argmin(r_), np.argmax(r_)
        return close(r_[i]*s_[i], r_[j]*s_[j], 1e-6)
    card(CF, r"Orbit: how do the speeds at the nearest and farthest points compare?",
         r"\(r_{\min}v_{\max} = r_{\max}v_{\min}\)",
         r"At both points \(\vec v\perp\vec r\), so there \(L = \mu r v\), and \(L\) is conserved.",
         dims=[("r*v", "r*v")], check=chk_vminmax)
    def chk_radial_osc():
        r_, L_, mu_, k_ = sp.symbols('r L mu k', positive=True)
        Ueff = -k_/r_ + L_**2/(2*mu_*r_**2); r0 = L_**2/(mu_*k_)
        wr2 = sp.diff(Ueff, r_, 2).subs(r_, r0)/mu_
        thdot = L_/(mu_*r0**2)
        return z(wr2 - thdot**2)
    card(CF, r"Small radial oscillations about a circular orbit at \(r_0\): their frequency?",
         r"\(\omega_r = \sqrt{\dfrac{U_{\text{eff}}''(r_0)}{\mu}}\)",
         r"The radial motion is 1D motion in \(U_{\text{eff}}\), so the small-oscillation rule applies at its minimum. For gravity \(\omega_r\) equals the orbital \(\dot\theta\), so the slightly perturbed orbit closes: an ellipse.",
         dims=[("omega**2", "E/r**2/m")], check=chk_radial_osc)
    def chk_burn():
        v_c = 1.0; ts, (x, y, vx, vy) = orbit(lambda rr: 1/rr**2, 1.0, 1.1*v_c, 60.0, 200001)
        r_ = np.hypot(x, y)
        return ok(abs(r_.min() - 1.0) < 1e-6 and r_.max() > 1.2 and (0.5*1.1**2 - 1.0) > (0.5 - 1.0))
    card(CF, r"Satellite in a circular orbit fires its engine briefly forward (speeding up): what happens to the orbit?",
         r"It becomes an ellipse whose nearest point is where the engine fired; \(E\) and \(a\) grow",
         r"Right after the burn \(\vec v\) is still perpendicular to \(\vec r\), so that point is a turning point. With more than circular speed, it is the nearest one.",
         check=chk_burn)
