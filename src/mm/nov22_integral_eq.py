# Nov 22: one method card from the "rainy day" physics homework (momentum of the cart plus the integral of the
# momentum carried away by the leaking water). Appended at the end, into the existing subdeck L06.
import math
import sympy as sp


def add(card, z):
    L6 = "L06 First-order ODEs"

    def chk():
        # v(t) = V0 e^{-a t/m} solves m v(t) + int_0^t a v(s) ds = m V0, and differentiating gives m v' + a v = 0
        t, s, m, a, V0 = sp.symbols('t s m a V0', positive=True)
        v = V0*sp.exp(-a*t/m)
        z(m*v + sp.integrate(a*v.subs(t, s), (s, 0, t)) - m*V0)
        z(sp.diff(sp.integrate(a*v.subs(t, s), (s, 0, t)), t) - a*v)      # d/dt int_0^t f = f(t)
        z(m*sp.diff(v, t) + a*v)
        return True
    card(L6, r"An equation contains \(\displaystyle\int_0^t f(t')\,dt'\) with the unknown function inside. How do you solve it?",
         r"Differentiate both sides with respect to \(t\) to get a differential equation",
         r"\(\frac{d}{dt}\int_0^t f(t')\,dt' = f(t)\), so the integral disappears. Put \(t = 0\) in the original equation to get the initial condition.",
         check=chk)
