# Nov 20 (i): Math Methods audited against the course's tutorials 1-5, the extra handouts (complex numbers,
# inverse functions, curvilinear coordinates, partial-derivative slides), the exam formula sheet and the
# 2026 last-lecture review problems. Cards are appended to the EXISTING subdecks (no new subdeck).
# Every formula has an independent check (sympy derivation done another way, or numbers).
import math, random
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

def add(card, H, z, close, numeq):
    rnd = random.Random(29)
    def ok(c, msg="check failed"):
        assert c, msg
        return True
    L1, L2, L3, L4 = "L01 Vectors", "L02 Functions and derivatives", "L03 Taylor series", "L04 Integrals"
    L5, L7, L8, L10 = "L05 Curves and curvilinear coordinates", "L07 Second-order ODEs", "L08 Multivariable functions", "L10 Vector fields"
    x, y, s = sp.symbols('x y s', real=True)

    # ---------------- L01: lines and planes (tutorial 1, review problem 15) ----------------
    def chk_line():
        A, B = np.array([1.0, 0, -2]), np.array([9.0, 32, 14])
        d = B - A
        return ok(all(np.allclose(np.cross((A + lam_*d) - A, d), 0) for lam_ in (-1.3, 0.4, 2.0)))
    card(L1, r"Straight line through the point \(\vec a\) in the direction \(\vec b\)?", r"\(\vec r = \vec a + \lambda\vec b\), with \(\lambda\) any real number",
         r"Each \(\lambda\) gives one point of the line. Through two points \(A, B\): take \(\vec b = \vec B - \vec A\).", check=chk_line)
    def chk_plane():
        N = np.array([2.0, -1, 3]); r0 = np.array([1.0, 4, -2]); d_ = N@r0
        for _ in range(10):
            u_ = np.cross(N, np.array([rnd.uniform(-1, 1) for _ in range(3)]))   # any direction inside the plane
            p_ = r0 + rnd.uniform(-3, 3)*u_
            ok(abs(N@p_ - d_) < 1e-12)
        return True
    card(L1, r"Plane through \(\vec r_0\) with normal \(\vec N = (a, b, c)\)?", r"\(\vec N\cdot(\vec r - \vec r_0) = 0\), i.e. \(ax + by + cz = d\) with \(d = \vec N\cdot\vec r_0\)",
         r"\(\vec r - \vec r_0\) lies in the plane exactly when it is perpendicular to the normal.", check=chk_plane)
    def chk_3pts():
        P1, P2, P3 = np.array([1.0, 2, 3]), np.array([1.0, 0, 2]), np.array([2.0, 4, 2])
        N = np.cross(P2 - P1, P3 - P1); d_ = N@P1
        return ok(abs(N@P2 - d_) < 1e-12 and abs(N@P3 - d_) < 1e-12 and np.allclose(np.cross(N, [4, -1, 2]), 0))
    card(L1, r"Plane through three points \(P_1, P_2, P_3\): how do you get its normal?", r"\(\vec N = (\vec P_2 - \vec P_1)\times(\vec P_3 - \vec P_1)\)",
         r"Both differences lie in the plane, and their cross product is perpendicular to both. Then get \(d\) by putting one of the points into \(ax + by + cz = d\).",
         check=chk_3pts)
    def chk_meet():
        # tutorial 1: line (1,0,-2) + lam (1,4,2) meets 4x - y + 2z = 8 at lam = 2, point (3,8,2)
        lam_ = sp.Symbol('lam'); pt = sp.Matrix([1, 0, -2]) + lam_*sp.Matrix([1, 4, 2])
        sol = sp.solve(4*pt[0] - pt[1] + 2*pt[2] - 8, lam_)
        return ok(sol == [2] and list(pt.subs(lam_, 2)) == [3, 8, 2])
    card(L1, r"Where does the line \(\vec r = \vec a + \lambda\vec b\) cross the plane \(ax + by + cz = d\)?", r"Put \(x(\lambda), y(\lambda), z(\lambda)\) into the plane's equation and solve for \(\lambda\)",
         r"That \(\lambda\) gives the crossing point. No solution: the line is parallel to the plane; every \(\lambda\) works: the line lies in the plane.", check=chk_meet)
    def chk_dist():
        a_, b_, c_, d_ = 2.0, -3.0, 6.0, 14.0
        # minimise |r|^2 on the plane numerically along random in-plane directions
        N = np.array([a_, b_, c_]); foot = d_/(N@N)*N
        for _ in range(20):
            p_ = foot + np.cross(N, np.array([rnd.uniform(-1, 1) for _ in range(3)]))
            ok(np.linalg.norm(p_) >= np.linalg.norm(foot) - 1e-12)
        return close(np.linalg.norm(foot), abs(d_)/math.sqrt(a_**2 + b_**2 + c_**2))
    card(L1, r"Distance from the origin to the plane \(ax + by + cz = d\)?", r"\(\dfrac{|d|}{\sqrt{a^2 + b^2 + c^2}}\)",
         r"The shortest path is along the normal \((a, b, c)\): the foot is \(\lambda(a, b, c)\) with \(\lambda = \frac{d}{a^2+b^2+c^2}\).", check=chk_dist)
    def chk_cos():
        A_ = np.array([1.2, -0.3, 2.0]); C_ = np.array([0.5, 1.7, -0.4]); B_ = A_ - C_
        th_ = math.acos(A_@C_/np.linalg.norm(A_)/np.linalg.norm(C_))
        return close(B_@B_, A_@A_ + C_@C_ - 2*np.linalg.norm(A_)*np.linalg.norm(C_)*math.cos(th_))
    card(L1, r"How do you get the law of cosines from vectors?", r"Write \(\vec B = \vec A - \vec C\) and square: \(B^2 = A^2 + C^2 - 2\vec A\cdot\vec C\)",
         r"\(\vec B\cdot\vec B = (\vec A - \vec C)\cdot(\vec A - \vec C)\), and \(\vec A\cdot\vec C = AC\cos\theta\).", check=chk_cos)

    # ---------------- L02: inverse functions, inverse trig, hyperbolic functions ----------------
    card(L2, r"How do you find a formula for \(f^{-1}\)?", r"Solve \(y = f(x)\) for \(x\), then rename \(y \to x\)",
         r"Example: \(y = 2x + 3\) gives \(x = \frac{y - 3}{2}\), so \(f^{-1}(x) = \frac{x - 3}{2}\).",
         check=lambda: z((2*((x - 3)/2) + 3) - x))
    def chk_reflect():
        for x0 in (0.3, 1.1, 2.5):
            y0 = math.exp(x0)                     # (x0, e^x0) on the graph of exp; (y0, x0) must be on ln
            close(math.log(y0), x0)
        return True
    card(L2, r"Graph of \(f^{-1}\) from the graph of \(f\)?", r"Reflect it across the line \(y = x\)",
         r"If \((a, b)\) is on the graph of \(f\), then \((b, a)\) is on the graph of \(f^{-1}\).", check=chk_reflect)
    def chk_arctan():
        return ok(all(-math.pi/2 < math.atan(v_) < math.pi/2 for v_ in (-1e6, -3, 0, 2, 1e6)) and close(math.tan(math.atan(5.0)), 5.0))
    card(L2, r"\(\arctan x\): domain and range?", r"Domain: all real \(x\). Range: \(-\frac{\pi}{2} \lt \arctan x \lt \frac{\pi}{2}\)",
         r"\(\tan\) is restricted to \(-\frac\pi2 \lt x \lt \frac\pi2\), where it is one-to-one and takes every real value.", check=chk_arctan)
    def chk_arcsin():
        return ok(all(-math.pi/2 <= math.asin(v_) <= math.pi/2 for v_ in (-1, -0.3, 0.9, 1)))
    card(L2, r"\(\arcsin x\): domain and range?", r"Domain: \(-1 \le x \le 1\). Range: \(-\frac{\pi}{2} \le \arcsin x \le \frac{\pi}{2}\)",
         r"\(\sin\) only takes values in \([-1, 1]\), and on \([-\frac\pi2, \frac\pi2]\) it is one-to-one.", check=chk_arcsin)
    def chk_darcsin():
        return z(sp.diff(sp.asin(x), x) - 1/sp.sqrt(1 - x**2))
    card(L2, r"\(\dfrac{d}{dx}\arcsin x\), and why?", r"\(\dfrac{1}{\sqrt{1 - x^2}}\)",
         r"With \(y = \arcsin x\): \(\frac{dy}{dx} = \frac{1}{\cos y}\), and \(\cos y = \sqrt{1 - x^2}\). It's the positive root because \(\cos y \ge 0\) for \(|y| \le \frac\pi2\).",
         check=chk_darcsin)
    def chk_darctan():
        return z(sp.diff(sp.atan(x), x) - 1/(1 + x**2)) and z(sp.diff(sp.tan(x), x) - (1 + sp.tan(x)**2))
    card(L2, r"\(\dfrac{d}{dx}\arctan x\), and why?", r"\(\dfrac{1}{1 + x^2}\)",
         r"\((\tan y)' = 1 + \tan^2 y\). By the inverse-function rule, \((\arctan x)' = \frac{1}{1 + \tan^2(\arctan x)} = \frac{1}{1 + x^2}\).", check=chk_darctan)
    def chk_noformula():
        # f(x) = x + e^x has no closed-form inverse; check (f^-1)'(b) = 1/f'(a) numerically at b = f(a)
        a0 = 0.7; b0 = a0 + math.exp(a0); h = 1e-6
        def finv(bb):
            xx = 0.0
            for _ in range(60): xx -= (xx + math.exp(xx) - bb)/(1 + math.exp(xx))
            return xx
        return close((finv(b0 + h) - finv(b0 - h))/(2*h), 1/(1 + math.exp(a0)), 1e-6)
    card(L2, r"Do you need a formula for \(f^{-1}\) to find its derivative?", r"No: \((f^{-1})'(b) = \dfrac{1}{f'(a)}\), where \(b = f(a)\)",
         r"\(\frac{dx}{dy} = 1/\frac{dy}{dx}\), evaluated at the matching point. It works even when \(f^{-1}\) can't be written out, for example for \(x + e^x\).",
         check=chk_noformula)
    card(L2, f"Hyperbolic sine and cosine ({H('פונקציות היפרבוליות')}): definitions?", r"\(\sinh x = \dfrac{e^x - e^{-x}}{2}\), \(\cosh x = \dfrac{e^x + e^{-x}}{2}\)",
         r"\(\sinh\) is odd and \(\cosh\) is even. \(\tanh x = \frac{\sinh x}{\cosh x}\).",
         check=lambda: z(sp.sinh(x).rewrite(sp.exp) - (sp.exp(x) - sp.exp(-x))/2) and z(sp.cosh(x).rewrite(sp.exp) - (sp.exp(x) + sp.exp(-x))/2))
    card(L2, r"\(\cosh^2 x - \sinh^2 x = \;?\)", r"\(1\)",
         r"Square the definitions: \(\frac{e^{2x} + 2 + e^{-2x}}{4} - \frac{e^{2x} - 2 + e^{-2x}}{4} = 1\). Compare \(\cos^2 + \sin^2 = 1\), with a minus sign here.",
         check=lambda: z((sp.cosh(x)**2 - sp.sinh(x)**2).rewrite(sp.exp) - 1))
    def chk_asinh():
        return z(sp.asinh(x).rewrite(sp.log) - sp.log(x + sp.sqrt(1 + x**2))) and numeq(sp.sinh(sp.log(x + sp.sqrt(1 + x**2))), x, [x], lo=-3, hi=3)
    card(L2, r"Inverse of \(\sinh x\)?", r"\(\sinh^{-1}x = \ln\left(x + \sqrt{1 + x^2}\right)\)",
         r"\(e^x = \sinh x + \cosh x = y + \sqrt{1 + y^2}\) (using \(\cosh^2 - \sinh^2 = 1\)), then take the log.", check=chk_asinh)
    def chk_fg():
        f_ = x**sp.tan(x)
        return z(sp.diff(f_, x) - f_*(sp.log(x)/sp.cos(x)**2 + sp.tan(x)/x))
    card(L2, r"Derivative of \(f(x)^{g(x)}\) (variable base AND exponent)?", r"Write it as \(e^{g\ln f}\), then use the chain rule",
         r"Neither \((x^n)' = nx^{n-1}\) nor \((a^x)' = a^x\ln a\) applies. Example: \((x^{\tan x})' = x^{\tan x}\left(\frac{\ln x}{\cos^2x} + \frac{\tan x}{x}\right)\).",
         check=chk_fg)
    def chk_asym():
        yv = x + 1/x**2
        a_ = sp.limit(yv/x, x, sp.oo); b_ = sp.limit(yv - a_*x, x, sp.oo)
        return ok(a_ == 1 and b_ == 0)
    card(L2, r"Oblique asymptote \(y = ax + b\) of \(y(x)\) as \(x \to \pm\infty\): how do you find \(a\) and \(b\)?", r"\(a = \displaystyle\lim\frac{y}{x}\), then \(b = \displaystyle\lim\left(y - ax\right)\)",
         r"Far away \(y \approx ax + b\), so \(\frac yx \to a\), and what is left after removing \(ax\) tends to \(b\). The review problem \(y = x + \frac{1}{x^2}\) gives \(y = x\).",
         check=chk_asym)

    # ---------------- L03: Euler's formula, complex numbers, using the remainder ----------------
    def chk_euler():
        xs = sp.Symbol('x', real=True)
        ser = sum((sp.I*xs)**n/sp.factorial(n) for n in range(16))
        target = sp.series(sp.cos(xs), xs, 0, 16).removeO() + sp.I*sp.series(sp.sin(xs), xs, 0, 16).removeO()
        return z(sp.expand(ser) - sp.expand(target)) and close(complex(sp.exp(sp.I*sp.pi) + 1), 0)
    card(L3, r"Euler's formula?", r"\(e^{ix} = \cos x + i\sin x\)",
         r"Put \(ix\) into the series of \(e^x\): the even powers give the series of \(\cos x\), the odd ones \(i\sin x\). At \(x = \pi\): \(e^{i\pi} + 1 = 0\).",
         check=chk_euler)
    card(L3, r"\(\cos x\) and \(\sin x\) written with exponentials?", r"\(\cos x = \dfrac{e^{ix} + e^{-ix}}{2}\), \(\sin x = \dfrac{e^{ix} - e^{-ix}}{2i}\)",
         r"Add and subtract Euler's formula for \(x\) and for \(-x\). Compare \(\cosh\) and \(\sinh\), which have no \(i\).",
         check=lambda: z(sp.cos(x).rewrite(sp.exp) - (sp.exp(sp.I*x) + sp.exp(-sp.I*x))/2) and z(sp.sin(x).rewrite(sp.exp) - (sp.exp(sp.I*x) - sp.exp(-sp.I*x))/(2*sp.I)))
    def chk_polar():
        for _ in range(10):
            z1 = complex(rnd.uniform(-2, 2), rnd.uniform(-2, 2)); z2 = complex(rnd.uniform(-2, 2), rnd.uniform(-2, 2))
            r1, p1 = abs(z1), math.atan2(z1.imag, z1.real); r2, p2 = abs(z2), math.atan2(z2.imag, z2.real)
            close(z1, r1*complex(math.cos(p1), math.sin(p1))); close(z1*z1.conjugate(), r1**2)
            close(z1*z2, r1*r2*complex(math.cos(p1 + p2), math.sin(p1 + p2)))
        return True
    card(L3, r"Complex number \(z = x + iy\) in polar (exponential) form, and its conjugate \(z^*\)?", r"\(z = |z|e^{i\varphi}\), \(z^* = |z|e^{-i\varphi}\), with \(|z|^2 = zz^*\)",
         r"\(|z| = \sqrt{x^2 + y^2}\) and \(\varphi\) is the angle in the complex plane. Physics writes the conjugate \(z^*\); math courses write \(\bar z\).",
         check=chk_polar)
    def chk_e_terms():
        n = 0
        while 3/math.factorial(n + 1) > 0.01: n += 1
        approx = sum(1/math.factorial(k_) for k_ in range(n + 1))
        return ok(n == 5 and abs(approx - math.e) < 0.01)
    card(L3, r"How do you decide how many Taylor terms give a required accuracy?", r"Bound the remainder \(|R_n|\) and take the smallest \(n\) that makes the bound smaller than the allowed error",
         r"\(R_n = \frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}\) with \(c\) unknown, so use the largest \(|f^{(n+1)}|\) on the interval. Example: \(e\) to within 0.01 needs \(n = 5\).",
         check=chk_e_terms)
    def chk_comp():
        target = sp.series(sp.sqrt(1 + 2*sp.sin(x)), x, 0, 3).removeO()
        return z(target - (1 + x - x**2/2))
    card(L3, r"Expanding a composition \(f(g(x))\) where \(g(x) \to 0\), e.g. \(\sqrt{1 + 2\sin x}\)?", r"Put the series of \(g\) into the known series of \(f\), and keep only terms up to the order you need",
         r"Example: \(\sqrt{1 + u} \approx 1 + \frac u2 - \frac{u^2}{8}\) with \(u = 2\sin x \approx 2x\) gives \(1 + x - \frac{x^2}{2}\).", check=chk_comp)

    # ---------------- L04: partial fractions, substitutions ----------------
    def chk_pf_rep():
        A_, B_ = sp.symbols('A B')
        sol = sp.solve(sp.Poly(sp.expand(A_*(2*x - 1) + B_ - (3*x + 5)), x).coeffs(), [A_, B_])
        return z(sp.together(sol[A_]/(2*x - 1) + sol[B_]/(2*x - 1)**2 - (3*x + 5)/(2*x - 1)**2))
    card(L4, r"Partial fractions: what does a repeated factor \((x - a)^2\) in the denominator contribute?", r"Two terms: \(\dfrac{A}{x - a} + \dfrac{B}{(x - a)^2}\)",
         r"A factor of power \(l\) gives \(l\) terms, one for each power up to \(l\). With only \(\frac{A}{x-a}\) the coefficients can't be matched.", check=chk_pf_rep)
    def chk_pf_quad():
        A_, B_, C_, D_ = sp.symbols('A B C D')
        expr = A_/x + (B_*x + C_)/(x**2 + 5) + D_/(2*x + 5)
        num = sp.expand(sp.cancel(expr*x*(x**2 + 5)*(2*x + 5)))
        sol = sp.solve(sp.Poly(num - 1, x).coeffs(), [A_, B_, C_, D_])
        return ok(sol[A_] == sp.Rational(1, 25) and sol[B_] == sp.Rational(-1, 45) and sol[C_] == sp.Rational(-2, 45)) and \
               z(sp.together(expr.subs(sol) - 1/(x*(x**2 + 5)*(2*x + 5))))
    card(L4, r"Partial fractions: what goes over a quadratic factor with no real roots, like \(x^2 + 5\)?", r"A linear numerator: \(\dfrac{Bx + C}{x^2 + 5}\)",
         r"The numerator is one degree lower than its denominator. It splits into a \(\ln(x^2 + 5)\) part and an \(\arctan\) part.", check=chk_pf_quad)
    card(L4, r"\(\displaystyle\int\frac{x\,dx}{x^2 + a^2} = \;?\)", r"\(\tfrac12\ln(x^2 + a^2) + C\)",
         r"The top is half the derivative of the bottom: substitute \(u = x^2 + a^2\), \(du = 2x\,dx\).",
         check=lambda: z(sp.diff(sp.log(x**2 + sp.Symbol('a', positive=True)**2)/2, x) - x/(x**2 + sp.Symbol('a', positive=True)**2)))
    def chk_hypsub():
        a_ = sp.Symbol('a', positive=True)
        F = sp.asinh(x/a_)
        return z(sp.diff(F, x) - 1/sp.sqrt(a_**2 + x**2))
    card(L4, r"\(\displaystyle\int\frac{dx}{\sqrt{a^2 + x^2}}\): which substitution?", r"\(x = a\sinh u\): the integral becomes \(\int du = \sinh^{-1}\frac{x}{a} + C\)",
         r"\(\sqrt{a^2 + a^2\sinh^2u} = a\cosh u\) cancels \(dx = a\cosh u\,du\). Same idea as \(x = a\sin u\) for \(\sqrt{a^2 - x^2}\).", check=chk_hypsub)
    card(L4, r"\(\displaystyle\int\ln x\,dx\): the trick?", r"Write it as \(\int 1\cdot\ln x\,dx\) and integrate by parts: \(x\ln x - x + C\)",
         r"Differentiate \(\ln x\) (it becomes \(\frac1x\)) and integrate the 1 (it becomes \(x\)). Then \(\int x\cdot\frac1x\,dx = x\).",
         check=lambda: z(sp.diff(x*sp.log(x) - x, x) - sp.log(x)))

    # ---------------- L05: curvilinear coordinates ----------------
    def chk_cyl_side():
        rr, ph, zz = sp.symbols('r phi z', positive=True)
        rv = sp.Matrix([rr*sp.cos(ph), rr*sp.sin(ph), zz])
        n = rv.diff(ph).cross(rv.diff(zz))
        return z(sp.sqrt(sp.simplify(n.dot(n))) - rr)
    card(L5, r"Surface element on the side of a cylinder of radius \(r_\perp\)?", r"\(d\vec S = r_\perp\,d\varphi\,dz\,\hat r_\perp\)",
         r"\(h_\varphi h_z = r_\perp\cdot 1\), and the face points along \(\hat r_\perp\). The full side has area \(2\pi r_\perp L\).", check=chk_cyl_side)
    def chk_hfrom():
        rr, th, ph = sp.symbols('r theta phi', positive=True)
        rv = sp.Matrix([rr*sp.sin(th)*sp.cos(ph), rr*sp.sin(th)*sp.sin(ph), rr*sp.cos(th)])
        hs = [sp.sqrt(sp.simplify(rv.diff(q_).dot(rv.diff(q_)))) for q_ in (rr, th, ph)]
        return z(hs[0] - 1) and z(hs[1] - rr) and z(sp.simplify(hs[2] - rr*sp.sin(th)).subs(th, sp.pi/3))
    card(L5, r"How do you find the scale factors \(h_i\) and unit vectors \(\hat e_i\) of a coordinate system?", r"\(h_i = \left|\dfrac{\partial\vec r}{\partial q_i}\right|\) and \(\hat e_i = \dfrac{1}{h_i}\dfrac{\partial\vec r}{\partial q_i}\)",
         r"\(\frac{\partial\vec r}{\partial q_i}\) is how fast you move when only \(q_i\) changes. Example: spherical \(\frac{\partial\vec r}{\partial\theta}\) has length \(r\), so \(h_\theta = r\).",
         check=chk_hfrom)

    # ---------------- L07: second-order ODEs (review problems 9, 10) ----------------
    def chk_energy_ode():
        # y'' = -1/y^3: the card's first integral (1/2) y'^2 - int f dy is constant along a numerical solution
        f_ = lambda yy: -1/yy**3; Fint = lambda yy: 1/(2*yy**2)       # int f dy
        sol = solve_ivp(lambda _t, Y: [Y[1], f_(Y[0])], [0, 3], [1.0, 0.8], rtol=1e-11, atol=1e-13, dense_output=True)
        vals = [0.5*sol.sol(tt)[1]**2 - Fint(sol.sol(tt)[0]) for tt in np.linspace(0, 3, 50)]
        return ok(np.ptp(vals) < 1e-8)
    card(L7, r"\(y'' = f(y)\), with no \(x\) and no \(y'\) in it: the trick?", r"Multiply by \(y'\): \(\tfrac12 y'^2 - \displaystyle\int f(y)\,dy = C\), a first-order equation",
         r"\(y'y'' = \frac{d}{dx}\left(\frac12 y'^2\right)\) and \(f(y)\,y' = \frac{d}{dx}\int f\,dy\). It's energy conservation; then separate variables.", check=chk_energy_ode)
    card(L7, f"Wronskian ({H('ורונסקיאן')}) of two solutions \\(y_1, y_2\\)?", r"\(W = y_1y_2' - y_1'y_2\)",
         r"\(W \neq 0\) means the two solutions are independent, so \(C_1y_1 + C_2y_2\) is the general solution. Some notes define it with the opposite sign.",
         check=lambda: z(sp.Matrix([[sp.sin(x), sp.cos(x)], [sp.cos(x), -sp.sin(x)]]).det() - (sp.sin(x)*(-sp.sin(x)) - sp.cos(x)*sp.cos(x))))
    def chk_abel():
        p_ = sp.Function('p')(x); y1, y2 = sp.Function('y1')(x), sp.Function('y2')(x); qf = sp.Function('q')(x)
        W = y1*y2.diff(x) - y1.diff(x)*y2
        dW = W.diff(x).subs({y1.diff(x, 2): -p_*y1.diff(x) - qf*y1, y2.diff(x, 2): -p_*y2.diff(x) - qf*y2})
        return z(dW + p_*W)
    card(L7, r"\(y'' + p(x)y' + q(x)y = 0\): what equation does the Wronskian satisfy?", r"\(W' = -p(x)\,W\), so \(W = Ce^{-\int p\,dx}\)",
         r"Differentiate \(W = y_1y_2' - y_1'y_2\) and use the equation for \(y_1''\), \(y_2''\): the \(q\) terms cancel. So \(W\) is known without knowing \(y_2\).",
         check=chk_abel)
    def chk_second():
        y1 = sp.sin(x)/x; W = 1/x**2                                   # p = 2/x  ->  W = e^{-int 2/x} = 1/x^2
        ok(z(W - sp.exp(-sp.integrate(2/x, x))))
        ratio = sp.integrate(W/y1**2, x)
        y2 = sp.simplify(ratio*y1)
        return z(sp.diff(y2, x, 2) + 2/x*sp.diff(y2, x) + y2) and ok(sp.simplify(y2/y1).diff(x) != 0)
    card(L7, r"One solution \(y_1\) of \(y'' + py' + qy = 0\) is known: how do you get a second one?", r"Solve \(\left(\dfrac{y_2}{y_1}\right)' = \dfrac{W}{y_1^2}\), with \(W = Ce^{-\int p\,dx}\)",
         r"\(\left(\frac{y_2}{y_1}\right)' = \frac{y_1y_2' - y_1'y_2}{y_1^2}\). Review problem: \(y_1 = \frac{\sin x}{x}\), \(p = \frac2x\) gives \(y_2 = \frac{\cos x}{x}\) (up to a constant).",
         check=chk_second)

    # ---------------- L08: partial derivatives with what is held fixed (slides, review 11, 12, 16, 17) ----------------
    card(L8, r"What does the subscript in \(\left(\dfrac{\partial z}{\partial x}\right)_y\) mean?", r"The variable held constant while \(x\) changes (here \(y\))",
         r"It matters when \(z\) can be written with different sets of variables. \(\left(\frac{\partial z}{\partial x}\right)_y\) and \(\left(\frac{\partial z}{\partial x}\right)_t\) are usually different.")
    def chk_dep():
        tt = sp.Symbol('t'); zf = x*y + y**2*sp.exp(x); yxt = x*tt
        lhs = sp.diff(zf.subs(y, yxt), x)                                       # (dz/dx)_t done directly
        rhs = (sp.diff(zf, x) + sp.diff(zf, y)*sp.diff(yxt, x)).subs(y, yxt)
        return z(lhs - rhs)
    card(L8, r"\(z(x, y)\) with \(y = y(x, t)\): \(\left(\dfrac{\partial z}{\partial x}\right)_t = \;?\)", r"\(\left(\dfrac{\partial z}{\partial x}\right)_y + \left(\dfrac{\partial z}{\partial y}\right)_x\left(\dfrac{\partial y}{\partial x}\right)_t\)",
         r"With \(t\) fixed, changing \(x\) also changes \(y\). The second term is the change that comes through \(y\).", check=chk_dep)
    def chk_jac_chain():
        y1, y2 = sp.symbols('y1 y2', positive=True)
        x1, x2 = 1/y1 + 1/y2, y2/y1 + y1/y2
        X1, X2 = sp.symbols('X1 X2')
        z1, z2 = X1**2 + X1*X2 + X2**2, sp.sin(X1*X2)
        Mzx = sp.Matrix([[z1.diff(X1), z1.diff(X2)], [z2.diff(X1), z2.diff(X2)]]).subs({X1: x1, X2: x2})
        Mxy = sp.Matrix([[x1.diff(y1), x1.diff(y2)], [x2.diff(y1), x2.diff(y2)]])
        Z1, Z2 = z1.subs({X1: x1, X2: x2}), z2.subs({X1: x1, X2: x2})
        Mzy = sp.Matrix([[Z1.diff(y1), Z1.diff(y2)], [Z2.diff(y1), Z2.diff(y2)]])
        return ok(sp.simplify(Mzy - Mzx*Mxy) == sp.zeros(2, 2))
    card(L8, r"\(z_i(x_1, x_2)\) and \(x_i(y_1, y_2)\): matrix of the derivatives \(\dfrac{\partial z_i}{\partial y_j}\)?", r"The product: \(M(z; y) = M(z; x)\,M(x; y)\)",
         r"\(M(z; x)\) has the entries \(\frac{\partial z_i}{\partial x_j}\). This is the chain rule \(\frac{\partial z_i}{\partial y_j} = \sum_k\frac{\partial z_i}{\partial x_k}\frac{\partial x_k}{\partial y_j}\) written as matrices.",
         check=chk_jac_chain)
    def chk_jac_inv():
        uu, vv = sp.symbols('u v', positive=True)
        xf, yf = uu*sp.cos(vv), uu*sp.sin(vv)                             # x = f(u, v), y = g(u, v): polar
        M = sp.Matrix([[xf.diff(uu), xf.diff(vv)], [yf.diff(uu), yf.diff(vv)]])
        X, Y = sp.symbols('X Y', positive=True)
        uX, vX = sp.sqrt(X**2 + Y**2), sp.atan(Y/X)
        Minv_direct = sp.Matrix([[uX.diff(X), uX.diff(Y)], [vX.diff(X), vX.diff(Y)]]).subs({X: xf, Y: yf})
        return ok(sp.simplify(Minv_direct - M.inv()) == sp.zeros(2, 2))
    card(L8, r"\(x = f(u, v)\), \(y = g(u, v)\): how do you get \(\dfrac{\partial u}{\partial x}, \dfrac{\partial u}{\partial y}, \dfrac{\partial v}{\partial x}, \dfrac{\partial v}{\partial y}\)?", r"Invert the matrix: \(M(u, v; x, y) = M(x, y; u, v)^{-1}\)",
         r"Going there and back is the identity, so the two derivative matrices multiply to the unit matrix. Same as writing \(dx, dy\) in terms of \(du, dv\) and solving.",
         check=chk_jac_inv)
    def chk_constr():
        x1, x2, x3 = sp.symbols('x1 x2 x3', positive=True)
        zf = x1**2 + x1*x2 + x2**2 + x3**4; yf = sp.sin(x1*x2)
        formula = zf.diff(x1) - zf.diff(x2)*yf.diff(x1)/yf.diff(x2)
        # direct: on y = const = sin(c), x2 = c/x1
        c_ = sp.Symbol('c', positive=True)
        direct = sp.diff(zf.subs(x2, c_/x1), x1)
        return z((formula - direct).subs(c_, x1*x2))
    card(L8, r"\(z(x_1, x_2)\), with a constraint that keeps \(y(x_1, x_2)\) constant: \(\left(\dfrac{\partial z}{\partial x_1}\right)_y = \;?\)", r"\(\dfrac{\partial z}{\partial x_1} - \dfrac{\partial z}{\partial x_2}\,\dfrac{\partial y/\partial x_1}{\partial y/\partial x_2}\)",
         r"Keeping \(y\) fixed forces \(dx_2 = -\frac{\partial y/\partial x_1}{\partial y/\partial x_2}\,dx_1\). Put that into \(dz\).", check=chk_constr)
    def chk_fxay():
        a_ = sp.Symbol('a'); f_ = sp.Function('f')
        zf = f_(x + a_*y)
        return z(zf.diff(y) - a_*zf.diff(x))
    card(L8, r"\(z = f(x + ay)\): how are \(\dfrac{\partial z}{\partial y}\) and \(\dfrac{\partial z}{\partial x}\) related?", r"\(\dfrac{\partial z}{\partial y} = a\,\dfrac{\partial z}{\partial x}\)",
         r"With \(s = x + ay\): \(\frac{\partial z}{\partial x} = f'(s)\cdot 1\) and \(\frac{\partial z}{\partial y} = f'(s)\cdot a\).", check=chk_fxay)

    # ---------------- L10: other notations for line and surface integrals, n dS on any surface ----------------
    card(L10, r"What does \(\displaystyle\int_C f\,dx + g\,dy + h\,dz\) mean?", r"The line integral \(\displaystyle\int_C\vec A\cdot d\vec r\) with \(\vec A = (f, g, h)\)",
         r"\(d\vec r = (dx, dy, dz)\), so \(\vec A\cdot d\vec r = f\,dx + g\,dy + h\,dz\).")
    card(L10, r"What does \(\displaystyle\iint_S f\,dy\,dz + g\,dz\,dx + h\,dx\,dy\) mean?", r"The flux \(\displaystyle\iint_S\vec A\cdot\hat n\,dS\) with \(\vec A = (f, g, h)\)",
         r"\(\hat n\,dS = (dy\,dz,\ dz\,dx,\ dx\,dy)\): each pair is the area of the surface piece projected on a coordinate plane.")
    def chk_param_surf():
        th, ph = sp.symbols('theta phi', positive=True); a_ = sp.Symbol('a', positive=True)
        rv = sp.Matrix([a_*sp.sin(th)*sp.cos(ph), a_*sp.sin(th)*sp.sin(ph), a_*sp.cos(th)])
        n = rv.diff(th).cross(rv.diff(ph))
        return ok(sp.simplify(n - a_**2*sp.sin(th)*rv/a_) == sp.zeros(3, 1))
    card(L10, r"Surface given by parameters, \(\vec r(u, v)\): \(\hat n\,dS = \;?\)", r"\(\dfrac{\partial\vec r}{\partial u}\times\dfrac{\partial\vec r}{\partial v}\,du\,dv\)",
         r"The two partial derivatives are the sides of a tiny parallelogram on the surface. Their cross product is its area times its normal (swap \(u, v\) to flip the normal).",
         check=chk_param_surf)
    def chk_impl_surf():
        # sphere F = x^2+y^2+z^2 - a^2 = 0, upper half: compare with the z = f(x, y) formula
        X, Y, Z = sp.symbols('X Y Z'); a_ = sp.Symbol('a', positive=True)
        F = X**2 + Y**2 + Z**2 - a_**2
        g_ = sp.Matrix([F.diff(X), F.diff(Y), F.diff(Z)])
        ndS = g_/F.diff(Z)
        fxy = sp.sqrt(a_**2 - X**2 - Y**2)
        ref = sp.Matrix([-fxy.diff(X), -fxy.diff(Y), 1])                  # (-f_x, -f_y, 1) dx dy for z = f(x, y)
        return ok(sp.simplify(ndS.subs(Z, fxy) - ref) == sp.zeros(3, 1))
    card(L10, r"Surface \(F(x, y, z) = 0\) (where \(\partial F/\partial z \neq 0\)): \(\hat n\,dS = \;?\)", r"\(\dfrac{\vec\nabla F}{\partial F/\partial z}\,dx\,dy\)",
         r"\(\vec\nabla F\) is perpendicular to the surface, and dividing by \(\partial F/\partial z\) makes the \(z\)-part 1, so this normal points up. For \(F = z - f(x, y)\) it gives \((-f_x, -f_y, 1)\,dx\,dy\).",
         check=chk_impl_surf)
