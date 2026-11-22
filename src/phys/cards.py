# Physics 1 (Mechanics) cards.
# card(sub, front, back, why, dims=[(lhs, rhs), ...], check=callable, extra=dims overrides)
# dims: strings evaluated with dimension objects -> both sides must have equal units, and
#       every + / - and every sin/cos/exp argument must be consistent.
# check: an INDEPENDENT derivation (sympy / numeric simulation) that the card is true.
import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad

cards = []
def card(sub, front, back, why="", dims=None, check=None, extra=None):
    fx = lambda s: s.replace('\\"', '"')
    import re as _re
    def lt(s): return _re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '\\)', s)
    front, back, why = lt(fx(front)), lt(fx(back)), lt(fx(why))
    cards.append(dict(sub=sub, front=front, back=back, why=why, dims=dims or [], check=check, extra=extra or {}))

AHEAD = " (ahead of lectures)"
def z(e):  # assert sympy expression simplifies to zero
    assert sp.simplify(sp.expand(e)) == 0, f"not zero: {sp.simplify(e)}"
    return True
def numeq(e1, e2, syms, n=40, seed=3):
    import random; rnd = random.Random(seed)
    f1 = sp.lambdify(syms, e1, 'math'); f2 = sp.lambdify(syms, e2, 'math')
    for _ in range(n):
        vals = [rnd.uniform(0.1, 1.2) for _ in syms]
        a_, b_ = f1(*vals), f2(*vals)
        assert abs(a_ - b_) < 1e-9 * max(1, abs(b_)), f"{a_} != {b_} at {vals}"
    return True
def close(a, b, tol=1e-6):
    assert abs(a - b) <= tol * max(1, abs(b)), f"{a} != {b}"
    return True

t, g, m, M, k, a, v0, x0, R, r, th, al, mu = sp.symbols('t g m M k a v0 x0 R r theta alpha mu', positive=True)
m1, m2, m3 = sp.symbols('m1 m2 m3', positive=True)

# =====================================================================
S = "00 How to solve problems (course sheet)"
card(S, r"The 5 steps for solving a physics exercise (course sheet)?",
     r"1 Picture → 2 Data → 3 Equations → 4 Solve → 5 Check",
     r"The sheet says the goal is practicing physics principles and math, not the final number.")
card(S, r"Step 1 (mental picture): what does it include?",
     r"What's described, which laws apply, a sketch of bodies and forces, a rough guess of the answer")
card(S, r"Step 2 (data): besides what's given and what's unknown, what else do you look for?",
     r"Data that isn't stated outright but follows from the description",
     r"Example: \"starts from rest\" means \(v_0 = 0\); \"ideal pulley\" means the same \(T\) on both sides.")
card(S, r"Step 3 (equations): two things to verify after writing them?",
     r"Number of equations = number of unknowns, and the units match",
     r"Also: pick coordinates that make the equations as simple as possible. Simpler equations, fewer mistakes.")
card(S, r"Step 4 (solve): what if you get more than one solution?",
     r"Pick the one that fits the conditions of the problem",
     r"Example: a quadratic for time can give a negative root; it's thrown away.")
card(S, r"Step 5 (check): the four checks?",
     r"Units, makes sense, limiting cases, matches your step-1 estimate",
     r"If it doesn't match the estimate, find out why.")

# =====================================================================
S = "01 Kinematics basics"
card(S, r"Position vector \(\vec r\)?", r"The vector from the origin to the body: \(\vec r = x\hat\imath + y\hat\jmath + z\hat k\)",
     r"It depends on where you put the origin.")
card(S, r"Displacement \(\Delta\vec r\)?", r"\(\Delta\vec r = \vec r_f - \vec r_i\)", r"The vector from the start point to the end point.",
     dims=[("dr", "r - r")])
card(S, r"Does displacement depend on where you put the origin?", r"No",
     r"Shift the origin by \(\vec R\): \((\vec r_f-\vec R)-(\vec r_i-\vec R) = \vec r_f-\vec r_i\). The \(\vec R\) cancels.",
     check=lambda: z((sp.Symbol('rf') - R) - (sp.Symbol('ri') - R) - (sp.Symbol('rf') - sp.Symbol('ri'))))
card(S, r"Distance (path length) vs displacement?", r"Distance: total length of the path (scalar, ≥ 0). Displacement: vector from start to end.")
card(S, r"Which is bigger: the distance traveled or \(|\Delta\vec r|\)?", r"Distance ≥ \(|\Delta\vec r|\)",
     r"A straight line is the shortest path between two points. Equal only for straight-line motion without turning back.")
card(S, r"Velocity (definition)?", r"\(\vec v = \dfrac{d\vec r}{dt} = \dot{\vec r}\)", dims=[("v", "r/t")])
card(S, r"Acceleration (definition)?", r"\(\vec a = \dfrac{d\vec v}{dt} = \ddot{\vec r}\)", dims=[("a", "v/t"), ("a", "r/t**2")])
card(S, r"Speed vs velocity?", r"Speed \(= |\vec v|\), a scalar ≥ 0. Velocity is a vector.")
card(S, r"\(\vec v(t)\) from \(\vec a(t)\)?", r"\(\vec v(t) = \vec v_0 + \displaystyle\int_0^t \vec a(t')\,dt'\)",
     dims=[("v", "v0 + a*t")])
card(S, r"\(\vec r(t)\) from \(\vec v(t)\)?", r"\(\vec r(t) = \vec r_0 + \displaystyle\int_0^t \vec v(t')\,dt'\)",
     dims=[("r", "r0 + v*t")])
card(S, r"Going from \(\vec a(t)\) to \(\vec r(t)\): how many initial conditions are needed?", r"Two: position and velocity at some time",
     r"Each of the two integrations adds an unknown constant.")
card(S, r"Distance traveled (path length) from the velocity?", r"\(s = \displaystyle\int_{t_1}^{t_2} |\vec v|\,dt\)",
     r"In a tiny time \(dt\) the body covers \(ds = |\vec v|\,dt\). Add up all the pieces.",
     dims=[("s", "v*t")],
     check=lambda: close(quad(lambda tt: math.hypot(-2.0*math.sin(tt), 2.0*math.cos(tt)), 0, math.pi)[0], 2.0*math.pi))  # half circle R=2
card(S, r"Average velocity?", r"\(\vec v_{\text{avg}} = \dfrac{\Delta\vec r}{\Delta t}\)", r"It uses the displacement, not the distance.",
     dims=[("v", "dr/t")])
card(S, r"In 1D, the velocity is the slope of which graph?", r"\(x(t)\)", r"Because \(v = dx/dt\).")
card(S, r"In 1D, what does the area under \(v(t)\) give?", r"The displacement \(\Delta x\)", r"Because \(\Delta x = \int_{t_1}^{t_2} v\,dt\) between two times. (Area below the axis counts as negative.)")
card(S, r"In 1D, the acceleration is the slope of which graph?", r"\(v(t)\)", r"Because \(a = dv/dt\).")

# =====================================================================
S = "02 Constant acceleration and projectiles"
def chk_const_a():
    v = sp.integrate(a, (t, 0, t)) + v0
    x = sp.integrate(v, (t, 0, t)) + x0
    return z(v - (v0 + a*t)) and z(x - (x0 + v0*t + a*t**2/2))
card(S, r"Constant \(\vec a\): \(\vec v(t)\)?", r"\(\vec v = \vec v_0 + \vec a\,t\)", "", dims=[("v", "v0 + a*t")], check=chk_const_a)
card(S, r"Constant \(\vec a\): \(\vec r(t)\)?", r"\(\vec r = \vec r_0 + \vec v_0 t + \tfrac12\vec a t^2\)", "", dims=[("r", "r0 + v0*t + a*t**2/2")], check=chk_const_a)
def chk_v2():
    v = v0 + a*t; x = x0 + v0*t + a*t**2/2
    return z(v**2 - (v0**2 + 2*a*(x - x0)))
card(S, r"Constant \(a\), 1D, without time: \(v^2 = \;?\)", r"\(v^2 = v_0^2 + 2a\,(x - x_0)\)",
     r"Eliminate \(t\) between \(v(t)\) and \(x(t)\).", dims=[("v**2", "v0**2 + a*x")], check=chk_v2)
def chk_avg():
    v = v0 + a*t; x = x0 + v0*t + a*t**2/2
    return z((x - x0) - (v0 + v)/2*t)
card(S, r"Constant \(a\): displacement using the start and end velocities?", r"\(\Delta x = \dfrac{v_0 + v}{2}\,t\)",
     r"Only for constant \(a\): then \(v\) changes linearly, so its average is the midpoint.", dims=[("x", "(v0 + v)*t")], check=chk_avg)
card(S, r"Why can a 2D projectile be solved as two separate 1D problems?", r"Each component of \(\vec a\) only changes the same component of \(\vec v\)",
     r"A vector equation holds separately for each axis.")
card(S, r"Projectile without air resistance (\(y\) up): \(a_x\) and \(a_y\)?", r"\(a_x = 0,\quad a_y = -g\)")
card(S, r"Launched at speed \(v_0\), angle \(\theta\) above the horizontal: \(v_{0x}\) and \(v_{0y}\)?", r"\(v_{0x} = v_0\cos\theta\)<br>\(v_{0y} = v_0\sin\theta\)",
     r"\(\theta\) is measured from the horizontal, so the horizontal side is adjacent to it: cos.", dims=[("v", "v0*cos(th)")])
card(S, r"Projectile at the top of its path: which velocity component is zero?", r"\(v_y = 0\) (\(v_x\) is not zero)")
th_ = sp.symbols('theta_', positive=True)
def proj():
    vy = v0*sp.sin(th_) - g*t; y = v0*sp.sin(th_)*t - g*t**2/2; xx = v0*sp.cos(th_)*t
    return vy, y, xx
card(S, r"Projectile (no air): how do you find the time to reach the top?", r"Set \(v_y = v_{0y} - gt = 0\) and solve for \(t\)", r"At the top it stops rising for an instant, so only \(v_y\) is zero.")
card(S, r"Projectile (no air): how do you find the max height?", r"Put the time to the top into \(y(t)\)", r"Or use \(v_y^2 = v_{0y}^2 - 2g\,\Delta y\) with \(v_y = 0\): no time needed.")
card(S, r"Projectile (no air): how do you find the time of flight?", r"Set \(y(t)\) equal to the landing height and solve for \(t\)", r"Keep the root that makes sense (\(t \gt 0\), after launch). On level ground it's twice the time to the top.")
card(S, r"Projectile (no air): how do you find where it lands?", r"Get the flight time from \(y(t)\), then put it into \(x(t)\)", r"\(x\) and \(y\) share the same \(t\): \(y\) tells you WHEN it lands, \(x\) tells you WHERE.")
card(S, r"Why is \(45^\circ\) the best launch angle on level ground (no air)?", r"The distance is proportional to \(\sin\theta\cos\theta = \tfrac12\sin 2\theta\), largest at \(45^\circ\)", r"A steeper launch gives more flight time but less horizontal speed; \(45^\circ\) balances the two.",
     check=lambda: close(max(range(1, 90), key=lambda d: math.sin(math.radians(d))*math.cos(math.radians(d))), 45))
card(S, r"Projectile landing higher or lower than it started: what changes in the method?", r"Only the landing condition: set \(y(t)\) equal to the new height", r"There's no shortcut formula for this case, so always working from \(x(t)\) and \(y(t)\) is the safe habit.")
card(S, r"Shape of a projectile's path (no air)?", r"A parabola (a vertical line if \(v_{0x} = 0\))", r"\(x\) is linear in \(t\) and \(y\) is quadratic in \(t\), so \(y\) is quadratic in \(x\).")
card(S, r"Two bodies launched together from the same point with the same \(v_{0y}\): their separation?", r"Purely horizontal", r"They have the same \(y(t)\), so only \(x\) differs.")
def chk_drag_v():
    kk = sp.Symbol('k', positive=True); vf = sp.Function('v')
    sol = sp.dsolve(sp.Eq(vf(t).diff(t), -g - kk*vf(t)), vf(t), ics={vf(0): 0}).rhs
    return z(sol - (-(g/kk)*(1 - sp.exp(-kk*t))))
card(S, r"Linear drag \(a = -g - kv\) (\(y\) up): terminal velocity?", r"\(v_t = -\dfrac{g}{k}\)", r"Terminal velocity means \(a = 0\). Negative because the body moves down.",
     dims=[("v", "g/kd")], check=lambda: z(sp.solve(-g - k*sp.Symbol('v'), sp.Symbol('v'))[0] + g/k))
card(S, r"Dropped from rest with \(a = -g - kv\): \(v(t)\)?", r"\(v(t) = -\dfrac{g}{k}\left(1 - e^{-kt}\right)\)",
     r"Starts at 0 and approaches \(-g/k\) for large \(t\).", dims=[("v", "g/kd*(1 - exp(-kd*t))")], check=chk_drag_v)
card(S, r"Units of \(k\) in \(a = -g - kv\)?", r"\(\mathrm{s^{-1}}\)", r"\(kv\) must be an acceleration.", dims=[("kd*v", "a")])

# =====================================================================
S = "03 Polar coordinates"
TH = sp.Function('theta')(t); RR = sp.Function('r')(t)
ih = sp.Matrix([1, 0]); jh = sp.Matrix([0, 1])
rh = sp.cos(TH)*ih + sp.sin(TH)*jh; thh = -sp.sin(TH)*ih + sp.cos(TH)*jh
def vz(V): return all(sp.simplify(c) == 0 for c in V) or (_ for _ in ()).throw(AssertionError(str(sp.simplify(V))))
card(S, r"\(x, y\) from polar \(r, \theta\)?", r"\(x = r\cos\theta,\quad y = r\sin\theta\)", dims=[("x", "r*cos(th)")])
card(S, r"\(r\) from \(x, y\)?", r"\(r = \sqrt{x^2 + y^2}\)", dims=[("r", "sqrt(x**2 + y**2)")])
card(S, r"\(\theta\) from \(x, y\)?", r"\(\tan\theta = y/x\), then pick the quadrant from the signs of \(x, y\)",
     r"\(\arctan(y/x)\) alone only gives angles between \(-\frac{\pi}{2}\) and \(\frac{\pi}{2}\); it can't tell \((x,y)\) from \((-x,-y)\).")
card(S, r"\(\hat r\) in Cartesian components?", r"\(\hat r = \cos\theta\,\hat\imath + \sin\theta\,\hat\jmath\)", r"A unit vector pointing from the origin toward the body.")
card(S, r"\(\hat\theta\) in Cartesian components?", r"\(\hat\theta = -\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath\)", r"\(\hat r\) rotated by \(+90^\circ\) (direction of increasing \(\theta\)).",
     check=lambda: vz(sp.Matrix([[0, -1], [1, 0]])*rh - thh))
card(S, r"\(\hat\imath\) in terms of \(\hat r, \hat\theta\)?", r"\(\hat\imath = \cos\theta\,\hat r - \sin\theta\,\hat\theta\)", check=lambda: vz(sp.cos(TH)*rh - sp.sin(TH)*thh - ih))
card(S, r"\(\hat\jmath\) in terms of \(\hat r, \hat\theta\)?", r"\(\hat\jmath = \sin\theta\,\hat r + \cos\theta\,\hat\theta\)", check=lambda: vz(sp.sin(TH)*rh + sp.cos(TH)*thh - jh))
card(S, r"Why do \(\hat r, \hat\theta\) change with time while \(\hat\imath, \hat\jmath\) don't?", r"Their directions depend on \(\theta\), which changes as the body moves")
card(S, r"\(\dfrac{d\hat r}{dt} = \;?\)", r"\(\dot\theta\,\hat\theta\)", "", dims=[("1/t", "thd")], check=lambda: vz(rh.diff(t) - TH.diff(t)*thh))
card(S, r"\(\dfrac{d\hat\theta}{dt} = \;?\)", r"\(-\dot\theta\,\hat r\)", "", dims=[("1/t", "thd")], check=lambda: vz(thh.diff(t) + TH.diff(t)*rh))
card(S, r"Derivative of a vector whose length stays constant: direction?", r"Perpendicular to the vector",
     r"\(\frac{d}{dt}(\vec A\cdot\vec A) = 2\vec A\cdot\frac{d\vec A}{dt} = 0\), since \(|\vec A|^2\) is constant.")
card(S, r"Time derivative of \(\vec A = A\hat A\): the two parts?", r"\(\dfrac{dA}{dt}\hat A + A\dfrac{d\hat A}{dt}\)", r"First part: change in length. Second part: change in direction (rotation).",
     check=lambda: vz((RR*rh).diff(t) - (RR.diff(t)*rh + RR*rh.diff(t))))
card(S, r"Position vector in polar coordinates?", r"\(\vec r = r\,\hat r\) (no \(\hat\theta\) term)", r"\(\hat r\) already points at the body.",
     check=lambda: vz(RR*rh - sp.Matrix([RR*sp.cos(TH), RR*sp.sin(TH)])))
pos = sp.Matrix([RR*sp.cos(TH), RR*sp.sin(TH)])
card(S, r"Velocity in polar coordinates?", r"\(\vec v = \dot r\,\hat r + r\dot\theta\,\hat\theta\)", r"Differentiate \(r\hat r\) and use \(\dot{\hat r} = \dot\theta\hat\theta\).",
     dims=[("v", "rd + r*thd")], check=lambda: vz(pos.diff(t) - (RR.diff(t)*rh + RR*TH.diff(t)*thh)))
acc = pos.diff(t, 2)
card(S, r"Radial component of acceleration, \(a_r\)?", r"\(a_r = \ddot r - r\dot\theta^2\)", "",
     dims=[("a", "rdd - r*thd**2")], check=lambda: z(acc.dot(rh) - (RR.diff(t, 2) - RR*TH.diff(t)**2)))
card(S, r"Tangential component of acceleration, \(a_\theta\)?", r"\(a_\theta = r\ddot\theta + 2\dot r\dot\theta\)", "",
     dims=[("a", "r*thdd + rd*thd")], check=lambda: z(acc.dot(thh) - (RR*TH.diff(t, 2) + 2*RR.diff(t)*TH.diff(t))))
card(S, r"The \(-r\dot\theta^2\) term in \(a_r\) is called?", r"The centripetal acceleration (points inward)",
     r"It is negative, so it points toward the origin. (Centrifugal would point outward; that's a different idea.)")
card(S, r"The \(2\dot r\dot\theta\) term in \(a_\theta\) is called?", r"The Coriolis term", r"It appears when \(r\) and \(\theta\) change at the same time.")
card(S, r"Constant \(\dot r\) and constant \(\dot\theta\): is the acceleration zero?", r"No: \(a_r = -r\dot\theta^2,\ a_\theta = 2\dot r\dot\theta\)",
     r"Constant rates in polar coordinates are not constant velocity, because \(\hat r, \hat\theta\) rotate.",
     check=lambda: z(acc.subs({RR: 4*t + 1, TH: 2*t}).doit().dot(rh.subs(TH, 2*t)) + (4*t + 1)*4))
card(S, r"Angular velocity \(\omega\) and frequency \(f\)?", r"\(\omega = 2\pi f\)", r"One full turn is \(2\pi\) radians.", dims=[("omega", "f")])
card(S, r"Are radians a unit with dimensions?", r"No, radians are dimensionless", r"An angle in radians is arc length ÷ radius, a ratio of two lengths.")

# =====================================================================
S = "04 Relative velocity"
card(S, r"Body's velocity relative to the observer, via a moving system?", r"\(\vec v_{b\text{-}o} = \vec v_{b\text{-}s} + \vec v_{s\text{-}o}\)",
     r"Positions add (\(\vec r_{b\text{-}o} = \vec r_{b\text{-}s} + \vec r_{s\text{-}o}\)); differentiate.", dims=[("v", "v + v")])
card(S, r"Velocity of B as seen by A?", r"\(\vec v_{B/A} = \vec v_B - \vec v_A\)", r"Same rule: \(\vec v_B = \vec v_{B/A} + \vec v_A\).")
card(S, r"Train at 20 m/s; ball thrown forward at 5 m/s relative to the train. Speed seen from the platform?", r"25 m/s",
     check=lambda: close(5 + 20, 25))
card(S, r"Do two frames moving at constant velocity relative to each other measure the same acceleration?", r"Yes",
     r"They differ by a constant velocity, and its derivative is 0.")
card(S, r"Boat crossing a river of width \(b\), aiming straight across at speed \(v\) relative to the water. Crossing time?", r"\(t = b/v\)",
     r"The current is along the bank, perpendicular to the crossing, so it doesn't change the crossing time.", dims=[("t", "x/v")])
card(S, r"Same boat, uniform current \(u\): how far downstream does it land?", r"\(u\,b/v\)", r"Drift = current speed × crossing time.", dims=[("x", "u*x/v")])

# =====================================================================
S = "05 Newton's laws"
card(S, r"Newton's 1st law?", r"In an inertial frame, a body with zero net force keeps a constant velocity (or stays at rest)", r"In symbols: \(\sum\vec F = 0 \iff \vec a = 0\). It is what defines an inertial frame.")
card(S, r"Newton's 2nd law?", r"\(\sum\vec F = m\vec a\) (body of constant mass)", r"It holds in an inertial frame. \(\sum\vec F\) is the net force on that one body.", dims=[("F", "m*a")])
card(S, r"Newton's 3rd law?", r"\(\vec F_{ab} = -\vec F_{ba}\): equal size, opposite direction, acting on different bodies", r"One is the force of \(b\) on \(a\), the other of \(a\) on \(b\). Both are the same type of force (e.g. both gravity).")
card(S, r"Why don't a 3rd-law pair of forces cancel each other?", r"They act on different bodies", r"Only forces on the same body add up in that body's \(\sum\vec F\).")
card(S, r"Is the normal force the 3rd-law partner of a body's weight?", r"No", r"Weight's partner is the body pulling the Earth up. The normal force's partner is the body pushing on the surface.")
card(S, r"Constant velocity means there are no forces?", r"No: it means the net force is zero")
card(S, r"Newton's 2nd law is a vector equation, so in practice?", r"Write it separately for each axis")
card(S, r"Which forces go in a body's free-body diagram?", r"Only forces acting ON that body")
card(S, r"\(1\ \mathrm{N} = \;?\)", r"\(1\ \mathrm{kg\cdot m/s^2}\)", dims=[("F", "m*a")])
card(S, r"Weight (gravitational force near Earth)?", r"\(\vec F_g = m\vec g\): size \(mg\), pointing down", dims=[("F", "m*g")])
card(S, r"Mass vs weight?", r"Mass (kg) is a property of the body. Weight \(mg\) (N) is a force.")
card(S, r"What does a bathroom scale actually measure?", r"The normal force \(N\) (it shows \(N/g\) as \"mass\")")
def chk_elev(sign):
    N = sp.Symbol('N'); return z(sp.solve(N - m*g - sign*m*a, N)[0] - m*(g + sign*a))
card(S, r"Elevator accelerating UP at \(a\): normal force on a person?", r"\(N = m(g + a)\)", r"\(N - mg = ma\). The person feels heavier.",
     dims=[("F", "m*(g + a)")], check=lambda: chk_elev(1))
card(S, r"Elevator accelerating DOWN at \(a\): normal force?", r"\(N = m(g - a)\)", r"\(mg - N = ma\). The person feels lighter.",
     dims=[("F", "m*(g - a)")], check=lambda: chk_elev(-1))
card(S, r"Elevator moving at constant velocity (up or down): normal force?", r"\(N = mg\)", r"\(a = 0\), so the forces balance. Velocity doesn't matter, only acceleration.")
card(S, r"Elevator in free fall: what does the scale read?", r"0 (weightless)", r"\(a = g\) downward gives \(N = m(g - g) = 0\).")
card(S, r"Cable tension on an elevator (total mass \(M+m\)) accelerating up at \(a\)?", r"\(T = (M + m)(g + a)\)", r"Treat elevator + person as one body.",
     dims=[("F", "M*(g + a)")], check=lambda: z(sp.solve(sp.Symbol('T') - (M + m)*g - (M + m)*a, sp.Symbol('T'))[0] - (M + m)*(g + a)))
card(S, r"Which of \(x, v, a\) can change suddenly (jump)?", r"Only \(a\)", r"Forces can switch on instantly. \(v\) and \(x\) are integrals of \(a\), so they change continuously.")
card(S, r"Hanging mass in a vehicle accelerating at \(a\): rope angle from the vertical?", r"\(\tan\theta = a/g\)",
     r"Vertical: \(T\cos\theta = mg\); horizontal: \(T\sin\theta = ma\). Divide the two.",
     check=lambda: numeq(sp.solve([sp.Symbol('T')*sp.cos(th) - m*g, sp.Symbol('T')*sp.sin(th) - m*a], [sp.Symbol('T'), th], dict=True)[0][th], sp.atan(a/g), [a, g]))
card(S, r"Same hanging mass: rope tension?", r"\(T = m\sqrt{a^2 + g^2}\)", r"The rope supplies both \(mg\) up and \(ma\) forward; they are perpendicular.",
     dims=[("F", "m*sqrt(a**2 + g**2)")], check=lambda: z(sp.sqrt((m*g)**2 + (m*a)**2) - m*sp.sqrt(a**2 + g**2)))

# =====================================================================
S = "06 Forces"
card(S, r"Normal force: direction?", r"Perpendicular to the surface, pushing away from it")
card(S, r"Normal force: size?", r"Whatever keeps the body from going into the surface (not always \(mg\))", r"You find it from Newton's 2nd law on the perpendicular axis.")
card(S, r"Block on a slope of angle \(\alpha\) (no acceleration perpendicular to it): \(N\)?", r"\(N = mg\cos\alpha\)",
     r"Perpendicular to the slope: \(N - mg\cos\alpha = 0\) (when no other force has a perpendicular part).", dims=[("F", "m*g*cos(al)")])
card(S, r"Gravity's components on a slope of angle \(\alpha\)?", r"Along the slope: \(mg\sin\alpha\). Perpendicular: \(mg\cos\alpha\).",
     r"Check \(\alpha = 0\) (flat): nothing along the slope, all \(mg\) into it.",
     check=lambda: z((m*g*sp.Matrix([0, -1])).dot(sp.Matrix([-sp.cos(al), -sp.sin(al)])) - m*g*sp.sin(al)))
card(S, r"Acceleration down a frictionless slope?", r"\(a = g\sin\alpha\)", r"Only \(mg\sin\alpha\) acts along the slope; divide by \(m\).", dims=[("a", "g*sin(al)")])
card(S, r"Tension in a massless rope: same everywhere along it?", r"Yes, if nothing with friction touches it", r"Any piece of the rope has zero mass, so the net force on it must be 0.")
card(S, r"Can a rope push?", r"No, a rope can only pull (tension ≥ 0)")
card(S, r"Hooke's law (spring force)?", r"\(F = -k\,\Delta l\)", r"Valid for small deformations. The minus sign: the force opposes the deformation.", dims=[("F", "k*l")])
card(S, r"In \(F = -k\Delta l\), what is \(\Delta l\)?", r"The change in length from the spring's rest (natural) length", r"Not the spring's length itself.")
card(S, r"Units of the spring constant \(k\)?", r"N/m", dims=[("k", "F/l")])
def chk_series():
    k1, k2, F = sp.symbols('k1 k2 F', positive=True)
    return z(F/(F/k1 + F/k2) - k1*k2/(k1 + k2))
card(S, r"Two springs in SERIES: \(k_{\text{eff}}\)?", r"\(k_{\text{eff}} = \dfrac{k_1k_2}{k_1 + k_2}\)",
     r"Same force through both, so the stretches add: \(\frac{1}{k_{\text{eff}}} = \frac{1}{k_1} + \frac{1}{k_2}\).", dims=[("k", "k*k/(k + k)")], check=chk_series)
card(S, r"Two springs in PARALLEL: \(k_{\text{eff}}\)?", r"\(k_{\text{eff}} = k_1 + k_2\)", r"Same stretch for both, so the forces add.", dims=[("k", "k + k")])
card(S, r"Springs in series: is \(k_{\text{eff}}\) bigger or smaller than each \(k\)?", r"Smaller than both", r"Two springs in a row stretch more for the same force: softer.",
     check=lambda: (2*3/(2 + 3) < 2) or (_ for _ in ()).throw(AssertionError()))
def chk_shm():
    sol = solve_ivp(lambda tt, y: [y[1], -4.0/1.0*y[0]], [0, 3], [1.0, 0], rtol=1e-10, atol=1e-12, dense_output=True)
    return close(sol.sol(2.7)[0], math.cos(2.0*2.7), 1e-6)
card(S, r"Mass on a spring: angular frequency?", r"\(\omega = \sqrt{k/m}\)", r"From \(m\ddot x = -kx\).", dims=[("omega", "sqrt(k/m)")], check=chk_shm)
card(S, r"Vertical spring with a hanging mass: equilibrium stretch?", r"\(\Delta l = mg/k\)", r"At equilibrium \(k\Delta l = mg\).", dims=[("l", "m*g/k")])
def chk_vert():
    sol = solve_ivp(lambda tt, y: [y[1], 9.8 - 4.0*y[0]], [0, 3], [9.8/4 + 0.3, 0], rtol=1e-10, atol=1e-12, dense_output=True)
    return close(sol.sol(2.1)[0], 9.8/4 + 0.3*math.cos(2.0*2.1), 1e-6)
card(S, r"Does gravity change \(\omega\) of a vertical spring-mass?", r"No, it only shifts the equilibrium point",
     r"Measured from the new equilibrium, the \(mg\) term cancels and \(m\ddot y = -ky\) is left.", check=chk_vert)
card(S, r"Period from angular frequency?", r"\(T = \dfrac{2\pi}{\omega}\)", r"\(\omega\) is in rad/s and one cycle is \(2\pi\) rad.", dims=[("t", "1/omega")])
card(S, r"Static friction?", r"\(f_s \le \mu_s N\)", r"It takes whatever value prevents sliding, up to a maximum.", dims=[("F", "mu*F")])
card(S, r"When does static friction equal \(\mu_s N\)?", r"Only at the verge of slipping")
card(S, r"Kinetic friction?", r"\(f_k = \mu_k N\)", r"For surfaces sliding on each other.", dims=[("F", "mu*F")])
card(S, r"Usually, which is bigger: \(\mu_s\) or \(\mu_k\)?", r"\(\mu_s\) (typically \(\mu_k < \mu_s\))", r"It's harder to start sliding than to keep sliding.")
card(S, r"Direction of friction?", r"Opposite to the relative motion (or the tendency to move) between the surfaces")
card(S, r"Block resting on a slope (no other forces): static friction?", r"\(f_s = mg\sin\alpha\), up the slope", r"It must cancel the gravity component along the slope.", dims=[("F", "m*g*sin(al)")])
card(S, r"Steepest slope a block can rest on without sliding?", r"\(\tan\alpha_{\max} = \mu_s\)", r"At the limit \(mg\sin\alpha = \mu_s mg\cos\alpha\).",
     check=lambda: numeq(sp.tan(sp.solve(sp.sin(al) - mu*sp.cos(al), al)[0]), mu, [mu]))
card(S, r"Block sliding DOWN a slope with kinetic friction: the two equations?", r"Along: \(mg\sin\alpha - \mu_k N = ma\). Perpendicular: \(N = mg\cos\alpha\)", r"Friction points up the slope because the block moves down. Solve the second one for \(N\) first.",
     check=lambda: z(sp.solve([m*g*sp.sin(al) - mu*sp.Symbol('N') - m*a, sp.Symbol('N') - m*g*sp.cos(al)], [a, sp.Symbol('N')])[a] - g*(sp.sin(al) - mu*sp.cos(al))))
card(S, r"Linear drag (viscous) force?", r"\(\vec f = -\beta\vec v\)", r"Opposes the velocity and grows with speed.", dims=[("F", "beta*v")])
card(S, r"Terminal velocity: what condition defines it?", r"Net force = 0, so \(a = 0\)", r"Drag has grown until it balances the other forces.")
card(S, r"Buoyancy force?", r"\(F_B = \rho V g\), upward", r"\(\rho\) = density of the FLUID, \(V\) = submerged volume of the body.", dims=[("F", "rho*Vol*g")])

# =====================================================================
S = "07 Pulleys and constraints"
card(S, r"\"Ideal pulley\" means?", r"Massless and frictionless")
card(S, r"Ideal pulley: tension on its two sides?", r"Equal", r"Rope massless and pulley ideal, so the pulley only changes the rope's direction.")
card(S, r"Massless movable pulley with a rope of tension \(T\) wrapped under it (both segments parallel): force needed to hold it?", r"\(2T\)",
     r"Two rope segments pull on it; a massless body must have zero net force.")
card(S, r"In a pulley problem, you have fewer equations than unknowns. What's usually missing?", r"The rope-length constraint",
     r"Rope length is constant; differentiate it twice to relate the accelerations.")
card(S, r"Inextensible rope: what does it give you?", r"A relation between the accelerations of the bodies it connects")
def atwood():
    T, A = sp.symbols('T A'); s = sp.solve([m1*g - T - m1*A, T - m2*g - m2*A], [T, A], dict=True)[0]; return s[T], s[A]
card(S, r"Atwood machine (\(m_1 \gt m_2\), ideal pulley): the two equations?", r"\(m_1g - T = m_1a\) and \(T - m_2g = m_2a\)", r"Same \(T\) and same \(a\) for both (one rope). Add the equations and \(T\) cancels.",
     check=lambda: z(sp.solve([m1*g - sp.Symbol('T') - m1*a, sp.Symbol('T') - m2*g - m2*a], [a, sp.Symbol('T')])[a] - atwood()[1]))
card(S, r"Atwood machine: once you have \(a\), how do you get \(T\)?", r"Put \(a\) back into either mass's equation", r"Both give the same \(T\), so using the other one is a free check.")
card(S, r"Atwood with \(m_1 > m_2\): how does \(T\) compare to \(m_1g\) and \(m_2g\)?", r"\(m_2 g < T < m_1 g\)",
     r"\(m_1\) accelerates down, so \(T < m_1g\). \(m_2\) accelerates up, so \(T > m_2g\).",
     check=lambda: (lambda T_: (3*9.8 > T_ > 2*9.8) or (_ for _ in ()).throw(AssertionError()))(float(atwood()[0].subs({m1: 3, m2: 2, g: 9.8}))))
def table():
    T, A = sp.symbols('T A'); s = sp.solve([T - m1*A, m2*g - T - m2*A], [T, A], dict=True)[0]; return s[A]
card(S, r"Block \(m_1\) on a frictionless table pulled by hanging \(m_2\): the two equations?", r"Table block: \(T = m_1a\). Hanging block: \(m_2g - T = m_2a\)", r"Same \(T\) and \(a\) (one rope). On the table, \(N\) and \(m_1g\) cancel, so only \(T\) is left horizontally.",
     check=lambda: z(sp.solve([sp.Symbol('T') - m1*a, m2*g - sp.Symbol('T') - m2*a], [a, sp.Symbol('T')])[a] - table()))
card(S, r"Trick for one rope connecting several bodies?", r"Choose each body's positive direction along the rope's motion, so all share the same \(a\)")

# =====================================================================
S = "08 Circular motion"
card(S, r"Uniform circular motion: acceleration size and direction?", r"\(a = \dfrac{v^2}{r} = \omega^2 r\), toward the center",
     dims=[("a", "v**2/r"), ("a", "omega**2*r")], check=lambda: z(acc.subs({RR: r, TH: 3*t}).doit().dot(rh.subs(TH, 3*t)) + 9*r))
card(S, r"Speed on a circle from angular velocity?", r"\(v = \omega r\)", r"Arc length is \(r\varphi\); differentiate.", dims=[("v", "omega*r")])
card(S, r"Is the \"centripetal force\" a new kind of force?", r"No: it's the net inward part of the real forces",
     r"Tension, normal force, friction or gravity supply it. Never add it as an extra arrow.")
card(S, r"Uniform circular motion: does the net force do work?", r"No", r"It's always perpendicular to the velocity, so the speed doesn't change.")
def hoop():
    N, w = sp.symbols('N omega', positive=True)
    sols = sp.solve([N*sp.cos(th) - m*g, N*sp.sin(th) - m*w**2*R*sp.sin(th)], [N, w], dict=True)
    return [s_[w] for s_ in sols if s_[w].subs({g: 9.8, R: 1, th: 0.5}) > 0][0]
card(S, r"Bead on a hoop of radius \(R\) spinning about its vertical diameter: radius of the bead's circle?", r"\(R\sin\theta\) (not \(R\))",
     r"The bead circles the vertical axis; its distance from that axis is \(R\sin\theta\).")
card(S, r"Bead at fixed angle \(\theta\) on a spinning hoop (frictionless): \(\omega\)?", r"\(\omega = \sqrt{\dfrac{g}{R\cos\theta}}\)",
     r"Vertical: \(N\cos\theta = mg\). Inward: \(N\sin\theta = m\omega^2R\sin\theta\).", dims=[("omega", "sqrt(g/(r*cos(th)))")], check=lambda: z(hoop() - sp.sqrt(g/(R*sp.cos(th)))))
card(S, r"Spinning hoop: below which \(\omega\) can the bead only rest at the bottom?", r"\(\omega_0 = \sqrt{g/R}\)", r"\(\cos\theta = g/(\omega^2R)\) needs a value ≤ 1.",
     dims=[("omega", "sqrt(g/r)")])
card(S, r"Car on a flat curve: how do you find the max speed without skidding?", r"Set the needed \(mv^2/r\) equal to the most static friction can give, \(\mu_s mg\)", r"Any faster and friction can't supply enough inward force, so the car slides outward.")
card(S, r"Mass on a string in a vertical circle: how do you find the minimum speed at the top?", r"Set \(T = 0\) at the top, so gravity alone supplies \(mv^2/R\)", r"Any slower and gravity pulls it in more than the circle needs, so the string goes slack.")

# =====================================================================
S = "09 Common mistakes"
card(S, r"On a slope of angle \(\alpha\), what angle does \(\vec N\) make with the vertical?", r"\(\alpha\)",
     r"\(\vec N\) ⟂ slope and vertical ⟂ horizontal. Rotating both lines by \(90^\circ\) keeps the angle between them.")
card(S, r"On a slope of angle \(\alpha\), what angle does \(\vec N\) make with the horizontal?", r"\(90^\circ - \alpha\)")
card(S, r"Components of \(\vec N\) on a slope of angle \(\alpha\) (horizontal/vertical axes)?", r"Vertical: \(N\cos\alpha\). Horizontal: \(N\sin\alpha\).",
     r"Quick test: at \(\alpha = 0\) (flat ground), \(\vec N\) must be fully vertical.",
     check=lambda: z(sp.Matrix([-sp.sin(al), sp.cos(al)]).dot(sp.Matrix([sp.cos(al), sp.sin(al)]))) and z(sp.Matrix([-sp.sin(al), sp.cos(al)])[1] - sp.cos(al)))
card(S, r"Which component gets \(\cos\)?", r"The one along the axis the angle is measured FROM", r"cos = adjacent side ÷ hypotenuse.")
card(S, r"Fast check that components are right?", r"Plug in an extreme angle (0 or \(90^\circ\)) and see if the result makes sense")
card(S, r"Why tilt the axes along a slope?", r"\(\vec N\) lies on one axis and \(\vec a\) on the other, so \(N\) drops out of the along-slope equation")
card(S, r"Rope over an ideal pulley: is the tension doubled anywhere?", r"No. Same \(T\) on both sides; \(2T\) only where two segments pull one body")
card(S, r"Is the normal force always \(mg\)?", r"No", r"Only if nothing else acts vertically and \(a_y = 0\) (flat ground, no extra forces).")
card(S, r"Is static friction always \(\mu_s N\)?", r"No, only at the verge of slipping; otherwise it's less")
card(S, r"\"Find the tension\": vector or magnitude?", r"Plain \(T\) usually means the size; \(\vec T\) means size and direction. If unsure, give both", r"The direction is always along the rope, so giving it costs one line.")
card(S, r"Is \(\omega\) the same as the frequency \(f\)?", r"No: \(\omega = 2\pi f\)", r"\(\omega\) is in rad/s; \(f\) is in cycles per second (Hz).")
card(S, r"Does \(\sin\theta \approx \theta\) work in degrees?", r"No, only in radians")
card(S, r"Equal force sizes in a 3rd-law pair even if the bodies' masses differ?", r"Yes, always", r"Their accelerations differ, not their forces.")

# =====================================================================
S = "10 Work, energy and power" + AHEAD
card(S, r"Work by a constant force over a straight displacement?", r"\(W = \vec F\cdot\Delta\vec r = F\,\Delta r\cos\phi\)", r"\(\phi\) = angle between \(\vec F\) and \(\Delta\vec r\).", dims=[("E", "F*x")])
card(S, r"Work in general (course sheet)?", r"\(W_{12} = \displaystyle\int_1^2 \vec F\cdot d\vec r\)", dims=[("E", "F*x")])
card(S, r"Kinetic energy?", r"\(K = \dfrac{mv^2}{2} = \dfrac{p^2}{2m}\)", "", dims=[("E", "m*v**2"), ("E", "p**2/m")],
     check=lambda: z((m*v0)**2/(2*m) - m*v0**2/2))
def chk_we():
    sol = solve_ivp(lambda tt, y: [y[1], (3.0*math.cos(tt) + 1.0)/2.0, (3.0*math.cos(tt) + 1.0)*y[1]], [0, 4], [0, 0.5, 0], rtol=1e-11, atol=1e-12)
    vf = sol.y[1, -1]; W = sol.y[2, -1]
    return close(W, 0.5*2.0*vf**2 - 0.5*2.0*0.5**2, 1e-6)
card(S, r"Work-energy theorem?", r"\(W_{\text{net}} = \Delta K\)", r"Work of the NET force. Comes from integrating \(\vec F = m\vec a\) along the path.", dims=[("E", "m*v**2")], check=chk_we)
card(S, r"Power delivered by a force?", r"\(P = \vec F\cdot\vec v\)", r"\(dW = \vec F\cdot d\vec r\); divide by \(dt\).", dims=[("Pw", "F*v")])
card(S, r"Rate of change of kinetic energy (course sheet)?", r"\(\dfrac{dK}{dt} = \vec F\cdot\vec v\) (net force)",
     check=lambda: z(sp.diff(m*sp.Function('v')(t)**2/2, t) - m*sp.Function('v')(t).diff(t)*sp.Function('v')(t)))
card(S, r"Units: joule and watt?", r"\(1\,\mathrm{J} = 1\,\mathrm{N\cdot m}\),  \(1\,\mathrm{W} = 1\,\mathrm{J/s}\)", dims=[("E", "F*x"), ("Pw", "E/t")])
card(S, r"Work done by a force perpendicular to the velocity?", r"0", r"\(\vec F\cdot\vec v = 0\). Example: the normal force on a fixed surface, the centripetal force.")
card(S, r"Negative work means?", r"The force opposes the motion and reduces \(K\)")
card(S, r"Work by gravity when a body drops a height \(h\)?", r"\(+mgh\)", r"Force and displacement both point down.", dims=[("E", "m*g*h")])
card(S, r"Work by kinetic friction on a body sliding a distance \(d\) over a fixed surface?", r"\(-\mu_k N d\)", r"Friction always opposes the sliding.", dims=[("E", "mu*F*x")])

# =====================================================================
S = "11 Potential energy and conservation" + AHEAD
card(S, r"Conservative force?", r"Its work depends only on the start and end points, not the path", r"Equivalently: zero work around any closed path.")
card(S, r"Conservative or not: gravity, spring, friction, drag?", r"Gravity, spring: conservative. Friction, drag: not.")
card(S, r"Force from potential energy in 1D?", r"\(F = -\dfrac{dU}{dx}\)", r"The force points toward lower \(U\).", dims=[("F", "E/x")],
     check=lambda: z(-sp.diff(k*sp.Symbol('x')**2/2, sp.Symbol('x')) + k*sp.Symbol('x')))
card(S, r"Gravitational potential energy (course sheet)?", r"\(U_g = -m\vec g\cdot\vec r = mgh\)", r"With \(\vec g = -g\hat y\): \(-m(-g)\,y = mgy\).", dims=[("E", "m*g*h")],
     check=lambda: z(-(m*sp.Matrix([0, -g])).dot(sp.Matrix([sp.Symbol('x'), sp.Symbol('h')])) - m*g*sp.Symbol('h')))
card(S, r"Spring potential energy?", r"\(U_k = \dfrac{k(\Delta l)^2}{2}\)", dims=[("E", "k*l**2")],
     check=lambda: z(-sp.diff(k*sp.Symbol('x')**2/2, sp.Symbol('x')) - (-k*sp.Symbol('x'))))
card(S, r"Mechanical energy?", r"\(E = K + U\)")
card(S, r"When is mechanical energy conserved?", r"When only conservative forces do work")
card(S, r"Energy with non-conservative forces (course sheet)?", r"\(\Delta E = W_{\text{non-cons}}\)", r"Example: friction makes \(W < 0\), so \(E\) drops.")
card(S, r"Speed after falling \(h\) from rest (no air)?", r"\(v = \sqrt{2gh}\)", r"\(mgh = \tfrac12 mv^2\). Mass cancels.", dims=[("v", "sqrt(g*h)")],
     check=lambda: close(solve_ivp(lambda tt, y: [y[1], -9.8], [0, math.sqrt(2*5/9.8)], [5, 0], rtol=1e-12, atol=1e-12).y[1, -1], -math.sqrt(2*9.8*5), 1e-8))
card(S, r"Equilibrium points on a \(U(x)\) graph?", r"Where \(\dfrac{dU}{dx} = 0\)", r"There \(F = -dU/dx = 0\).")
card(S, r"Stable vs unstable equilibrium on \(U(x)\)?", r"Stable: minimum of \(U\). Unstable: maximum.", r"At a minimum, a small push creates a force back toward it.")
card(S, r"Where should you put \(U = 0\)?", r"Anywhere you like", r"Only differences in \(U\) affect the physics.")

# =====================================================================
S = "12 Momentum and systems" + AHEAD
card(S, r"Momentum?", r"\(\vec p = m\vec v\)", dims=[("p", "m*v")])
card(S, r"Impulse (course sheet)?", r"\(\Delta\vec p = \displaystyle\int\vec F\,dt\)", r"Integrate \(\vec F = d\vec p/dt\) over time.", dims=[("p", "F*t")])
card(S, r"Units of impulse?", r"\(\mathrm{N\cdot s} = \mathrm{kg\cdot m/s}\)", dims=[("F*t", "m*v")])
card(S, r"Total momentum of a system?", r"\(\vec P = \sum_i m_i\vec v_i\)")
card(S, r"Newton's 2nd law for a system?", r"\(\dfrac{d\vec P}{dt} = \sum\vec F_{\text{ext}}\)", r"Internal forces cancel in pairs by Newton's 3rd law.")
card(S, r"When is a system's momentum conserved?", r"When the net EXTERNAL force is zero", r"Also per component: no external force along \(x\) means \(P_x\) is conserved.")
card(S, r"Center of mass position?", r"\(\vec R_{cm} = \dfrac{\sum_i m_i\vec r_i}{\sum_i m_i}\)", dims=[("r", "m*r/m")])
card(S, r"Two masses on a line: center of mass?", r"\(x_{cm} = \dfrac{m_1x_1 + m_2x_2}{m_1 + m_2}\), closer to the heavier one",
     check=lambda: (abs((3*0 + 1*4)/4 - 0) < abs((3*0 + 1*4)/4 - 4)) or (_ for _ in ()).throw(AssertionError()))
card(S, r"Velocity of the center of mass?", r"\(\vec V_{cm} = \dfrac{\vec P}{M}\)", dims=[("v", "p/m")])
card(S, r"How does the center of mass move?", r"\(M\vec a_{cm} = \sum\vec F_{\text{ext}}\)", r"Like one particle with all the mass and all the external force.")
card(S, r"A projectile explodes in midair (no air). The center of mass?", r"Keeps following the original parabola (until a piece hits something)", r"The explosion's forces are internal.")
card(S, r"Kinetic energy of a system (course sheet)?", r"\(K = K_{cm} + K_{int}\), with \(K_{cm} = \dfrac{MV_{cm}^2}{2}\)", r"\(K_{int}\) is the motion relative to the center of mass.",
     check=lambda: close(0.5*2*1**2 + 0.5*3*(-2)**2, 0.5*5*((2*1 + 3*(-2))/5)**2 + 0.5*2*(1 - (2*1 + 3*(-2))/5)**2 + 0.5*3*(-2 - (2*1 + 3*(-2))/5)**2))
card(S, r"Gravitational potential energy of a system?", r"\(U_g = -M\vec g\cdot\vec R_{cm}\) (= \(Mgh_{cm}\))", r"As if all the mass sat at the center of mass.", dims=[("E", "m*g*h")])

# =====================================================================
S = "13 Collisions" + AHEAD
card(S, r"Why is momentum conserved in a collision?", r"Collision forces are internal and act briefly; external impulse during it is negligible")
card(S, r"Elastic collision?", r"Kinetic energy is conserved too")
card(S, r"Inelastic collision?", r"Kinetic energy is not conserved (some goes to heat, deformation)", r"Momentum is still conserved.")
def elastic():
    u1, u2, w1, w2 = sp.symbols('u1 u2 w1 w2')
    sols = sp.solve([m1*u1 + m2*u2 - m1*w1 - m2*w2, m1*u1**2 + m2*u2**2 - m1*w1**2 - m2*w2**2], [w1, w2], dict=True)
    s = [x for x in sols if sp.simplify(x[w1] - u1) != 0][0]
    return u1, u2, s[w1], s[w2]
card(S, r"Perfectly inelastic (bodies stick): final velocity?", r"\(v_f = \dfrac{m_1v_1 + m_2v_2}{m_1 + m_2}\)", r"Momentum conservation with one common final velocity.",
     dims=[("v", "(m*v + m*v)/(m + m)")])
card(S, r"1D elastic, equal masses, one initially at rest?", r"They swap velocities", check=lambda: (lambda e: z(e[2].subs({m1: m, m2: m, e[1]: 0})) and z(e[3].subs({m1: m, m2: m, e[1]: 0}) - e[0]))(elastic()))
card(S, r"1D elastic collision: what happens to the relative velocity?", r"It reverses: \(v_2' - v_1' = -(v_2 - v_1)\)", check=lambda: (lambda e: z((e[3] - e[2]) + (e[1] - e[0])))(elastic()))
card(S, r"1D elastic collision: which two equations do you solve?", r"Momentum conservation, plus either energy conservation or \"relative velocity reverses\"", r"The relative-velocity rule is the energy equation already simplified. It's linear, so it's much easier to solve.")

# =====================================================================
S = "14 Rotation kinematics" + AHEAD
card(S, r"Angular velocity and angular acceleration (course sheet)?", r"\(\omega = \dfrac{d\varphi}{dt},\quad \alpha = \dfrac{d\omega}{dt}\)", dims=[("omega", "1/t"), ("alph", "omega/t")])
def chk_rot():
    w0, A = sp.symbols('omega0 A'); w = w0 + sp.integrate(A, (t, 0, t)); ph = sp.integrate(w, (t, 0, t))
    return z(ph - (w0*t + A*t**2/2))
card(S, r"Constant \(\alpha\): \(\varphi(t)\)?", r"\(\varphi = \varphi_0 + \omega_0 t + \tfrac12\alpha t^2\)", r"Same form as \(x(t)\) with constant \(a\).", dims=[("1", "omega*t + alph*t**2")], check=chk_rot)
card(S, r"Speed of a point at distance \(r\) from the axis (course sheet)?", r"\(v = |\omega|\,r\)", dims=[("v", "omega*r")])
card(S, r"Tangential acceleration on a circle (course sheet)?", r"\(a_t = \alpha r\)", dims=[("a", "alph*r")])
card(S, r"Radial (centripetal) acceleration (course sheet)?", r"\(a_r = \omega^2 r\)", dims=[("a", "omega**2*r")])
card(S, r"Total acceleration size on a circle with changing speed?", r"\(\sqrt{a_t^2 + a_r^2}\)", r"The two components are perpendicular.")
card(S, r"Direction of the angular velocity vector?", r"Along the axis, by the right-hand rule", r"Fingers curl with the rotation; thumb points along \(\vec\omega\).")

# =====================================================================
S = "15 Torque and angular momentum" + AHEAD
card(S, r"Torque (course sheet)?", r"\(\vec\tau = \vec r\times\vec F\)", dims=[("tau", "r*F")])
card(S, r"Size of torque?", r"\(\tau = rF\sin\phi\) = force × lever arm", r"\(\phi\) = angle between \(\vec r\) and \(\vec F\). Lever arm = \(r\sin\phi\).", dims=[("tau", "r*F*sin(th)")],
     check=lambda: close(np.linalg.norm(np.cross([2, 0, 0], [3*math.cos(0.7), 3*math.sin(0.7), 0])), 2*3*math.sin(0.7)))
card(S, r"When is the torque about a point zero?", r"When \(\vec F\) is along \(\vec r\) (its line passes through the point), or \(\vec r = 0\)")
card(S, r"Angular momentum of a particle (course sheet)?", r"\(\vec\ell = \vec r\times\vec p\)", dims=[("Lang", "r*p")])
card(S, r"Do \(\vec\tau\) and \(\vec\ell\) depend on the choice of origin?", r"Yes", r"Both use \(\vec r\), which is measured from that point.")
card(S, r"Rotational Newton's 2nd law (course sheet)?", r"\(\dfrac{d\vec L}{dt} = \sum\vec\tau_{\text{ext}}\)", r"Torques from internal forces cancel (for central forces).", dims=[("Lang/t", "tau")])
card(S, r"When is angular momentum conserved?", r"When the net external torque (about that point) is zero")
card(S, r"Particle moving in a straight line at constant velocity: \(\vec\ell\) about the origin?", r"Constant (\(= mvd\), \(d\) = perpendicular distance to the line)",
     r"No force, so no torque.", check=lambda: close(np.cross([1 + 2*0.0, 3, 0], [2, 0, 0])[2], np.cross([1 + 2*5.0, 3, 0], [2, 0, 0])[2]))
card(S, r"Rigid body about a fixed axis: angular momentum along the axis (course sheet)?", r"\(L = I\omega\)", dims=[("Lang", "I*omega")])
card(S, r"Rigid body about a fixed axis: Newton's 2nd law (course sheet)?", r"\(\sum\tau = I\alpha\)", dims=[("tau", "I*alph")])
card(S, r"Angular momentum of a system (course sheet)?", r"\(\vec L = \vec L_{cm} + \vec L_{int}\), with \(\vec L_{cm} = M\vec R_{cm}\times\vec V_{cm}\)")
card(S, r"Skater pulls her arms in. What happens and why?", r"Spins faster: \(I\) drops, and \(L = I\omega\) is conserved")
card(S, r"Conditions for a rigid body in static equilibrium?", r"\(\sum\vec F = 0\) and \(\sum\vec\tau = 0\)",
     r"If \(\sum\vec F = 0\), the total torque is the same about every point, so pick any convenient point.")

# =====================================================================
S = "16 Rigid bodies" + AHEAD
xs = sp.Symbol('x'); rs = sp.Symbol('rr', positive=True); Ls = sp.Symbol('L', positive=True)
card(S, r"Moment of inertia (course sheet)?", r"\(I = \sum_i m_i R_i^2\), \(R_i\) = distance from the AXIS", r"Distance from the axis, not from the origin.", dims=[("I", "m*r**2")])
card(S, r"Units of \(I\)?", r"\(\mathrm{kg\cdot m^2}\)", dims=[("I", "m*r**2")])
card(S, r"Parallel-axis (Steiner) theorem?", r"\(I_O = I_{cm} + Md^2\)", r"\(d\) = distance between the two parallel axes; one must pass through the center of mass.", dims=[("I", "I + m*r**2")],
     check=lambda: z(sp.integrate((M/Ls)*xs**2, (xs, 0, Ls)) - (sp.integrate((M/Ls)*xs**2, (xs, -Ls/2, Ls/2)) + M*(Ls/2)**2)))
card(S, r"About which of many parallel axes is \(I\) smallest?", r"The one through the center of mass", r"Steiner: any other axis adds \(Md^2 > 0\).")
card(S, r"Thin ring (hoop), axis through its center perpendicular to its plane?", r"\(MR^2\)", r"All the mass is at distance \(R\).", dims=[("I", "m*r**2")])
card(S, r"Uniform disk (or solid cylinder), axis through its center perpendicular to its face?", r"\(\tfrac12 MR^2\)", dims=[("I", "m*r**2")],
     check=lambda: z(sp.integrate(M/(sp.pi*R**2)*rs**2*2*sp.pi*rs, (rs, 0, R)) - M*R**2/2))
card(S, r"Thin rod of length \(L\) about its center (perpendicular axis)?", r"\(\tfrac{1}{12}ML^2\)", dims=[("I", "m*r**2")],
     check=lambda: z(sp.integrate((M/Ls)*xs**2, (xs, -Ls/2, Ls/2)) - M*Ls**2/12))
card(S, r"Thin rod of length \(L\) about one end (perpendicular axis)?", r"\(\tfrac13 ML^2\)", r"Steiner: \(\frac{1}{12}ML^2 + M(\frac{L}{2})^2\).", dims=[("I", "m*r**2")],
     check=lambda: z(sp.integrate((M/Ls)*xs**2, (xs, 0, Ls)) - M*Ls**2/3))
def sphere():
    rho = M/(sp.Rational(4, 3)*sp.pi*R**3); p_, th2 = sp.symbols('p th2', positive=True)
    # I_z = ∫ rho (x^2+y^2) dV in spherical coords
    return sp.integrate(rho*(p_*sp.sin(th2))**2*p_**2*sp.sin(th2)*2*sp.pi, (p_, 0, R), (th2, 0, sp.pi))
card(S, r"Solid sphere about a diameter?", r"\(\tfrac25 MR^2\)", dims=[("I", "m*r**2")], check=lambda: z(sphere() - sp.Rational(2, 5)*M*R**2))
card(S, r"Thin spherical shell about a diameter?", r"\(\tfrac23 MR^2\)", dims=[("I", "m*r**2")],
     check=lambda: (lambda th2: z(sp.integrate(M/(4*sp.pi*R**2)*(R*sp.sin(th2))**2*R**2*sp.sin(th2)*2*sp.pi, (th2, 0, sp.pi)) - sp.Rational(2, 3)*M*R**2))(sp.Symbol('th2', positive=True)))
card(S, r"Kinetic energy of a rigid body (course sheet)?", r"\(K = \dfrac{MV_{cm}^2}{2} + \dfrac{I_{cm}\omega^2}{2}\)", r"Motion of the center of mass + rotation about it.",
     dims=[("E", "m*v**2 + I*omega**2")])
card(S, r"Rolling without slipping: relation between \(v_{cm}\) and \(\omega\)?", r"\(v_{cm} = \omega R\)", r"The contact point is momentarily at rest.", dims=[("v", "omega*r")])
card(S, r"Rolling without slipping: velocity of the contact point?", r"0", r"\(v_{cm} - \omega R = 0\).")
def roll():
    A, f, al2 = sp.symbols('A f alpha2'); I_ = sp.Symbol('I', positive=True)
    s = sp.solve([M*g*sp.sin(al) - f - M*A, f*R - I_*al2, A - al2*R], [A, f, al2], dict=True)[0]
    return z(s[A] - g*sp.sin(al)/(1 + I_/(M*R**2)))
card(S, r"Rolling without slipping down a slope: how do you find the acceleration?", r"Newton for the center of mass + torque about the center, linked by \(a = \alpha R\)", r"Friction appears in both equations; the rolling condition lets you eliminate it. Energy conservation also works.", check=roll)
card(S, r"Race down a slope, rolling without slipping: hoop vs solid disk. Who wins?", r"The disk", r"Smaller \(I/(MR^2)\) (½ vs 1), so less energy goes into spinning.")
card(S, r"Does static friction do work on a body rolling without slipping?", r"No", r"It acts at the contact point, which isn't moving.")

# =====================================================================
S = "17 Harmonic motion" + AHEAD
card(S, r"Equation of simple harmonic motion (course sheet)?", r"\(m\ddot x = -kx\), with \(\omega^2 = k/m\)", dims=[("m*a", "k*x"), ("omega**2", "k/m")])
def chk_sol():
    A, ph, w = sp.symbols('A phi omega'); xx = A*sp.cos(w*t + ph); return z(xx.diff(t, 2) + w**2*xx)
card(S, r"General solution of SHM (course sheet)?", r"\(x = A\cos(\omega t + \phi)\)", dims=[("x", "x*cos(omega*t)")], check=chk_sol)
card(S, r"What fixes \(A\) and \(\phi\) in SHM?", r"The initial conditions (\(x_0\) and \(v_0\))", r"Second-order equation, so two constants.")
card(S, r"Does the period of SHM depend on the amplitude?", r"No", r"\(\omega = \sqrt{k/m}\) has no \(A\) in it.")
card(S, r"SHM: maximum speed?", r"\(A\omega\)", r"\(v = -A\omega\sin(\omega t + \phi)\).", dims=[("v", "x*omega")])
card(S, r"SHM: maximum acceleration?", r"\(A\omega^2\)", r"\(a = -\omega^2 x\), largest at \(x = \pm A\).", dims=[("a", "x*omega**2")])
card(S, r"SHM: where is the speed largest?", r"At the equilibrium point (\(x = 0\))", r"There all the energy is kinetic.")
def chk_E():
    A, ph = sp.symbols('A phi'); w = sp.sqrt(k/m); xx = A*sp.cos(w*t + ph)
    return z(m/2*xx.diff(t)**2 + k/2*xx**2 - k*A**2/2)
card(S, r"Total energy of SHM?", r"\(E = \tfrac12 kA^2\)", r"At \(x = A\) the speed is 0, so all energy is spring energy.", dims=[("E", "k*x**2")], check=chk_E)
card(S, r"Small oscillations around a minimum \(x_c\) of \(U(x)\) (course sheet): effective \(k\)?", r"\(k = \left.\dfrac{d^2U}{dx^2}\right|_{x_c}\)",
     r"Taylor: \(U \approx U(x_c) + \tfrac12 U''(x_c)(x - x_c)^2\), since \(U'(x_c) = 0\).", dims=[("k", "E/x**2")],
     check=lambda: z(sp.diff(k*(sp.Symbol('x') - 2)**2/2 + 7, sp.Symbol('x'), 2) - k))
def pend():
    sol = solve_ivp(lambda tt, y: [y[1], -9.8/1.0*math.sin(y[0])], [0, 2], [0.001, 0], rtol=1e-11, atol=1e-14, dense_output=True)
    return close(sol.sol(1.7)[0], 0.001*math.cos(math.sqrt(9.8)*1.7), 1e-6)
card(S, r"Simple pendulum (small angles): \(\omega\)?", r"\(\omega = \sqrt{g/L}\)", r"\(\sin\theta\approx\theta\) turns the equation into SHM. Mass cancels.", dims=[("omega", "sqrt(g/l)")], check=pend)

# =====================================================================
S = "18 Special relativity" + AHEAD
v_, c_, x_, t_ = sp.symbols('v c x t', real=True)
gam = 1/sp.sqrt(1 - v_**2/c_**2)
def lorentz(xx, tt, vv): G = 1/sp.sqrt(1 - vv**2/c_**2); return G*(xx - vv*tt), G*(tt - vv*xx/c_**2)
card(S, r"The two postulates of special relativity?", r"Physics laws are the same in all inertial frames; \(c\) is the same in all inertial frames")
card(S, r"\(\gamma\) (course sheet)?", r"\(\gamma = \dfrac{1}{\sqrt{1 - v^2/c^2}}\)", dims=[("1", "sqrt(1 - v**2/v**2)")])
card(S, r"Range of \(\gamma\)?", r"\(\gamma \ge 1\); \(\gamma \to 1\) when \(v \ll c\)")
card(S, r"Lorentz transformation for \(x'\) (boost along \(x\))?", r"\(x' = \gamma(x - vt)\)", dims=[("x", "x - v*t")])
card(S, r"Lorentz transformation for \(t'\) (boost along \(x\))?", r"\(t' = \gamma\left(t - \dfrac{vx}{c^2}\right)\)", dims=[("t", "t - v*x/v**2")])
card(S, r"Boost along \(x\): what happens to \(y\) and \(z\)?", r"Unchanged: \(y' = y,\ z' = z\)")
def chk_interval():
    xp, tp = lorentz(x_, t_, v_)
    return z(sp.simplify((-c_**2*tp**2 + xp**2) - (-c_**2*t_**2 + x_**2)))
card(S, r"Spacetime interval, this course's sign convention?", r"\(ds^2 = -c^2dt^2\) \(+\,dx^2 + dy^2 + dz^2\)", r"Note the minus on the time part. Some books use the opposite signs.",
     dims=[("x**2", "v**2*t**2 + x**2")], check=chk_interval)
card(S, r"Is \(ds^2\) the same in all inertial frames?", r"Yes, it's invariant", check=chk_interval)
card(S, r"In this course's convention, a timelike interval (\(|dx| < c\,dt\)) has \(ds^2\)?", r"Negative", r"The \(-c^2dt^2\) term is the bigger one.")
card(S, r"Proper time \(\tau\)?", r"Time between two events in the frame where they happen at the same place", r"For example, time read on a clock moving with the object.")
def chk_dil():
    tau = sp.Symbol('tau', positive=True); xp, tp = lorentz(v_*tau*gam, tau*gam, v_)  # clock moving at v in S
    return z(sp.simplify(xp)) and z(sp.simplify(tp - tau))
card(S, r"Time dilation?", r"\(\Delta t = \gamma\,\Delta\tau\)", r"A moving clock runs slow: the frame where it moves measures more time.", dims=[("t", "t")], check=chk_dil)
def chk_len():
    L0 = sp.Symbol('L0', positive=True)
    # rod at rest in S' from x'=0 to L0; in S measure both ends at t=0: x' = γ x  => x = L0/γ
    return z(sp.solve(gam*sp.Symbol('X') - L0, sp.Symbol('X'))[0] - L0/gam)
card(S, r"Length contraction?", r"\(L = \dfrac{L_0}{\gamma}\)", r"\(L_0\) = proper length, measured in the object's rest frame. Only the length along the motion shrinks.", dims=[("x", "x")], check=chk_len)
card(S, r"Why aren't simultaneous events always simultaneous in another frame?", r"\(t' = \gamma(t - vx/c^2)\) depends on \(x\)", r"Same \(t\) at different \(x\) gives different \(t'\).")
def addx():
    V = sp.Symbol('V', real=True)
    xp, tp = lorentz(V*t_, t_, v_)
    return sp.simplify(xp/tp), V
card(S, r"Relativistic velocity addition (course sheet), \(x\) component?", r"\(V_x' = \dfrac{V_x - v}{1 - V_xv/c^2}\)", dims=[("v", "(v - v)/(1 - v*v/v**2)")],
     check=lambda: (lambda r_: z(r_[0] - (r_[1] - v_)/(1 - r_[1]*v_/c_**2)))(addx()))
def addy():
    Vx, Vy = sp.symbols('Vx Vy', real=True)
    xp, tp = lorentz(Vx*t_, t_, v_)
    return z(sp.simplify(Vy*t_/tp - Vy/(gam*(1 - Vx*v_/c_**2))))
card(S, r"Relativistic velocity addition (course sheet), \(y\) component?", r"\(V_y' = \dfrac{V_y}{\gamma\left(1 - V_xv/c^2\right)}\)", r"\(y' = y\), but time transforms.", dims=[("v", "v/(1 - v*v/v**2)")], check=addy)
card(S, r"Velocity addition: what if \(V_x = c\)?", r"\(V_x' = c\) too", r"Light has the same speed in every frame.",
     check=lambda: z(((c_ - v_)/(1 - c_*v_/c_**2)) - c_))
card(S, r"Velocity addition when all speeds \(\ll c\)?", r"\(V_x' \approx V_x - v\) (the ordinary rule)", r"The \(V_xv/c^2\) term is tiny.")
card(S, r"Relativistic momentum?", r"\(\vec p = \gamma m\vec v\)", dims=[("p", "m*v")])
card(S, r"Relativistic energy?", r"\(E = \gamma mc^2\); rest energy \(mc^2\)", dims=[("E", "m*v**2")])
card(S, r"4-momentum (course sheet)?", r"\(P^\mu = \left(\dfrac{E}{c},\ \vec P\right)\)<br>\(= (\gamma mc,\ \gamma m\vec V)\)", dims=[("E/v", "m*v")])
def chk_P2():
    mm = sp.Symbol('mm', positive=True); E = gam*mm*c_**2; p = gam*mm*v_
    return z(sp.simplify(-(E/c_)**2 + p**2 + mm**2*c_**2))
card(S, r"Square of the 4-momentum, this course's convention?", r"\(P^2 = -\dfrac{E^2}{c^2} + \vec P^2 = -m^2c^2\)", dims=[("p**2", "E**2/v**2 + p**2")], check=chk_P2)
card(S, r"Energy-momentum relation?", r"\(E^2 = (pc)^2 + (mc^2)^2\)", r"Same as \(P^2 = -m^2c^2\), multiplied by \(-c^2\).", dims=[("E**2", "(p*v)**2 + (m*v**2)**2")], check=chk_P2)
card(S, r"Energy of a massless particle (like light)?", r"\(E = pc\)", r"Set \(m = 0\) in \(E^2 = (pc)^2 + (mc^2)^2\).", dims=[("E", "p*v")])
card(S, r"Relativistic kinetic energy?", r"\(K = (\gamma - 1)mc^2\)", r"For \(v \ll c\) it becomes \(\tfrac12 mv^2\).", dims=[("E", "m*v**2")],
     check=lambda: z(sp.series((gam - 1)*m*c_**2, v_, 0, 4).removeO() - m*v_**2/2))

# =====================================================================
S = "19 Formula sheet terms (Hebrew)"
heb = [("מהירות רגעית", "instantaneous velocity"), ("תאוצה רגעית", "instantaneous acceleration"),
       ("כוח הכבידה", "gravitational force (weight)"), ("כוח הקפיץ", "spring force"),
       ("כוח חיכוך סטטי / קינטי", "static / kinetic friction"), ("מתקף", "impulse"), ("תנע", "momentum"),
       ("הספק", "power"), ("עבודה", "work"), ("משפט עבודה-אנרגיה", "work-energy theorem"), ("אנרגיה מכנית", "mechanical energy"),
       ("כוחות לא משמרים", "non-conservative forces"), ("מרכז המסה", "center of mass"),
       ("זווית הסיבוב, מהירות זוויתית, תאוצה זוויתית", "rotation angle, angular velocity, angular acceleration"),
       ("תנועה הרמונית פשוטה", "simple harmonic motion"), ("תנע זוויתי", "angular momentum"),
       ("מומנט פיתול (מומנט כוח)", "torque"), ("מומנט התמד", "moment of inertia"), ("משפט שטיינר", "parallel-axis (Steiner) theorem"),
       ("גוף קשיח", "rigid body"), ("אלמנט אורך במרחב-זמן", "spacetime interval (ds²)"), ("טרנספורמציות לורנץ", "Lorentz transformations"),
       ("חיבור מהירויות", "velocity addition"), ("וקטור תנע-אנרגיה יחסותי", "relativistic 4-momentum")]
for h, e in heb:
    card(S, f'<span dir="rtl" lang="he">{h}</span>', e)

# =====================================================================
# v2 targeted fix: remove "final answer" cards, add replacements and circular dynamics
def _find(s):
    idx = [i for i, c in enumerate(cards) if s in c['front']]
    assert len(idx) == 1, (s, len(idx))
    return idx[0]
def insert_after(anchor, build):
    n0 = len(cards); build(); new = cards[n0:]; del cards[n0:]
    i = _find(anchor); cards[i + 1:i + 1] = new
REMOVED = []
for s in ["Bead at fixed angle", "Spinning hoop: below which", "Hanging mass in a vehicle accelerating", "Same hanging mass: rope tension",
          "Two bodies launched together", "aiming straight across at speed", "Same boat, uniform current", "Dropped from rest with",
          "Train at 20 m/s", "Cable tension on an elevator"]:
    REMOVED.append(cards.pop(_find(s)))

def _b02():
    S = "02 Constant acceleration and projectiles"
    card(S, r"Two bodies moving under gravity only (no air): how does their relative velocity change?", r"It stays constant",
         r"Both have the same acceleration \(\vec g\), so \(\frac{d}{dt}(\vec v_1 - \vec v_2) = 0\).",
         check=lambda: z(sp.diff((v0 - g*t) - (2*v0 - g*t), t)))
insert_after("Shape of a projectile's path", _b02)
def _bdrag():
    S = "02 Constant acceleration and projectiles"
    def chk():
        kk = sp.Symbol('k', positive=True); vf = sp.Function('v')
        sol = sp.dsolve(sp.Eq(vf(t).diff(t), -g - kk*vf(t)), vf(t), ics={vf(0): 0}).rhs
        return z((sol - (-g/kk)) - (0 - (-g/kk))*sp.exp(-kk*t))
    card(S, r"Linear drag, released from rest: how does \(v\) approach the terminal velocity?", r"Exponentially, with time constant \(1/k\)",
         r"The gap \(v - v_t\) shrinks like \(e^{-kt}\): it never quite reaches \(v_t\).", dims=[("t", "1/kd")], check=chk)
insert_after("(\\(y\\) up): terminal velocity?", _bdrag)
def _b04():
    S = "04 Relative velocity"
    card(S, r"Crossing a river: which part of the velocity sets the crossing time?", r"The component perpendicular to the banks",
         r"A current along the banks only shifts where you land, not how long it takes.")
insert_after("Do two frames moving at constant velocity", _b04)
def _b05():
    S = "05 Newton's laws"
    card(S, r"A pendulum hangs in a vehicle accelerating forward. Which way does it tilt, and why?", r"Backward, so the rope can pull the bob forward",
         r"In the ground frame the bob accelerates with the vehicle. Only the rope's horizontal component can supply that \(ma\).")
    card(S, r"Elevator and passenger accelerate together: quickest way to find the cable tension?", r"Treat them as one body of mass \(M + m\)",
         r"The normal force between them is internal and drops out.", dims=[("F", "(M + m)*(g + a)")])
insert_after("Which of \\(x, v, a\\) can change suddenly", _b05)

def _bcirc():
    S = "08 Circular motion"
    v_, T_, N_, f_ = sp.symbols('v T N f', positive=True)
    def solve_pair(eqs, unk):
        return sp.solve(eqs, unk, dict=True)
    card(S, r"Circular motion problem: which axis do you choose first?", r"The radial one, pointing toward the center",
         r"Then the net inward force is \(+mv^2/r\), with no sign mistakes.")
    card(S, r"Radial equation of motion (Newton's 2nd law along the radius)?", r"\(\sum F_{\text{inward}} = \dfrac{mv^2}{r} = m\omega^2 r\)",
         r"Inward forces count positive, outward ones negative.", dims=[("F", "m*v**2/r"), ("F", "m*omega**2*r")])
    card(S, r"Tangential equation of motion?", r"\(\sum F_{\text{tangential}} = ma_t = m\dfrac{dv}{dt}\)", r"It changes the speed; the radial equation changes the direction.",
         dims=[("F", "m*v/t")])
    card(S, r"Non-uniform circular motion: does the total acceleration point to the center?", r"No: it's tilted forward (speeding up) or backward (slowing down)",
         r"\(a_r\) points inward and \(a_t\) along the velocity; the total is their vector sum.")
    card(S, r"Moving in a circle at constant speed: can the net force be zero?", r"No: it must be \(mv^2/r\), toward the center", r"The velocity keeps changing direction, so there is acceleration.")
    card(S, r"A ball on a string moves in a circle and the string breaks. Which way does it go?", r"Along the tangent (straight, in the direction of its velocity at that moment)",
         r"No more inward force, so by Newton's 1st law it keeps its velocity.")
    card(S, r"Period of uniform circular motion?", r"\(T = \dfrac{2\pi r}{v} = \dfrac{2\pi}{\omega}\)", r"One lap is \(2\pi r\) at speed \(v\).", dims=[("t", "r/v"), ("t", "1/omega")])
    card(S, r"Mass on a string, horizontal circle on a frictionless table: what supplies the centripetal force?", r"The tension", r"\(N\) and \(mg\) are vertical and cancel.")
    card(S, r"Bead on a hoop spinning about a vertical axis: what supplies the centripetal force?", r"The horizontal component of the normal force",
         r"\(\vec N\) lies along the hoop's radius; its horizontal part points toward the rotation axis.")
    card(S, r"Car turning on a flat road: what supplies the centripetal force?", r"Static friction from the road")
    card(S, r"Why is it STATIC friction for a turning car (not kinetic)?", r"The tires don't slide sideways on the road", r"If they do slide (skid), it becomes kinetic friction and the car can't hold the curve.")
    card(S, r"Banked curve without friction: what supplies the centripetal force?", r"The horizontal component of the normal force, \(N\sin\theta\)")
    def chk_bank():
        s = solve_pair([N_*sp.sin(th) - m*v_**2/r, N_*sp.cos(th) - m*g], [N_, v_])[0]
        return z(sp.simplify(s[v_]**2/(r*g) - sp.tan(th)))
    card(S, r"Banked curve without friction: how do you link the angle and the speed?", r"Vertical: \(N\cos\theta = mg\). Horizontal: \(N\sin\theta = mv^2/r\). Divide them", r"Dividing cancels \(N\) and \(m\). At that speed no friction is needed.", check=chk_bank)
    card(S, r"Banked curve without friction: is \(N\) bigger or smaller than \(mg\)?", r"Bigger: \(N = mg/\cos\theta\)", r"Only its vertical part \(N\cos\theta\) balances \(mg\).",
         check=lambda: z(sp.solve(N_*sp.cos(th) - m*g, N_)[0] - m*g/sp.cos(th)))
    card(S, r"Conical pendulum (bob on a string circling below the pivot): what does each part of \(T\) do?", r"Vertical part balances \(mg\); horizontal part supplies \(mv^2/r\)")
    card(S, r"Conical pendulum with string length \(L\) at angle \(\theta\) from the vertical: radius of the circle?", r"\(r = L\sin\theta\) (not \(L\))",
         r"The radius is the distance from the rotation axis.", dims=[("r", "l*sin(th)")])
    def chk_cone():
        s = solve_pair([T_*sp.sin(th) - m*v_**2/r, T_*sp.cos(th) - m*g], [T_, v_])[0]
        return z(sp.simplify(s[v_]**2/(r*g) - sp.tan(th)))
    card(S, r"Conical pendulum and banked curve: what do they have in common?", r"Same setup: one tilted force (\(T\) or \(N\)), vertical part cancels \(mg\), horizontal part gives \(mv^2/r\)", r"So once you've solved one, you've solved the other. Here \(\theta\) is the force's angle from the vertical.", check=chk_cone)
    card(S, r"Vertical circle on a string: tension at the BOTTOM?", r"\(T = mg + \dfrac{mv^2}{r}\)", r"Inward is up: \(T - mg = mv^2/r\). The tension is largest here.",
         dims=[("F", "m*g + m*v**2/r")], check=lambda: z(sp.solve(T_ - m*g - m*v_**2/r, T_)[0] - (m*g + m*v_**2/r)))
    card(S, r"Vertical circle on a string: tension at the TOP?", r"\(T = \dfrac{mv^2}{r} - mg\)", r"Inward is down: \(T + mg = mv^2/r\).",
         dims=[("F", "m*v**2/r - m*g")], check=lambda: z(sp.solve(T_ + m*g - m*v_**2/r, T_)[0] - (m*v_**2/r - m*g)))
    def chk_loop():
        vt, vb = sp.symbols('v_t v_b', positive=True)
        return z(sp.solve(sp.Rational(1, 2)*m*vb**2 - (sp.Rational(1, 2)*m*vt**2 + m*g*2*R), vb**2)[0] - (vt**2 + 4*g*R))
    card(S, r"Vertical circle (no friction): how do you relate the speeds at the top and bottom?", r"Energy conservation between the two points (height difference \(2R\))", r"The tension is always perpendicular to the velocity, so it does no work. The speed still changes, because gravity does work.", check=chk_loop)
    card(S, r"Mass on a light ROD in a vertical circle: minimum speed at the top?", r"Anything above 0", r"A rod can push as well as pull. A string can only pull, so it needs \(v \ge \sqrt{gR}\).")
    card(S, r"Car over the top of a hill of radius \(r\): normal force?", r"\(N = mg - \dfrac{mv^2}{r}\) (feels lighter)",
         r"Inward is down: \(mg - N = mv^2/r\). At \(v^2 = gr\) the car loses contact.", dims=[("F", "m*g - m*v**2/r")],
         check=lambda: z(sp.solve(m*g - N_ - m*v_**2/r, N_)[0] - (m*g - m*v_**2/r)))
    card(S, r"Car at the bottom of a dip of radius \(r\): normal force?", r"\(N = mg + \dfrac{mv^2}{r}\) (feels heavier)", r"Inward is up: \(N - mg = mv^2/r\).",
         dims=[("F", "m*g + m*v**2/r")], check=lambda: z(sp.solve(N_ - m*g - m*v_**2/r, N_)[0] - (m*g + m*v_**2/r)))
    card(S, r"Should you draw a \"centrifugal force\" in a free-body diagram?", r"No, not in an inertial (ground) frame",
         r"Only real forces go in the diagram. The outward \"push\" you feel in a turning car is your body tending to go straight.")
insert_after("Mass on a string in a vertical circle", _bcirc)

OLD_FRONTS = {'Projectile (no air): how do you find the time to reach the top?': 'Projectile (no air): time to reach the top?', 'Projectile (no air): how do you find the max height?': 'Projectile (no air): max height above the launch point?', 'Projectile (no air): how do you find the time of flight?': 'Projectile (no air), landing at launch height: time of flight?', 'Projectile (no air): how do you find where it lands?': 'Projectile (no air), landing at launch height: range?', 'Why is \\(45^\\circ\\) the best launch angle on level ground (no air)?': 'Launch angle for maximum range (level ground, no air)?', 'Projectile landing higher or lower than it started: what changes in the method?': 'When does the range formula \\(R = v_0^2\\sin 2\\theta/g\\) NOT apply?', 'Block sliding DOWN a slope with kinetic friction: the two equations?': 'Block sliding DOWN a slope with kinetic friction: acceleration?', 'Atwood machine (\\(m_1 \\gt m_2\\), ideal pulley): the two equations?': 'Atwood machine (\\(m_1\\) vs \\(m_2\\), ideal pulley): acceleration?', 'Atwood machine: once you have \\(a\\), how do you get \\(T\\)?': 'Atwood machine: rope tension?', 'Block \\(m_1\\) on a frictionless table pulled by hanging \\(m_2\\): the two equations?': 'Block \\(m_1\\) on a frictionless table pulled by hanging \\(m_2\\) (ideal pulley): acceleration?', 'Car on a flat curve: how do you find the max speed without skidding?': 'Car on a flat curve of radius \\(r\\): max speed without skidding?', 'Mass on a string in a vertical circle: how do you find the minimum speed at the top?': 'Mass on a string in a vertical circle: minimum speed at the top?', 'Banked curve without friction: how do you link the angle and the speed?': 'Banked curve without friction: relation between the angle and the speed?', 'Conical pendulum and banked curve: what do they have in common?': 'Conical pendulum and banked curve: what do they have in common?', 'Vertical circle (no friction): how do you relate the speeds at the top and bottom?': 'Vertical circle (no friction): speeds at the bottom and top?', '1D elastic collision: which two equations do you solve?': "1D elastic, \\(m_2\\) at rest: final \\(v_1'\\)?", 'Rolling without slipping down a slope: how do you find the acceleration?': 'Rolling without slipping down a slope \\(\\alpha\\): acceleration?', '"Find the tension": vector or magnitude?': '"Find the tension \\(T\\)": a vector or a magnitude?'}

# =====================================================================
# Nov 8: vector forms with unit vectors (polar acceleration vector; circle v, a and their unit vectors)
def _bpolar_vec():
    S = "03 Polar coordinates"
    card(S, r"Acceleration vector in polar coordinates?",
         r"\(\vec a = (\ddot r - r\dot\theta^2)\,\hat r\)<br>\(+\ (r\ddot\theta + 2\dot r\dot\theta)\,\hat\theta\)",
         r"Differentiate \(\vec v = \dot r\hat r + r\dot\theta\hat\theta\), using \(\dot{\hat r} = \dot\theta\hat\theta\) and \(\dot{\hat\theta} = -\dot\theta\hat r\). Each component goes with its own unit vector.",
         dims=[("a", "rdd - r*thd**2 + r*thdd + rd*thd")],
         check=lambda: vz(acc - ((RR.diff(t, 2) - RR*TH.diff(t)**2)*rh + (RR*TH.diff(t, 2) + 2*RR.diff(t)*TH.diff(t))*thh)))
insert_after("Tangential component of acceleration", _bpolar_vec)

def _bcirc_vec():
    S = "08 Circular motion"
    W = sp.Symbol('omega', positive=True)
    pc = pos.subs(RR, r).doit()                 # circle: r constant, theta(t) anything
    vc, ac = pc.diff(t), pc.diff(t, 2)
    card(S, r"Circular motion (\(r\) constant): velocity vector with unit vectors?", r"\(\vec v = r\dot\theta\,\hat\theta = r\omega\,\hat\theta\)",
         r"Set \(\dot r = 0\) in \(\vec v = \dot r\hat r + r\dot\theta\hat\theta\). The velocity has no \(\hat r\) part: it is always tangent to the circle.",
         dims=[("v", "r*thd"), ("v", "r*omega")], check=lambda: vz(vc - r*TH.diff(t)*thh))
    card(S, r"Circular motion (\(r\) constant): acceleration vector with unit vectors?", r"\(\vec a = -r\dot\theta^2\,\hat r + r\ddot\theta\,\hat\theta\)",
         r"Set \(\dot r = \ddot r = 0\) in the general polar \(\vec a\). The \(\hat r\) part turns the velocity; the \(\hat\theta\) part changes the speed.",
         dims=[("a", "r*thd**2 + r*thdd")], check=lambda: vz(ac - (-r*TH.diff(t)**2*rh + r*TH.diff(t, 2)*thh)))
    card(S, r"Uniform circular motion: acceleration vector with unit vectors?", r"\(\vec a = -\omega^2 r\,\hat r\)",
         r"Constant speed means \(\ddot\theta = 0\), so only the \(\hat r\) part is left. The minus sign is how \"toward the center\" shows up in the math.",
         dims=[("a", "omega**2*r")], check=lambda: vz(ac.subs(TH, W*t).doit() - (-W**2*r*rh.subs(TH, W*t))))
    card(S, r"Uniform circular motion, origin at the center: \(\vec a\) in terms of the position \(\vec r\)?", r"\(\vec a = -\omega^2\,\vec r\)",
         r"\(\vec r = r\hat r\), so \(-\omega^2 r\hat r = -\omega^2\vec r\). Each of \(x\) and \(y\) obeys \(\ddot x = -\omega^2 x\), like SHM.",
         dims=[("a", "omega**2*r")], check=lambda: vz(pc.subs(TH, W*t).doit().diff(t, 2) + W**2*pc.subs(TH, W*t).doit()))
    def chk_vhat():   # counterclockwise = theta increasing; clockwise flips the sign
        ok = []
        for th_t, sgn in [(t + t**2, 1), (2*t, 1), (-3*t, -1), (-t - t**3, -1)]:
            vv = vc.subs(TH, th_t).doit()
            vhat = vv / sp.sqrt(sp.simplify(vv.dot(vv)))
            ok.append(vz(vhat - sgn*thh.subs(TH, th_t)))
        return all(ok)
    card(S, r"Counterclockwise circular motion: unit vector of \(\vec v\) in \(\hat\imath, \hat\jmath\)?", r"\(\hat v = \hat\theta = -\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath\)",
         r"The velocity is tangent to the circle, along \(\hat\theta\). Clockwise (\(\dot\theta \lt 0\)) flips it: \(\hat v = -\hat\theta\).", check=chk_vhat)
    def chk_ahat():   # uniform motion, either direction
        ok = []
        for w_ in (W, -W):
            aa = ac.subs(TH, w_*t).doit()
            ahat = aa / sp.sqrt(sp.simplify(aa.dot(aa)))
            ok.append(vz(ahat + rh.subs(TH, w_*t)))
        return all(ok)
    card(S, r"Uniform circular motion: unit vector of \(\vec a\) in \(\hat\imath, \hat\jmath\)?", r"\(\hat a = -\hat r = -\cos\theta\,\hat\imath - \sin\theta\,\hat\jmath\)",
         r"The acceleration points to the center, opposite \(\hat r\), in either direction of motion. If the speed changes, \(\vec a\) tilts and this no longer holds.", check=chk_ahat)
insert_after("Speed on a circle from angular velocity?", _bcirc_vec)

# =====================================================================
# Nov 8 (b): tangential / normal split of the acceleration; inertial frame card
def _bnewton_frame():
    S = "05 Newton's laws"
    card(S, f"Inertial frame ({'<span dir=\"rtl\" lang=\"he\" style=\"unicode-bidi:isolate\">מערכת ייחוס אינרציאלית</span>'})?",
         r"A frame where Newton's 1st law holds: a body with no net force moves at constant velocity",
         r"The ground is (nearly) one. A frame moving at constant velocity relative to an inertial frame is inertial too.")
insert_after("Newton's 3rd law?", _bnewton_frame)

HE = lambda h: f'<span dir="rtl" lang="he" style="unicode-bidi:isolate">{h}</span>'
def _rand_path(seed):
    # a smooth 3D path with non-constant speed; returns position as sympy vector of t
    rr = __import__('random').Random(seed); c = [rr.uniform(-1.5, 1.5) for _ in range(9)]
    return sp.Matrix([c[0]*t + c[1]*t**2 + sp.sin(c[2]*t + 1), c[3]*t**2 + c[4]*sp.cos(t) + c[5]*t**3, c[6]*t + c[7]*sp.exp(c[8]*t/2)])
def _num(vec, t0): return np.array([float(x.subs(t, t0)) for x in vec])
def _osc_radius(P, t0, h=1e-3):
    # independent: radius of the circle through three nearby points of the path
    A, B, C = (_num(P, t0 - h), _num(P, t0), _num(P, t0 + h))
    a_, b_, c_ = np.linalg.norm(B - C), np.linalg.norm(A - C), np.linalg.norm(A - B)
    area = np.linalg.norm(np.cross(B - A, C - A)) / 2
    return a_*b_*c_ / (4*area)
def _tn_cases():
    for seed in range(6):
        P = _rand_path(seed); V = P.diff(t); A_ = P.diff(t, 2)
        for t0 in (0.3, 0.9):
            yield P, V, A_, t0
def _bpath():
    S = "08 Circular motion"
    card(S, f"Splitting \\(\\vec a\\) along a curved path: the two parts?", r"\(\vec a = a_t\,\hat t + a_n\,\hat n\)",
         f"\\(a_t\\): tangential ({HE('תאוצה משיקית')}), along the velocity. \\(a_n\\): normal ({HE('תאוצה נורמלית')}), perpendicular to it, toward the inside of the curve.")
    card(S, r"The unit vector \(\hat t\) in \(\vec a = a_t\hat t + a_n\hat n\)?", r"\(\hat t = \dfrac{\vec v}{|\vec v|}\)", r"It points along the velocity, so it is tangent to the path.")
    card(S, r"In \(\vec a = a_t\hat t + a_n\hat n\), what does each part do?", r"\(a_t\) changes the speed; \(a_n\) changes the direction",
         r"\(a_n\) is the centripetal part. On a straight line \(a_n = 0\); at constant speed \(a_t = 0\).")
    def chk_from_v():   # v = v t_hat  ->  a = v' t_hat + v t_hat' with t_hat' perpendicular to t_hat
        for P, V, A_, t0 in _tn_cases():
            sp_ = sp.sqrt(V.dot(V)); th_ = V/sp_
            lhs = _num(A_, t0); rhs = float(sp_.diff(t).subs(t, t0))*_num(th_, t0) + float(sp_.subs(t, t0))*_num(th_.diff(t), t0)
            assert np.allclose(lhs, rhs, atol=1e-9) and abs(_num(th_, t0) @ _num(th_.diff(t), t0)) < 1e-9
        return True
    card(S, r"Where does \(\vec a = a_t\hat t + a_n\hat n\) come from?", r"Write \(\vec v = v\,\hat t\) and differentiate: \(\vec a = \dot v\,\hat t + v\,\dot{\hat t}\)",
         r"\(\hat t\) has constant length 1, so \(\dot{\hat t}\) is perpendicular to it. That second term is the \(a_n\hat n\) part.", check=chk_from_v)
    def chk_at():
        for P, V, A_, t0 in _tn_cases():
            v_, a_ = _num(V, t0), _num(A_, t0); h = 1e-5
            dspeed = (np.linalg.norm(_num(V, t0 + h)) - np.linalg.norm(_num(V, t0 - h))) / (2*h)
            assert abs(a_ @ v_ / np.linalg.norm(v_) - dspeed) < 1e-6
        return True
    card(S, r"Tangential acceleration \(a_t\) from \(\vec a\) and \(\vec v\)?", r"\(a_t = \dfrac{\vec a\cdot\vec v}{|\vec v|}\)",
         r"It is the projection of \(\vec a\) on the direction of motion. Negative means the body is slowing down.", dims=[("a", "a*v/v")], check=chk_at)
    card(S, r"Tangential acceleration \(a_t\) in terms of the speed?", r"\(a_t = \dfrac{d|\vec v|}{dt}\)",
         r"Differentiate \(|\vec v|^2 = \vec v\cdot\vec v\): \(2|\vec v|\frac{d|\vec v|}{dt} = 2\,\vec a\cdot\vec v\).", dims=[("a", "v/t")], check=chk_at)
    def chk_an():
        for P, V, A_, t0 in _tn_cases():
            v_, a_ = _num(V, t0), _num(A_, t0); at = a_ @ v_ / np.linalg.norm(v_)
            perp = a_ - at * v_ / np.linalg.norm(v_)           # independent: the part of a perpendicular to v
            assert abs(np.linalg.norm(np.cross(a_, v_)) / np.linalg.norm(v_) - np.linalg.norm(perp)) < 1e-9
            assert abs(np.sqrt(a_ @ a_ - at**2) - np.linalg.norm(perp)) < 1e-9
        return True
    card(S, r"Normal acceleration \(a_n\) from \(\vec a\) and \(\vec v\)?", r"\(a_n = \dfrac{|\vec a\times\vec v|}{|\vec v|}\)",
         r"\(|\vec a\times\vec v| = |\vec a||\vec v|\sin\varphi\), and \(|\vec a|\sin\varphi\) is the part of \(\vec a\) perpendicular to \(\vec v\).", dims=[("a", "a*v/v")], check=chk_an)
    card(S, r"Normal acceleration \(a_n\) from \(|\vec a|\) and \(a_t\)?", r"\(a_n = \sqrt{a^2 - a_t^2}\)", r"\(a_t\) and \(a_n\) are perpendicular, so \(a^2 = a_t^2 + a_n^2\).",
         dims=[("a", "sqrt(a**2 - a**2)")], check=chk_an)
    def chk_rho():
        for P, V, A_, t0 in _tn_cases():
            v_, a_ = _num(V, t0), _num(A_, t0)
            an = np.linalg.norm(np.cross(a_, v_)) / np.linalg.norm(v_)
            rho = _osc_radius(P, t0)
            assert abs(an - (v_ @ v_) / rho) < 1e-4 * max(1, an), (an, (v_ @ v_) / rho)
        return True
    card(S, r"Normal acceleration \(a_n\) from the speed and the radius of curvature \(\rho\)?", r"\(a_n = \dfrac{v^2}{\rho}\)",
         f"\\(\\rho\\) ({HE('רדיוס עקמומיות')}) is the radius of the circle that best fits the path at that point. On a circle \\(\\rho = r\\), giving \\(v^2/r\\).",
         dims=[("a", "v**2/r")], check=chk_rho)
insert_after("Non-uniform circular motion: does the total acceleration", _bpath)

def _bmist_at():
    S = "09 Common mistakes"
    card(S, r"Is \(a_t\) the same as \(\left|\dfrac{d\vec v}{dt}\right|\)?", r"No: \(a_t = \dfrac{d|\vec v|}{dt}\) (change of speed); \(\left|\dfrac{d\vec v}{dt}\right|\) is the whole \(|\vec a|\)",
         r"At constant speed on a circle, \(a_t = 0\) but \(|\vec a| = v^2/r\).")
insert_after("Equal force sizes in a 3rd-law pair", _bmist_at)

# =====================================================================
# Nov 12 audit: missing basic method / meaning / common-mistake cards (checked against tutorials 1-3)
def _audit_nov12():
    K, CA, RV, NL, FO, PU = ("01 Kinematics basics", "02 Constant acceleration and projectiles", "04 Relative velocity",
                             "05 Newton's laws", "06 Forces", "07 Pulleys and constraints")
    card(K, r"Average acceleration?", r"\(\vec a_{\text{avg}} = \dfrac{\Delta\vec v}{\Delta t}\)", r"Same idea as average velocity, one derivative up.", dims=[("a", "v/t")])
    card(K, r"A body's velocity is zero at some instant. Is its acceleration zero then?", r"Not necessarily",
         r"A ball at the top of its flight has \(v = 0\) but \(a = g\) downward. Acceleration is the rate of change of \(v\), not \(v\) itself.")
    def chk_speedup():
        vx, vy = sp.Function('vx')(t), sp.Function('vy')(t)
        return z(sp.diff(vx**2 + vy**2, t) - 2*(vx.diff(t)*vx + vy.diff(t)*vy))
    card(K, r"When is a body speeding up, in terms of \(\vec a\) and \(\vec v\)?", r"When \(\vec a\cdot\vec v \gt 0\): the acceleration has a component along the velocity",
         r"\(\frac{d}{dt}|\vec v|^2 = 2\,\vec a\cdot\vec v\). A negative \(a\) alone doesn't mean slowing down.", check=chk_speedup)
    card(K, r"Do physical results depend on your choice of origin and axes?", r"No: the components change, but the physics doesn't",
         r"So choose axes that make the components simple, for example one axis along the acceleration.")
    card(CA, r"When may you use \(v = v_0 + at\) and \(x = x_0 + v_0t + \frac12at^2\)?", r"Only when the acceleration is constant",
         r"They come from integrating a constant \(a\). If \(a\) depends on \(t\), \(v\) or \(x\), integrate or solve the differential equation.")
    card(CA, r"The acceleration is given as a function of velocity, \(a(v)\): how do you find \(v(t)\)?", r"Separate variables: \(\dfrac{dv}{a(v)} = dt\), then integrate both sides",
         r"\(a = dv/dt\) is a differential equation for \(v\). Example: linear drag.", dims=[("v/a", "t")])
    def chk_avdv():
        xf = sp.Function('x')(t); vf = sp.Function('V')
        return z(sp.diff(vf(xf), t) - vf(xf).diff(xf)*xf.diff(t))
    card(CA, r"The acceleration is given as a function of position, \(a(x)\): how do you find \(v(x)\)?", r"Use \(a = v\,\dfrac{dv}{dx}\), so \(v\,dv = a(x)\,dx\)",
         r"Chain rule: \(\frac{dv}{dt} = \frac{dv}{dx}\frac{dx}{dt}\). Then integrate both sides between two positions.", dims=[("a", "v*v/x")], check=chk_avdv)
    card(RV, r"Position in frame S, from the position \(\vec r\,'\) in a frame S′ whose origin is at \(\vec R\)?", r"\(\vec r = \vec R + \vec r\,'\)",
         r"Vector addition (the triangle rule). Differentiating it gives the relative-velocity rule.", dims=[("r", "r + r")])
    card(RV, r"\(\vec v_{AB}\) in terms of \(\vec v_{BA}\)?", r"\(\vec v_{AB} = -\vec v_{BA}\)", r"If B sees A moving east, A sees B moving west at the same speed.", dims=[("v", "v")])
    card(RV, r"Two moving bodies: a trick that often simplifies the problem?", r"Work in the frame where one of the bodies is at rest",
         r"Then only one body moves, with the relative velocity. Valid as is when that frame is inertial.")
    card(NL, r"General recipe for a Newton's-laws problem?", r"Per body: free-body diagram, axes, \(\sum F = ma\) on each axis; then add the constraints and count unknowns",
         r"The constraints (ropes, surfaces) supply the missing equations.")
    card(NL, r"Net force on a massless object (ideal rope, ideal pulley, a junction)?", r"Zero, whatever its acceleration",
         r"\(\sum\vec F = m\vec a\) with \(m = 0\). That's why the tension is the same along a massless rope.")
    card(NL, r"Two blocks pushed together: how do you find the contact force between them?", r"Treat both as one body to get \(a\), then apply Newton's 2nd law to one block alone",
         r"The contact force is internal to the pair, so it only shows up when you isolate one block.")
    card(FO, r"How do you decide whether a block will start to slide?", r"Assume it doesn't, compute the static friction needed, and compare it with \(\mu_s N\)",
         r"If the needed friction is larger than \(\mu_s N\), it slides, and the friction becomes \(\mu_k N\).")
    card(FO, r"The direction of static friction is unknown: what do you do?", r"Pick a direction; a negative result means it points the other way",
         r"Static friction adjusts itself, so its direction comes out of the equations.")
    card("09 Common mistakes", r"Does friction always oppose a body's motion?", r"No: it opposes the relative sliding between the two surfaces",
         r"Static friction is what pushes a walking person, or an accelerating car, forward.")
    card(PU, r"Movable pulley: how do you get the relation between the accelerations?", r"Write the rope's length in terms of the positions, then differentiate twice",
         r"The length is constant, so its second derivative is zero. The signs come out automatically.")
    card("11 Potential energy and conservation" + AHEAD, r"Energy or Newton's laws: which one do you use?", r"Energy for speeds at given positions; Newton when you need forces, accelerations or time",
         r"Energy conservation has no time in it, and it skips forces that do no work.")
    def chk_anyshm():
        w, c0, A_, ph = sp.symbols('omega c0 A phi', positive=True); xx = c0/w**2 + A_*sp.cos(w*t + ph)
        return z(xx.diff(t, 2) - (-w**2*xx + c0))
    card("17 Harmonic motion" + AHEAD, r"How do you find the oscillation frequency of any system?", r"Bring its equation of motion to the form \(\ddot x = -\omega^2 x\) + constant; read off \(\omega\)",
         r"\(\omega\) is the square root of the coefficient of \(x\). A constant term only shifts the equilibrium point.", check=chk_anyshm)
_audit_nov12()
import why_add; why_add.apply(cards)   # final clarity audit (Nov 12): Why texts for cards that had none

# Nov 20: K&K chapter 4 (Momentum), two new subdecks at the end (see ch4_cards.py)
import ch4_cards; ch4_cards.add(card, z, close)
# Nov 20 (b): whole-deck audit against K&K, cards added to the existing subdecks (see kk_audit.py)
import kk_audit; kk_audit.add(card, z, close, AHEAD)

# Nov 20 (c): cards that used an idea from a later K&K chapter than their subdeck are moved to the right
# subdeck. Their note IDs stay the same: the GUID is still computed from the ORIGINAL subdeck (guid_sub),
# and build.py creates the decks in the original order, so no deck ID moves either. Anki does not move
# existing cards on import: the tag "moved_20nov" lets Yadin move them once with Browse > Change Deck.
MOVED = {   # front (start) -> new subdeck
 "Can internal forces change a system's total momentum?": "10 Work, energy and power" + AHEAD,
 "Two bodies at rest push apart: which one gets more kinetic energy?": "10 Work, energy and power" + AHEAD,
 "Force \\(\\times\\) time gives the change of what?": "10 Work, energy and power" + AHEAD,
 "Cart loaded with sand at constant speed": "10 Work, energy and power" + AHEAD,
 "Uniform circular motion: does the net force do work?": "10 Work, energy and power" + AHEAD,
 "Kinetic energy of a system (course sheet)?": "10 Work, energy and power" + AHEAD,
 "Vertical circle (no friction): how do you relate the speeds": "11 Potential energy and conservation" + AHEAD,
 "Gravitational potential energy of a system?": "11 Potential energy and conservation" + AHEAD,
 "A ball dropped from height \\(h\\) bounces back up": "13 Collisions" + AHEAD,
 "Atwood machine whose pulley has moment of inertia": "15 Torque and angular momentum" + AHEAD,
}
for _key, _new in MOVED.items():
    _m = [c for c in cards if c['front'].startswith(_key)]
    assert len(_m) == 1, (_key, len(_m))
    _c = _m[0]; _c['guid_sub'] = _c['sub']; _c['sub'] = _new; _c['moved'] = True

# Nov 20 (i): tutorial weeks 4-6 gaps (existing subdecks) + NEW subdecks 22 (K&K ch. 9, non-inertial frames)
# and 23 (K&K ch. 10, central forces), both in the official syllabus of 203-1-1281. See nov20_tutorials_ch9_10.py.
import nov20_tutorials_ch9_10; nov20_tutorials_ch9_10.add(card, z, close, AHEAD)

# Nov 22: three general mass-flow cards (equal in/out flows, several flows, momentum carried away),
# into the existing subdeck 21 (renamed 12 below). See nov22_mass_flow.py.
import nov22_mass_flow; nov22_mass_flow.add(card, z, close)

# Nov 21: subdecks renumbered to follow the order of K&K (2nd ed.). Yadin asked for book order.
# Anki lists subdecks alphabetically, so the number prefix IS the order. Cards keep their subdeck.
# Note IDs do not change: the GUID is computed from the ORIGINAL subdeck name (guid_sub), and build.py
# still gives deck IDs in the original first-appearance order. Anki matches decks by NAME on import,
# so Yadin renames the same subdecks once in Anki (Rename prefills the old name; only the number changes).
# 00-09 keep their numbers: 01-08 are K&K ch. 1-3, and 09 "Common mistakes" is about ch. 1-3 only.
RENAME = {   # original subdeck name -> new name
 "12 Momentum and systems" + AHEAD:                        "10 Momentum and systems" + AHEAD,              # ch. 4
 "20 Momentum, center of mass, impulse (K&K 4.1-4.6)":     "11 Momentum, center of mass, impulse (K&K 4.1-4.6)",
 "21 Mass flow, rockets, momentum flux (K&K 4.7-4.10)":    "12 Mass flow, rockets, momentum flux (K&K 4.7-4.10)",
 "10 Work, energy and power" + AHEAD:                      "13 Work, energy and power" + AHEAD,            # ch. 5
 "11 Potential energy and conservation" + AHEAD:           "14 Potential energy and conservation" + AHEAD,
 "13 Collisions" + AHEAD:                                  "15 Collisions" + AHEAD,                        # ch. 6
 "14 Rotation kinematics" + AHEAD:                         "16 Rotation kinematics" + AHEAD,               # ch. 7
 "15 Torque and angular momentum" + AHEAD:                 "17 Torque and angular momentum" + AHEAD,
 "16 Rigid bodies" + AHEAD:                                "18 Rigid bodies" + AHEAD,                      # ch. 7-8
 "22 Non-inertial frames (K&K ch. 9)":                     "19 Non-inertial frames (K&K ch. 9)",
 "23 Central forces and orbits (K&K ch. 10)" + AHEAD:      "20 Central forces and orbits (K&K ch. 10)" + AHEAD,
 "17 Harmonic motion" + AHEAD:                             "21 Harmonic motion" + AHEAD,                   # ch. 11 (damping, Q)
 "18 Special relativity" + AHEAD:                          "22 Special relativity" + AHEAD,                # ch. 12-14
 "19 Formula sheet terms (Hebrew)":                        "23 Formula sheet terms (Hebrew)",              # all chapters: last
}
_subs = {c['sub'] for c in cards}
assert set(RENAME) <= _subs, set(RENAME) - _subs
assert len(set(RENAME.values())) == len(RENAME) and not (set(RENAME.values()) & (_subs - set(RENAME)))
for c in cards:
    c.setdefault('guid_sub', c['sub'])      # ID key stays the original subdeck name
    c['sub'] = RENAME.get(c['sub'], c['sub'])
