# Calculus 1 (חדו"א 1) - core first-semester theory. Integrals deliberately excluded (often Calculus 2).
import math
import numpy as np
import sympy as sp
from helpers import make, H, ok, z, close, numeq, rnd
cards, card = make()
x, n, a, b, t = sp.symbols('x n a b t', real=True)
npos = sp.Symbol('n', positive=True, integer=True)
CS = " (check syllabus)"

# =====================================================================
S = "01 Logic, induction and inequalities"
card(S, r"Negation of \"for all \(x\), \(P(x)\)\"?", r"\"There exists \(x\) with not \(P(x)\)\"", r"To disprove a \"for all\" statement, one counterexample is enough.")
card(S, r"Negation of \"there exists \(x\) with \(P(x)\)\"?", r"\"For all \(x\), not \(P(x)\)\"")
card(S, r"Negating a statement with several quantifiers?", r"Swap every \(\forall \leftrightarrow \exists\) and negate the final condition", r"Example: not(\(\forall\varepsilon\,\exists N\,\forall n\): \(P\)) = \(\exists\varepsilon\,\forall N\,\exists n\): not \(P\).")
card(S, r"Contrapositive of \"\(A \Rightarrow B\)\"? Is it equivalent?", r"\"not \(B \Rightarrow\) not \(A\)\"; yes, always equivalent")
card(S, r"Converse of \"\(A \Rightarrow B\)\"? Is it equivalent?", r"\"\(B \Rightarrow A\)\"; no, not equivalent in general", r"Example: \"differentiable ⇒ continuous\" is true; the converse is false (\(|x|\)).", mistake=True)
card(S, f"Proof by induction ({H('אינדוקציה')}): the two steps?", r"Base: prove for \(n = 1\). Step: assume for \(n\), prove for \(n + 1\)", r"Like dominoes: the first falls, and each one knocks over the next.")
card(S, r"Strong induction: what's different?", r"In the step you may assume the claim for ALL \(k \le n\), not only for \(n\)")
card(S, r"Induction step: the classic mistake?", r"Not actually using the assumption for \(n\), or skipping the base case", mistake=True)
card(S, f"Bernoulli's inequality ({H('אי-שוויון ברנולי')})?", r"\((1 + x)^n \ge 1 + nx\) for \(x \ge -1\), \(n \in \mathbb N\)", r"Proved by induction; it's a lower bound you'll use for limits.",
     check=lambda: ok(all((1 + xx)**nn >= 1 + nn*xx - 1e-12 for xx in np.linspace(-1, 3, 41) for nn in range(1, 12))))
card(S, f"Triangle inequality ({H('אי-שוויון המשולש')})?", r"\(|a + b| \le |a| + |b|\)", check=lambda: ok(all(abs(p + q) <= abs(p) + abs(q) for p, q in [(rnd.uniform(-5, 5), rnd.uniform(-5, 5)) for _ in range(200)])))
card(S, r"Reverse triangle inequality?", r"\(\big||a| - |b|\big| \le |a - b|\)", r"Apply the triangle inequality to \(a = (a - b) + b\), and again with \(a, b\) swapped.",
     check=lambda: ok(all(abs(abs(p) - abs(q)) <= abs(p - q) + 1e-12 for p, q in [(rnd.uniform(-5, 5), rnd.uniform(-5, 5)) for _ in range(200)])))
card(S, r"\(|x - a| \lt \varepsilon\) means?", r"\(a - \varepsilon \lt x \lt a + \varepsilon\)", r"The distance from \(x\) to \(a\) is less than \(\varepsilon\).")
card(S, f"Injective ({H('חד-חד-ערכית')})?", r"\(f(x_1) = f(x_2) \Rightarrow x_1 = x_2\)", r"Different inputs give different outputs.")
card(S, f"Surjective ({H('על')}) onto \\(B\\)?", r"Every \(y \in B\) equals \(f(x)\) for some \(x\)")
card(S, r"When does \(f\) have an inverse function?", r"When it's bijective (injective and surjective)")
card(S, r"Strictly monotone function: is it injective?", r"Yes", r"If \(x_1 \lt x_2\) then \(f(x_1) \ne f(x_2)\).")
card(S, r"If \(g\circ f\) is injective, which of \(f, g\) must be injective?", r"\(f\) (not necessarily \(g\))", r"\(g\) may fail to be injective outside the image of \(f\).")
card(S, r"If \(g\circ f\) is surjective, which of \(f, g\) must be surjective?", r"\(g\) (not necessarily \(f\))")

# =====================================================================
S = "02 Real numbers, sup and inf"
card(S, f"Upper bound ({H('חסם מלעיל')}) of a set \\(A\\)?", r"\(M\) with \(a \le M\) for every \(a \in A\)")
card(S, f"Supremum ({H('סופרמום')})?", r"The least upper bound of \(A\)")
card(S, r"\(\varepsilon\)-characterization of \(M = \sup A\)?", r"\(M\) is an upper bound, and for every \(\varepsilon \gt 0\) some \(a \in A\) has \(a \gt M - \varepsilon\)",
     r"The second part says nothing smaller than \(M\) is an upper bound.")
card(S, r"Infimum: \(\varepsilon\)-characterization?", r"\(m\) is a lower bound, and for every \(\varepsilon \gt 0\) some \(a \in A\) has \(a \lt m + \varepsilon\)")
card(S, r"Must \(\sup A\) belong to \(A\)?", r"No. If it does, it's the maximum", r"Example: \(\sup(0,1) = 1 \notin (0,1)\); this set has no maximum.", mistake=True)
card(S, f"Completeness axiom ({H('אקסיומת השלמות')})?", r"Every nonempty set of reals that is bounded above has a supremum in \(\mathbb R\)")
card(S, r"Does completeness hold in \(\mathbb Q\)?", r"No", r"\(\{q \in \mathbb Q : q^2 \lt 2\}\) is bounded above but has no supremum in \(\mathbb Q\) (it would be \(\sqrt2\)).")
card(S, f"Archimedean property ({H('תכונה ארכימדית')})?", r"For every real \(x\) there's a natural \(n \gt x\)", r"Equivalently: for every \(\varepsilon \gt 0\) there's \(n\) with \(1/n \lt \varepsilon\).")
card(S, f"Density of \\(\\mathbb Q\\) ({H('צפיפות')})?", r"Between any two different reals there's a rational (and an irrational)")
card(S, r"\(\sup\) of \(\{c\cdot a : a \in A\}\) for \(c \gt 0\)? For \(c \lt 0\)?", r"\(c\sup A\); for \(c \lt 0\) it's \(c\inf A\)", r"Multiplying by a negative number flips the order.", mistake=True,
     check=lambda: (lambda A: ok(close(max(-2*A), -2*min(A)) and close(max(3*A), 3*max(A))))(np.array([rnd.uniform(-4, 4) for _ in range(30)])))
card(S, r"Proving \(M = \sup A\) in practice: the two steps?", r"1. Show every \(a \le M\). 2. Given \(\varepsilon \gt 0\), find an element above \(M - \varepsilon\)")

# =====================================================================
S = "03 Sequences"
card(S, f"Limit of a sequence ({H('גבול של סדרה')}): definition?", r"\(\forall\varepsilon \gt 0\ \exists N\ \forall n \gt N:\ |a_n - L| \lt \varepsilon\)", r"From some point on, all terms are within \(\varepsilon\) of \(L\).")
card(S, r"Negation: \(a_n\) does NOT tend to \(L\)?", r"\(\exists\varepsilon \gt 0\ \forall N\ \exists n \gt N:\ |a_n - L| \ge \varepsilon\)", r"Infinitely many terms stay at least \(\varepsilon\) away.")
card(S, r"How many limits can a sequence have?", r"At most one", r"If \(L_1 \ne L_2\), take \(\varepsilon = |L_1 - L_2|/2\): the terms can't be close to both.")
card(S, r"Convergent ⇒ bounded? Bounded ⇒ convergent?", r"Yes; no", r"Counterexample: \((-1)^n\) is bounded but doesn't converge.", mistake=True)
card(S, r"Limit arithmetic (\(\lim(a_n + b_n)\), \(\lim a_nb_n\), \(\lim a_n/b_n\)): the condition?", r"Both limits are finite (and the bottom limit \(\ne 0\) for the quotient)",
     r"If a limit is infinite you get forms like \(\infty - \infty\) that need more work.", mistake=True)
card(S, f"Squeeze theorem ({H('כלל הסנדוויץ׳')})?", r"\(a_n \le b_n \le c_n\) and \(a_n, c_n \to L\) ⇒ \(b_n \to L\)")
card(S, r"Bounded sequence × sequence tending to 0?", r"Tends to 0", r"\(|b_na_n| \le M|a_n| \to 0\). Example: \(\frac{\sin n}{n} \to 0\).", check=lambda: ok(abs(math.sin(10**6)/10**6) < 1e-5))
card(S, f"Monotone convergence theorem ({H('סדרה מונוטונית וחסומה מתכנסת')})?", r"Monotone and bounded ⇒ convergent", r"An increasing bounded sequence tends to its supremum.")
card(S, r"\(\left(1 + \frac1n\right)^n \to \;?\)", r"\(e\)", r"It's increasing and bounded; \(e\) is defined as its limit.", check=lambda: z(sp.limit((1 + 1/npos)**npos, npos, sp.oo) - sp.E))
card(S, r"\(\sqrt[n]{n} \to \;?\) and \(\sqrt[n]{a} \to \;?\) (\(a \gt 0\))", r"Both \(\to 1\)", check=lambda: z(sp.limit(npos**(1/npos), npos, sp.oo) - 1) and z(sp.limit(sp.Rational(7, 2)**(1/npos), npos, sp.oo) - 1))
card(S, r"\(q^n \to \;?\) for \(|q| \lt 1\)", r"0", r"For \(|q| \gt 1\) it diverges; for \(q = -1\) it oscillates.", check=lambda: ok(abs(0.97**2000) < 1e-20))
card(S, r"Order of growth as \(n \to \infty\) (slowest to fastest)?", r"\(\ln n \ll n^k \ll a^n \ll n! \ll n^n\) (\(k \gt 0\), \(a \gt 1\))", r"So, for example, \(n^k/a^n \to 0\) and \(a^n/n! \to 0\).",
     check=lambda: z(sp.limit(sp.log(npos)/npos**sp.Rational(1, 3), npos, sp.oo)) and z(sp.limit(npos**5/2**npos, npos, sp.oo)) and z(sp.limit(10**npos/sp.factorial(npos), npos, sp.oo)) and z(sp.limit(sp.factorial(npos)/npos**npos, npos, sp.oo)))
card(S, r"Ratio test for sequences?", r"If \(\left|\frac{a_{n+1}}{a_n}\right| \to q \lt 1\), then \(a_n \to 0\)", r"Eventually each term is less than a fixed fraction of the previous one.",
     check=lambda: ok(400*math.log(50) - math.lgamma(401) < -400))
card(S, r"\(a_n \to \infty\): definition?", r"\(\forall M\ \exists N\ \forall n \gt N:\ a_n \gt M\)", r"Note: such a sequence is called divergent, not convergent.")
card(S, r"\(a_n \to \infty\) ⇒ \(\frac{1}{a_n} \to \;?\)", r"0", r"The converse needs \(a_n \gt 0\): \(\frac{1}{a_n} \to 0\) with \(a_n \gt 0\) gives \(a_n \to \infty\).")
card(S, f"Subsequence ({H('תת-סדרה')}) of a convergent sequence?", r"Converges to the same limit")
card(S, r"Two subsequences with different limits ⇒ ?", r"The sequence diverges", r"The standard way to prove divergence, e.g. for \((-1)^n\).")
card(S, f"Partial limit ({H('גבול חלקי')})?", r"The limit of some subsequence")
card(S, f"Bolzano–Weierstrass theorem ({H('בולצאנו-ויירשטראס')})?", r"Every bounded sequence has a convergent subsequence")
card(S, r"Using the limit to prove convergence: the classic mistake?", r"Assuming \(L\) exists, then computing it", r"First prove convergence (e.g. monotone and bounded); only then solve for \(L\).", mistake=True)
card(S, r"Recursive sequence \(a_{n+1} = g(a_n)\) that converges, \(g\) continuous: equation for \(L\)?", r"\(L = g(L)\)", r"Take the limit of both sides. This finds the candidate, not convergence itself.")

# =====================================================================
S = "04 Limits of functions"
card(S, r"\(\displaystyle\lim_{x\to x_0} f(x) = L\): \(\varepsilon\)-\(\delta\) definition?", r"\(\forall\varepsilon \gt 0\ \exists\delta \gt 0:\)<br>\(0 \lt |x - x_0| \lt \delta \Rightarrow |f(x) - L| \lt \varepsilon\)")
card(S, r"Why \(0 \lt |x - x_0|\) in the limit definition?", r"The value \(f(x_0)\) itself doesn't matter (it may not even be defined)")
card(S, f"Heine's (sequential) definition ({H('הגדרת היינה')})?", r"\(f \to L\) at \(x_0\) iff \(f(x_n) \to L\) for EVERY sequence \(x_n \to x_0\), \(x_n \ne x_0\)")
card(S, r"How to show a limit does NOT exist (Heine)?", r"Find two sequences \(x_n \to x_0\) with different limits of \(f(x_n)\)", r"Example: \(\sin\frac1x\) at 0 with \(x_n = \frac{1}{n\pi}\) and \(x_n = \frac{1}{2n\pi + \pi/2}\).",
     check=lambda: ok(abs(math.sin(1000*math.pi)) < 1e-9 and close(math.sin(2000*math.pi + math.pi/2), 1, 1e-9)))
card(S, r"Limit exists in terms of one-sided limits?", r"Iff both one-sided limits exist and are equal")
card(S, r"\(\displaystyle\lim_{x\to0}(1 + x)^{1/x}\)?", r"\(e\)", check=lambda: z(sp.limit((1 + x)**(1/x), x, 0) - sp.E))
card(S, r"\(\displaystyle\lim_{x\to0}\frac{e^x - 1}{x}\) and \(\displaystyle\lim_{x\to0}\frac{\ln(1 + x)}{x}\)?", r"Both 1", check=lambda: z(sp.limit((sp.exp(x) - 1)/x, x, 0) - 1) and z(sp.limit(sp.log(1 + x)/x, x, 0) - 1))
card(S, r"\(\displaystyle\lim_{x\to0}\frac{1 - \cos x}{x^2}\)?", r"\(\frac12\)", r"\(1 - \cos x = 2\sin^2\frac x2\), or the Taylor series.", check=lambda: z(sp.limit((1 - sp.cos(x))/x**2, x, 0) - sp.Rational(1, 2)))
card(S, r"Bounded function × function tending to 0?", r"Tends to 0", r"Example: \(x\sin\frac1x \to 0\) as \(x \to 0\).", check=lambda: z(sp.limit(x*sp.sin(1/x), x, 0)))
card(S, r"\(\displaystyle\lim_{x\to\infty}f(x) = L\): definition?", r"\(\forall\varepsilon \gt 0\ \exists M:\ x \gt M \Rightarrow |f(x) - L| \lt \varepsilon\)")
card(S, r"Forms like \(1^\infty\), \(0^0\), \(\infty^0\): the standard trick?", r"Write \(f^g = e^{g\ln f}\) and find the limit of \(g\ln f\)", r"\(e^x\) is continuous, so the limit moves inside the exponent.")

# =====================================================================
S = "05 Continuity"
card(S, f"Continuity ({H('רציפות')}) at \\(x_0\\)?", r"\(\displaystyle\lim_{x\to x_0} f(x) = f(x_0)\)", r"Three conditions: \(f(x_0)\) is defined, the limit exists, and they're equal.")
card(S, r"Continuity at \(x_0\) via sequences (Heine)?", r"\(x_n \to x_0\) ⇒ \(f(x_n) \to f(x_0)\) for every such sequence")
card(S, f"Removable discontinuity ({H('אי-רציפות סליקה')})?", r"The limit exists but differs from \(f(x_0)\) (or \(f(x_0)\) is undefined)", r"Redefining \(f(x_0)\) fixes it.")
card(S, f"Jump discontinuity ({H('קפיצה')})?", r"Both one-sided limits exist (finite) but are different")
card(S, r"Discontinuity of the second kind (essential)?", r"At least one one-sided limit doesn't exist or is infinite", r"Example: \(\sin\frac1x\) at 0.")
card(S, r"Sums, products, quotients and compositions of continuous functions?", r"Continuous (quotients where the denominator \(\ne 0\))")
card(S, f"Intermediate value theorem ({H('משפט ערך הביניים')})?", r"\(f\) continuous on \([a,b]\), \(c\) between \(f(a)\) and \(f(b)\) ⇒ \(f(x) = c\) for some \(x \in [a,b]\)")
card(S, r"Intermediate value theorem: the root version (Bolzano)?", r"\(f\) continuous on \([a,b]\) and \(f(a)f(b) \lt 0\) ⇒ there's a root in \((a,b)\)")
card(S, r"Why does every odd-degree polynomial have a real root?", r"It goes to \(-\infty\) at one end and \(+\infty\) at the other; apply the intermediate value theorem")
card(S, f"Weierstrass extreme value theorem ({H('משפט ויירשטראס')})?", r"\(f\) continuous on a closed bounded interval \([a,b]\) ⇒ bounded, and attains a max and a min")
card(S, r"Weierstrass on an interval that isn't closed and bounded: why can it fail?", r"Examples: \(\frac1x\) on \((0,1]\) is unbounded; \(x\) on \((0,1)\) has no max", mistake=True)
card(S, r"Continuous and strictly monotone on an interval: what about the inverse?", r"The inverse is continuous too (and monotone the same way)")

# =====================================================================
S = "06 Derivatives"
card(S, r"Differentiable ⇒ continuous? Continuous ⇒ differentiable?", r"Yes; no", r"Counterexample: \(|x|\) at 0 is continuous with a corner.", mistake=True)
card(S, r"\(|x|\) at 0: one-sided derivatives?", r"Right: \(+1\). Left: \(-1\). Different, so not differentiable", check=lambda: z(sp.limit(sp.Abs(x)/x, x, 0, '+') - 1) and z(sp.limit(sp.Abs(x)/x, x, 0, '-') + 1))
card(S, r"Differentiable at \(x_0\) in terms of one-sided derivatives?", r"Both one-sided derivatives exist and are equal")
card(S, r"\(\dfrac{d}{dx}\arcsin x\)?", r"\(\dfrac{1}{\sqrt{1 - x^2}}\)", r"From the inverse-function rule: \(\frac{1}{\cos(\arcsin x)}\), and \(\cos(\arcsin x) = \sqrt{1 - x^2}\).", check=lambda: z(sp.diff(sp.asin(x), x) - 1/sp.sqrt(1 - x**2)))
card(S, r"\(\dfrac{d}{dx}\arccos x\)?", r"\(-\dfrac{1}{\sqrt{1 - x^2}}\)", r"\(\arcsin x + \arccos x = \frac\pi2\), so the derivatives are opposite.", check=lambda: z(sp.diff(sp.acos(x), x) + 1/sp.sqrt(1 - x**2)))
card(S, r"\(\dfrac{d}{dx}\arctan x\)?", r"\(\dfrac{1}{1 + x^2}\)", check=lambda: z(sp.diff(sp.atan(x), x) - 1/(1 + x**2)))
card(S, r"Computing \(f'(x_0)\) when \(f\) is defined piecewise at \(x_0\)?", r"Use the definition (the limit of the difference quotient), not the derivative formula", mistake=True)
def chk_x2sin():
    f = x**2*sp.sin(1/x)
    d0 = sp.limit(f/x, x, 0)                    # derivative at 0 from the definition
    d = sp.diff(f, x)                           # 2x sin(1/x) - cos(1/x)
    a1 = float(d.subs(x, 1/(2000*sp.pi))); a2 = float(d.subs(x, 1/(2001*sp.pi)))
    return z(d0) and ok(abs(a1 - a2) > 1.9)
card(S, r"\(f(x) = x^2\sin\frac1x\), \(f(0) = 0\): is \(f\) differentiable at 0? Is \(f'\) continuous there?", r"Yes, \(f'(0) = 0\); but \(f'\) is not continuous at 0",
     r"Near 0, \(f'(x) = 2x\sin\frac1x - \cos\frac1x\) keeps jumping between about \(\pm1\).", check=chk_x2sin)
card(S, r"Derivative of \(f(x)^{g(x)}\)?", r"Write it as \(e^{g\ln f}\), then use the chain rule", check=lambda: numeq(sp.diff(x**sp.sin(x), x), x**sp.sin(x)*(sp.cos(x)*sp.log(x) + sp.sin(x)/x), [x]))

# =====================================================================
S = "07 Mean value theorems"
card(S, f"Fermat's theorem ({H('משפט פרמה')})?", r"Local extremum at an interior point where \(f\) is differentiable ⇒ \(f'(x_0) = 0\)")
card(S, r"\(f'(x_0) = 0\) ⇒ extremum?", r"No", r"Counterexample: \(x^3\) at 0.", mistake=True)
card(S, f"Rolle's theorem ({H('משפט רול')})?", r"\(f\) continuous on \([a,b]\), differentiable on \((a,b)\), \(f(a) = f(b)\) ⇒ \(f'(c) = 0\) for some \(c \in (a,b)\)",
     r"If \(f\) isn't constant, by Weierstrass it has a max or min inside, and Fermat gives \(f' = 0\) there.")
card(S, f"Lagrange's mean value theorem ({H('משפט לגרנז׳')})?", r"\(f\) continuous on \([a,b]\), differentiable on \((a,b)\) ⇒ \(f'(c) = \dfrac{f(b) - f(a)}{b - a}\) for some \(c\)",
     r"Geometrically: some tangent is parallel to the chord.")
card(S, r"Mean value theorems: the two conditions that are always needed?", r"Continuous on the closed \([a,b]\), differentiable on the open \((a,b)\)", r"\(|x|\) on \([-1,1]\) breaks Rolle: no point has \(f' = 0\).", mistake=True)
card(S, f"Cauchy's mean value theorem ({H('משפט קושי')})?", r"\((f(b) - f(a))\,g'(c) = (g(b) - g(a))\,f'(c)\) for some \(c \in (a,b)\)", r"Same conditions on both \(f\) and \(g\). It's the basis for L'Hôpital's rule.")
card(S, r"\(f' = 0\) on an interval ⇒ ?", r"\(f\) is constant there", r"By Lagrange, \(f(y) - f(x) = f'(c)(y - x) = 0\).")
card(S, r"\(f' = 0\) on a set that isn't an interval: is \(f\) constant?", r"Not necessarily", r"Example: \(f = \text{sign}(x)\) on \(\mathbb R\setminus\{0\}\): \(f' = 0\) but it takes two values.", mistake=True)
card(S, r"\(f' \gt 0\) on an interval ⇒ ?", r"\(f\) is strictly increasing there")
card(S, r"Strictly increasing ⇒ \(f' \gt 0\)?", r"No, only \(f' \ge 0\)", r"Counterexample: \(x^3\) has \(f'(0) = 0\).", mistake=True)
card(S, r"\(|f'| \le M\) on an interval ⇒ ?", r"\(|f(x) - f(y)| \le M|x - y|\)", r"Lagrange. Example: \(|\sin x - \sin y| \le |x - y|\).",
     check=lambda: ok(all(abs(math.sin(p) - math.sin(q)) <= abs(p - q) + 1e-12 for p, q in [(rnd.uniform(-9, 9), rnd.uniform(-9, 9)) for _ in range(300)])))
card(S, r"Proving an inequality like \(\ln(1 + x) \lt x\) for \(x \gt 0\): typical method?", r"Define the difference \(h = x - \ln(1 + x)\), show \(h(0) = 0\) and \(h' \gt 0\)", r"Or apply Lagrange to \(\ln\) on \([1, 1 + x]\).")

# =====================================================================
S = "08 L'Hopital and Taylor"
card(S, r"L'Hôpital's rule: the full conditions?", r"\(\frac00\) or \(\frac\infty\infty\); \(f, g\) differentiable near \(x_0\); \(g' \ne 0\) there; \(\lim\frac{f'}{g'}\) exists", r"Then \(\lim\frac fg = \lim\frac{f'}{g'}\).")
card(S, r"\(\lim\frac{f'}{g'}\) doesn't exist: what does L'Hôpital say about \(\lim\frac fg\)?", r"Nothing; \(\lim\frac fg\) may still exist", r"Example: \(\frac{x + \sin x}{x} \to 1\) at \(\infty\), but \(\frac{1 + \cos x}{1}\) has no limit.",
     check=lambda: z(sp.limit((x + sp.sin(x))/x, x, sp.oo) - 1), mistake=True)
card(S, r"Forms \(0\cdot\infty\) and \(\infty - \infty\): what to do first?", r"Rewrite as a quotient (\(0/0\) or \(\infty/\infty\)), then use L'Hôpital", r"Example: \(x\ln x = \frac{\ln x}{1/x}\).")
card(S, r"Little-o: \(g = o(h)\) as \(x \to a\) means?", r"\(\dfrac{g(x)}{h(x)} \to 0\)", r"\(g\) is negligible compared to \(h\).")
card(S, r"Taylor's theorem with Peano remainder?", r"\(f(x) = P_n(x) + o\big((x - a)^n\big)\)", r"\(P_n\) = Taylor polynomial of degree \(n\) at \(a\). Needs \(f\) differentiable \(n\) times at \(a\).")
card(S, r"Is the Taylor polynomial unique?", r"Yes: a polynomial \(Q\) of degree \(\le n\) with \(f = Q + o((x - a)^n)\) must be \(P_n\)", r"So you may build it from known series instead of derivatives.")
card(S, r"Limit like \(\dfrac{\sin x - x}{x^3}\) at 0: the Taylor method?", r"Expand each function until the first term that doesn't cancel", r"Here \(\sin x - x = -\frac{x^3}{6} + o(x^3)\), so the limit is \(-\frac16\).",
     check=lambda: z(sp.limit((sp.sin(x) - x)/x**3, x, 0) + sp.Rational(1, 6)))
card(S, r"Taylor in a limit: how many terms to keep?", r"Up to the order of the denominator (or the first non-cancelling term)", r"Too few terms and you get \(\frac{o(x^3)}{x^3}\), which tells you nothing.", mistake=True)

# =====================================================================
S = "09 Investigating functions"
card(S, r"Critical points to check for extrema?", r"Where \(f' = 0\), and where \(f'\) doesn't exist", r"\(|x|\) has its minimum at a point with no derivative.", mistake=True)
card(S, r"First-derivative test?", r"\(f'\) changes sign from \(+\) to \(-\): local max; from \(-\) to \(+\): local min")
card(S, r"Second-derivative test?", r"\(f'(x_0) = 0\) and \(f''(x_0) \gt 0\): local min; \(f''(x_0) \lt 0\): local max")
card(S, r"\(f'(x_0) = 0\) and \(f''(x_0) = 0\)?", r"The test can't decide", r"\(x^4\) (min), \(-x^4\) (max) and \(x^3\) (neither) all have this at 0.", mistake=True)
card(S, r"Global max/min of a continuous \(f\) on \([a,b]\)?", r"Compare \(f\) at the critical points and at the endpoints \(a, b\)", r"Weierstrass guarantees they exist.")
card(S, r"\(f'' \ge 0\) on an interval: shape of the graph?", r"Convex (curving up, \(\cup\)): above its tangents, below its chords",
     r"Hebrew terms for convex/concave vary between courses; use your lecturer's definition.")
card(S, f"Inflection point ({H('נקודת פיתול')})?", r"Where the convexity changes direction")
card(S, r"\(f''(x_0) = 0\) ⇒ inflection point?", r"No", r"\(x^4\) has \(f''(0) = 0\) but no change of convexity.", mistake=True)
card(S, f"Vertical asymptote ({H('אסימפטוטה אנכית')}) at \\(x_0\\)?", r"At least one one-sided limit at \(x_0\) is \(\pm\infty\)")
card(S, r"Horizontal asymptote?", r"\(y = L\) where \(\displaystyle\lim_{x\to\infty} f = L\) (or at \(-\infty\))")
card(S, r"Oblique asymptote \(y = mx + c\): how to find \(m\) and \(c\)?", r"\(m = \displaystyle\lim\frac{f(x)}{x}\), then \(c = \lim\big(f(x) - mx\big)\)", r"Check \(x \to +\infty\) and \(x \to -\infty\) separately.",
     check=lambda: z(sp.limit((x**2 + 3*x + 1)/(x - 1)/x, x, sp.oo) - 1) and z(sp.limit((x**2 + 3*x + 1)/(x - 1) - x, x, sp.oo) - 4))

# =====================================================================
S = "10 Cauchy sequences, limsup, uniform continuity" + CS
card(S, f"Cauchy sequence ({H('סדרת קושי')})?", r"\(\forall\varepsilon \gt 0\ \exists N\ \forall m, n \gt N:\ |a_m - a_n| \lt \varepsilon\)", r"Terms get close to EACH OTHER; no limit is mentioned.")
card(S, r"Cauchy criterion in \(\mathbb R\)?", r"A sequence converges iff it's Cauchy", r"Useful when you can't guess the limit.")
card(S, r"\(|a_{n+1} - a_n| \to 0\) ⇒ Cauchy?", r"No", r"Counterexample: \(a_n = \sqrt n\): the steps shrink but \(a_n \to \infty\).", mistake=True,
     check=lambda: ok(math.sqrt(10**8 + 1) - math.sqrt(10**8) < 1e-4))
card(S, r"\(\limsup a_n\)?", r"The largest partial limit (for a bounded sequence)")
card(S, r"Convergence in terms of \(\limsup\) and \(\liminf\)?", r"Converges iff \(\limsup = \liminf\) (finite)")
card(S, r"Every sequence has which kind of subsequence?", r"A monotone one")
card(S, f"Uniform continuity ({H('רציפות במידה שווה')})?", r"\(\forall\varepsilon\ \exists\delta\ \forall x, y:\)<br>\(|x - y| \lt \delta \Rightarrow |f(x) - f(y)| \lt \varepsilon\)",
     r"The same \(\delta\) must work at every point, not one \(\delta\) per point.")
card(S, f"Cantor's theorem ({H('משפט קנטור')})?", r"Continuous on a closed bounded interval \([a,b]\) ⇒ uniformly continuous")
card(S, r"Continuous but not uniformly continuous: standard examples?", r"\(\frac1x\) on \((0,1)\), and \(x^2\) on \(\mathbb R\)", r"Near 0, \(\frac1x\) gets steeper and steeper; \(x^2\) gets steeper as \(x \to \infty\).",
     check=lambda: ok(abs(1/(1e-6) - 1/(2e-6)) > 1 and abs((1e6 + 1e-5)**2 - (1e6)**2) > 1))
card(S, r"Bounded derivative on an interval ⇒ ?", r"Uniformly continuous", r"\(|f(x) - f(y)| \le M|x - y|\) (Lipschitz), so \(\delta = \varepsilon/M\) works everywhere.")

# =====================================================================
# Additions (Nov 7): formulas from the user's formula page that weren't in any deck yet.
# Appended at the end so existing subdecks keep their IDs; cards go into the existing subdecks by name.
S = "01 Logic, induction and inequalities"
card(S, f"\"Without loss of generality\" ({H('בה״כ')}) means?", r"You prove one case, because every other case reduces to it (e.g. by symmetry)",
     r"Example: \"WLOG \(x \le y\)\" when swapping \(x, y\) changes nothing. If another case needs a different argument, prove it separately.")

S = "02 Real numbers, sup and inf"
card(S, r"In the \(\varepsilon\)-condition for sup/inf, may you use \(\varepsilon/2\) or \(2\varepsilon\) instead?", r"Yes: it holds for every \(\varepsilon \gt 0\), so for any positive number",
     r"The constant must be fixed in advance, not depend on the element you're still looking for.")

S = "04 Limits of functions"
card(S, r"\(\displaystyle\lim_{x\to0}\frac{1 - \cos x}{x}\)?", r"\(0\)", r"\(\frac{1 - \cos x}{x} = x\cdot\frac{1 - \cos x}{x^2} \to 0\cdot\frac12\).",
     check=lambda: z(sp.limit((1 - sp.cos(x))/x, x, 0)))
card(S, r"\(\displaystyle\lim_{h\to0}\frac{a^h - 1}{h}\) (\(a \gt 0\))?", r"\(\ln a\)", r"\(a^h = e^{h\ln a}\), so it becomes \(\ln a\cdot\frac{e^u - 1}{u}\) with \(u = h\ln a \to 0\).",
     check=lambda: z(sp.limit((3**t - 1)/t, t, 0) - sp.log(3)) and z(sp.limit((sp.Rational(1, 5)**t - 1)/t, t, 0) - sp.log(sp.Rational(1, 5))))
card(S, r"Why may you cancel \((x - x_0)\) inside \(\displaystyle\lim_{x\to x_0}\)?", r"The limit only looks at \(x \ne x_0\), where the two functions are equal",
     r"The definition uses \(0 \lt |x - x_0| \lt \delta\), so the value at \(x_0\) itself never matters.",
     check=lambda: z(sp.limit((x**2 - 1)/(x - 1), x, 1) - 2))

S = "06 Derivatives"
card(S, r"Definition of \(f'(x_0)\) with \(h\)?", r"\(\displaystyle\lim_{h\to0}\frac{f(x_0 + h) - f(x_0)}{h}\)", r"Same as the \(x \to x_0\) form, with \(x = x_0 + h\).",
     check=lambda: z(sp.limit(((1 + t)**3 - 1)/t, t, 0) - 3))
card(S, r"Without a given point, what is \(f'\) from the definition?", r"Do the limit at a general fixed \(x\), in \(h\); the result is a function of \(x\)", r"Inside the limit \(x\) is a constant and only \(h\) moves.",
     check=lambda: z(sp.limit(((x + t)**2 - x**2)/t, t, 0) - 2*x))
card(S, r"Linearity of the derivative?", r"\((af + bg)' = af' + bg'\)", r"From the limit rules: limit of a sum = sum of the limits, and constants come out.",
     check=lambda: z(sp.diff(3*sp.sin(x) - 2*x**4, x) - (3*sp.cos(x) - 8*x**3)))
card(S, r"\(\left(\dfrac{1}{g}\right)' = \;?\)", r"\(-\dfrac{g'}{g^2}\)", r"Chain rule on \(g^{-1}\), or the quotient rule with numerator 1.",
     check=lambda: z(sp.diff(1/(x**2 + sp.sin(x) + 3), x) + sp.diff(x**2 + sp.sin(x) + 3, x)/(x**2 + sp.sin(x) + 3)**2))
card(S, r"\(\big(f(cx)\big)' = \;?\) (\(c\) constant)", r"\(c\,f'(cx)\)", r"Chain rule with inner function \(cx\). Example: \((e^{-x})' = -e^{-x}\).",
     check=lambda: z(sp.diff(sp.sin(5*x), x) - 5*sp.cos(5*x)) and z(sp.diff(sp.exp(-x), x) + sp.exp(-x)))
card(S, r"\((\sin x)' = \;?\)", r"\(\cos x\)", r"From the definition, using \(\frac{\sin h}{h} \to 1\) and \(\frac{1 - \cos h}{h} \to 0\).", check=lambda: z(sp.diff(sp.sin(x), x) - sp.cos(x)))
card(S, r"\((\cos x)' = \;?\)", r"\(-\sin x\)", r"Check at \(x = \frac\pi2\): cos is going down through 0 there, and \(-\sin\frac\pi2 = -1\).", mistake=True, check=lambda: z(sp.diff(sp.cos(x), x) + sp.sin(x)))
card(S, r"\((e^x)' = \;?\)", r"\(e^x\)", r"From the definition: \(\frac{e^{x+h} - e^x}{h} = e^x\cdot\frac{e^h - 1}{h} \to e^x\).", check=lambda: z(sp.diff(sp.exp(x), x) - sp.exp(x)))
card(S, r"\((\sqrt x)' = \;?\)", r"\(\dfrac{1}{2\sqrt x}\)", r"\(\sqrt x = x^{1/2}\), then the power rule: \(\frac12 x^{-1/2}\).", check=lambda: z(sp.diff(sp.sqrt(t), t) - 1/(2*sp.sqrt(t))))
card(S, r"\((\cot x)' = \;?\)", r"\(-\dfrac{1}{\sin^2 x}\)", r"Quotient rule on \(\frac{\cos x}{\sin x}\), then \(\sin^2 + \cos^2 = 1\).", check=lambda: z(sp.diff(sp.cot(x), x) + 1/sp.sin(x)**2))
card(S, r"\((\log_a x)' = \;?\)", r"\(\dfrac{1}{x\ln a}\)", r"\(\log_a x = \frac{\ln x}{\ln a}\), and \(\ln a\) is just a constant.", check=lambda: z(sp.diff(sp.log(x, 7), x) - 1/(x*sp.log(7))))
card(S, r"Second derivative \(f''\)?", r"The derivative of \(f'\): \(\dfrac{d^2f}{dx^2} = \dfrac{d}{dx}\!\left(\dfrac{df}{dx}\right)\)", check=lambda: z(sp.diff(x**3, x, 2) - 6*x))

S = "11 Powers and logarithms"
card(S, r"\(a^m\cdot a^n = \;?\) and \(\dfrac{a^m}{a^n} = \;?\)", r"\(a^{m+n}\) and \(a^{m-n}\)", r"Multiplying adds the counts of \(a\)'s; dividing cancels them.",
     check=lambda: close(2.3**1.7*2.3**0.4, 2.3**2.1) and close(2.3**1.7/2.3**0.4, 2.3**1.3))
card(S, r"\((a^m)^n = \;?\)", r"\(a^{mn}\) (not \(a^{m^n}\))", r"\(n\) copies of \(a^m\) multiplied together.", mistake=True, check=lambda: close((2.3**1.7)**0.4, 2.3**(1.7*0.4)))
card(S, r"\(a^{-n} = \;?\) and \(a^{1/n} = \;?\)", r"\(\dfrac{1}{a^n}\) and \(\sqrt[n]{a}\)", r"Both follow from \(a^m a^n = a^{m+n}\): \(a^{-n}a^n = a^0 = 1\) and \((a^{1/n})^n = a\).",
     check=lambda: close(2.3**-3, 1/2.3**3) and close((2.3**(1/3))**3, 2.3))
card(S, r"\(\ln(ab) = \;?\) and \(\ln\dfrac ab = \;?\)", r"\(\ln a + \ln b\) and \(\ln a - \ln b\)", r"ln undoes \(e^x\), so the power rules \(e^pe^q = e^{p+q}\) turn into these. Only for \(a, b \gt 0\).",
     check=lambda: close(math.log(3.1*0.7), math.log(3.1) + math.log(0.7)) and close(math.log(3.1/0.7), math.log(3.1) - math.log(0.7)))
card(S, r"\(\ln(a^b) = \;?\)", r"\(b\ln a\)", r"The exponent comes down in front. This is the step behind every \(f^g = e^{g\ln f}\) trick.", check=lambda: close(math.log(3.1**2.4), 2.4*math.log(3.1)))
card(S, r"\(\ln(a + b) = \;?\)", r"No rule: it is NOT \(\ln a + \ln b\)", r"\(\ln a + \ln b = \ln(ab)\). Example: \(\ln(1 + 1) = \ln 2 \ne 0 = \ln 1 + \ln 1\).", mistake=True,
     check=lambda: ok(abs(math.log(2) - (math.log(1) + math.log(1))) > 0.5))
card(S, r"\(e^{\ln a}\), \(\ln(e^x)\), \(\ln 1\), \(\ln e\)?", r"\(a\), \(x\), \(0\), \(1\)", r"\(e^x\) and \(\ln\) undo each other (\(e^{\ln a}\) needs \(a \gt 0\)).",
     check=lambda: close(math.exp(math.log(3.1)), 3.1) and close(math.log(math.exp(1.7)), 1.7) and close(math.log(1), 0) and close(math.log(math.e), 1))
card(S, r"For which \(x\) is \(\ln x\) defined (real numbers)?", r"Only \(x \gt 0\)", r"\(e^y\) is always positive, so ln can only get positive inputs.")
card(S, r"Change of base: \(\log_a x = \;?\)", r"\(\dfrac{\ln x}{\ln a}\)", r"Take ln of \(a^y = x\): \(y\ln a = \ln x\).", check=lambda: close(math.log(50, 7), math.log(50)/math.log(7)))
card(S, r"\(a^x\) as a power of \(e\) (\(a \gt 0\))?", r"\(a^x = e^{x\ln a}\)", r"Because \(a = e^{\ln a}\), then use \((e^p)^x = e^{px}\). This turns any power into something you can differentiate.",
     check=lambda: close(2.3**1.9, math.exp(1.9*math.log(2.3))))

# ---- Hebrew version (Nov 12): all text in Hebrew, math taken from the verified English cards ----
# ---- Nov 12 audit: missing basic cards, written directly in Hebrew (see calc_new.py) ----
def hcard(sub, en_front, f, b, w="", check=None, mistake=False):
    card(sub, en_front, "", "", check=check, mistake=mistake); cards[-1]['he'] = (f, b, w)
import calc_new; calc_new.add(hcard)
# ---- Nov 20: gaps found by reading Landesman's full-semester summary (see calc_land.py) ----
import calc_land; calc_land.add(hcard)
# ---- Nov 21: proof techniques from homework 1b (sqrt(a_n) -> sqrt(a)), see calc_nov21.py ----
import calc_nov21; calc_nov21.add(hcard)
# ---- Nov 22: patterns from homework sheet 1 (telescoping, sums, Cesaro, recursion), see calc_nov22.py ----
import calc_nov22; calc_nov22.add(hcard)
# ---- Nov 22 (b): e^x > 1 + x, decreasing functions flip inequalities, proving f > 0 via f(0) = 0 and f' > 0 (see calc_nov22b.py) ----
import calc_nov22b; calc_nov22b.add(hcard)
# ---- Nov 25: series lecture gaps: what diverges means, geometric series from n = 1, harmonic via Cauchy (see calc_nov25.py) ----
import calc_nov25; calc_nov25.add(hcard)
# ---- Nov 29: homework sheet 2 techniques: telescoping a_n, bounded differences, ratio-test pitfalls, recursive sequences, inf vs limit, 1^infinity (see calc_nov29.py) ----
import calc_nov29; calc_nov29.add(hcard)
# ---- Dec 6: symbols nobody explained (quantifiers, implies, in, subset, number sets, |x|, max, <<, sign), the non-negative root, root of a sum of powers, partial limits by splitting, a p-free Cauchy bound, irrationality of e (see calc_dec6.py) ----
import calc_dec6; calc_dec6.add(hcard)
# ---- Dec 7: geometric formulas with the first term a_1 (see calc_dec7.py) ----
import calc_dec7; calc_dec7.add(hcard)
# ---- Dec 8: epsilon-N proofs of products and squares, proofs of a_n -> infinity, a Cauchy bound, the b_n/a_n trick (see calc_dec8.py) ----
import calc_dec8; calc_dec8.add(hcard)
# ---- Dec 9: limit-definition building blocks (x part for x0/inf/-inf, f -> -inf, Heine template) (see calc_dec9.py) ----
import calc_dec9; calc_dec9.add(hcard)

# ---- Nov 20: not in the course. Neither Landesman's full-semester summary nor Uri Reuven's
# typed EE summary covers convexity, inflection points or asymptotes (both end at the
# extremum tests). Cards can't be removed (note IDs), so they get the tag not_in_course
# and Yadin suspends them in Anki (Browse > tag:not_in_course > Suspend).
NOT_IN_COURSE = ("Convex (curving up", "Where the convexity changes direction", r"\(f''(x_0) = 0\) ⇒ inflection point?",
                 "Vertical asymptote", "Horizontal asymptote?", "Oblique asymptote")
_n = 0
for _c in cards:
    if _c['sub'].startswith("09 ") and any(k in _c['front'] or k in _c['back'] for k in NOT_IN_COURSE):
        _c['extra_tags'] = ["not_in_course"]; _n += 1
assert _n == 6, _n
from he_hook import hebrew
hebrew(cards, "he_calc")
