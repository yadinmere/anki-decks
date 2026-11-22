# Nov 22: three general mass-flow cards, from the "rainy day" homework problem (two carriages in the rain,
# one with a hole). Yadin asked for GENERAL cards, not cards about that problem.
# Added INTO the existing subdeck "21 Mass flow ..." (shown as "12 Mass flow ..." after the Nov 21 RENAME;
# the original name is used here so guid_sub and the deck ID stay right). Cards are appended at the end.
# Every claim has an independent check: a discrete simulation with momentum conserved in each merge/split.
import math
import sympy as sp


def add(card, z, close):
    T21 = "21 Mass flow, rockets, momentum flux (K&K 4.7-4.10)"

    def ok(c, msg="check failed"):
        assert c, msg
        return True

    def sim_in_out(m0=4.0, V0=3.0, rate=0.5, T=6.0, N=600000):
        """Body of constant mass: mass arrives at rest (ground frame) and an equal mass leaves with the
        body's own velocity, both at `rate`. Each step: merge (momentum conserved), then split off a piece
        that keeps the body's velocity. Returns final v, the momentum carried away (sum of piece momenta),
        the mass that left, and the closed-form v."""
        dt = T/N; M, v = m0, V0; p_out = 0.0; m_out = 0.0
        for _ in range(N):
            dm = rate*dt
            v = M*v/(M + dm); M += dm            # rain arrives with zero horizontal velocity
            p_out += dm*v; m_out += dm; M -= dm   # the leaving piece keeps the body's velocity
        return v, p_out, m_out, V0*math.exp(-rate*T/m0), M

    # ---- 1. Equal in- and out-flow: speed need not stay constant (mistake card) ----
    def chk_equal():
        v, _, _, v_exact, M = sim_in_out()
        return ok(abs(M - 4.0) < 1e-9 and v < 3.0*0.6) and close(v, v_exact, 1e-4)
    card(T21, r"Mass flows into a body and out of it at equal rates, so \(M\) stays constant. Does the speed stay constant?",
         r"Not necessarily",
         r"If the incoming mass moves at a different velocity than the body, it changes the momentum even though \(M\) doesn't change. Example: rain falling into a cart with a hole slows it down.",
         check=chk_equal)

    # ---- 2. Several flows at once: one u_rel dm/dt term per flow ----
    def chk_several():
        # (a) first-order momentum balance with two flows, one in (dm1 > 0) and one out (dm2 < 0)
        Mv, v, dv, dm1, dm2, u1, u2, F, dt = sp.symbols('M v dv dm1 dm2 u1 u2 F dt')
        before = Mv*v + dm1*(v + u1)                                  # body + the piece about to arrive
        after = (Mv + dm1 + dm2)*(v + dv) + (-dm2)*(v + u2)           # body + the piece that left
        dP = sp.expand(after - before)
        first = dP.subs({dm1*dv: 0, dm2*dv: 0})
        z(first - (Mv*dv - u1*dm1 - u2*dm2))                          # F dt = M dv - u1 dm1 - u2 dm2
        # (b) numeric: rain in (u_rel = -v) + leak out (u_rel = 0) gives M dv/dt = -v*rate, i.e. the simulation
        v_sim, _, _, v_exact, _ = sim_in_out()
        return close(v_sim, v_exact, 1e-4)
    card(T21, r"Several mass flows into or out of a body at once: equation of motion?",
         r"\(M\dfrac{d\vec v}{dt} = \vec F_{\text{ext}} + \sum_i \vec u_{\text{rel},i}\dfrac{dm_i}{dt}\): one term per flow",
         r"\(\vec u_{\text{rel},i}\): velocity of flow \(i\) as seen from the body, not from the ground. \(\frac{dm_i}{dt} \gt 0\) for a flow coming in, \(\lt 0\) for one going out.",
         check=chk_several)

    # ---- 3. Momentum carried away is an integral, not (mass that left) x (current velocity) ----
    def chk_carried():
        m0, V0, rate, T = 4.0, 3.0, 0.5, 6.0
        v, p_out, m_out, v_exact, M = sim_in_out(m0, V0, rate, T)
        integral = rate*m0*V0/rate*(1 - math.exp(-rate*T/m0))          # int_0^T rate * V0 e^{-rate t/m0} dt
        close(p_out, integral, 1e-4)
        close(M*v + p_out, m0*V0, 1e-9)                                # with the integral, momentum is conserved
        return ok(abs(m_out*v - p_out) > 1.0)                          # (mass that left) x (current v) is wrong
    card(T21, r"Mass leaves a body at rate \(R(t)\) (mass per time). Total momentum it has carried away by time \(t\)?",
         r"\(\displaystyle\int_0^t R(t')\,\vec v_{\text{out}}(t')\,dt'\), not (mass that left) \(\times\) (current velocity)",
         r"\(\vec v_{\text{out}}(t')\): ground velocity of the bit that left at time \(t'\). Each bit keeps the velocity it had when it left, and that velocity changes over time.",
         check=chk_carried)
