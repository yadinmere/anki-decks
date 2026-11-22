# Mathematical Methods in Physics (Dr. Evgeni Katz notes, L01-L11) - Anki cards
# card(sub, front, back, why, check=callable). check = independent verification (sympy / numeric).
import math, random, re
import numpy as np
import sympy as sp
from scipy.integrate import quad, dblquad, tplquad, solve_ivp

cards = []
def card(sub, front, back, why="", check=None, mistake=False):
    fx = lambda s: s.replace('\\"', '"')
    def lt(s): return re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '\\)', s)
    front, back, why = lt(fx(front)), lt(fx(back)), lt(fx(why))
    cards.append(dict(sub=sub, front=front, back=back, why=why, check=check, mistake=mistake))
def H(t): return f'<span dir="rtl" lang="he" style="unicode-bidi:isolate">{t}</span>'

rnd = random.Random(7)
def z(e):
    s = sp.simplify(sp.expand(e))
    assert s == 0, f"not zero: {s}"
    return True
def close(a, b, tol=1e-7):
    a, b = complex(a), complex(b)
    assert abs(a - b) <= tol * max(1, abs(b)), f"{a} != {b}"
    return True
def numeq(e1, e2, syms, lo=0.2, hi=1.3, n=30):
    f1 = sp.lambdify(syms, e1, 'mpmath'); f2 = sp.lambdify(syms, e2, 'mpmath')
    for _ in range(n):
        vals = [rnd.uniform(lo, hi) for _ in syms]
        close(complex(f1(*vals)), complex(f2(*vals)), 1e-9)
    return True
def rv(): return np.array([rnd.uniform(-2, 2) for _ in range(3)])
EPS = np.zeros((3, 3, 3))
for (i, j, k), s in {(0,1,2): 1, (1,2,0): 1, (2,0,1): 1, (0,2,1): -1, (1,0,2): -1, (2,1,0): -1}.items(): EPS[i, j, k] = s
DEL = np.eye(3)
def vchk(f, n=20):
    for _ in range(n):
        l, r = f(rv(), rv(), rv(), rv())
        assert np.allclose(l, r), f"{l} != {r}"
    return True

x, y, t, u, v, a, b, R, r, k, p, q = sp.symbols('x y t u v a b R r k p q', real=True)
th, ph, w, lam, mu = sp.symbols('theta phi omega lambda mu', real=True)
X = sp.Function('x')

# =====================================================================
S = "L01 Vectors"
card(S, f"Scalar ({H('סקלר')})?", r"A quantity given by one number that doesn't depend on the orientation of the axes",
     r"Examples: mass, temperature at a point, distance between two points.")
card(S, f"Vector ({H('וקטור')})?", r"An object with a size and a direction (3 components in given axes)", r"Examples: displacement, velocity, force.")
card(S, r"Scalar, vector, and the inertia tensor: tensors of which rank?", r"0, 1 and 2", r"The rank is the number of indices: \(s\), \(v_i\), \(I_{ij}\).")
card(S, r"Unit vector in the direction of \(\vec A\)?", r"\(\hat A = \dfrac{\vec A}{|\vec A|}\)", r"Dividing by the length leaves length 1 and keeps the direction.",
     check=lambda: vchk(lambda A, B, C, D: (np.linalg.norm(A/np.linalg.norm(A)), 1.0)))
card(S, r"Does moving (translating) a vector change it?", r"No", r"Two vectors with the same length and direction are equal, wherever they're drawn.")
card(S, f"Dot product ({H('מכפלה סקלרית')}): definition?", r"\(\vec A\cdot\vec B = |\vec A||\vec B|\cos\theta\)", r"\(\theta\) = angle between them. The result is a scalar.")
card(S, r"Dot product in components?", r"\(\vec A\cdot\vec B = A_1B_1 + A_2B_2 + A_3B_3\)", r"Expand and use \(\hat x\cdot\hat x = 1\), \(\hat x\cdot\hat y = 0\), etc.",
     check=lambda: vchk(lambda A, B, C, D: (np.dot(A, B), np.linalg.norm(A)*np.linalg.norm(B)*math.cos(math.acos(np.dot(A, B)/np.linalg.norm(A)/np.linalg.norm(B))))))
card(S, r"\(\vec A\cdot\vec B = 0\) means?", r"They're perpendicular (or one of them is \(\vec 0\))", r"\(\cos 90^\circ = 0\).")
card(S, r"\(\vec A\cdot\vec A = \;?\)", r"\(|\vec A|^2\)", r"\(\theta = 0\), so \(\cos\theta = 1\).", check=lambda: vchk(lambda A, B, C, D: (np.dot(A, A), np.linalg.norm(A)**2)))
card(S, r"If \(\hat A\) is a unit vector, what is \(\hat A\cdot\vec B\)?", r"The projection of \(\vec B\) on the direction of \(\hat A\)", r"For a general \(\vec A\) it's that projection times \(|\vec A|\).")
card(S, f"Cross product ({H('מכפלה וקטורית')}): size?", r"\(|\vec A\times\vec B| = |\vec A||\vec B|\sin\theta\)", r"\(\theta\) = angle between them, less than \(180^\circ\).",
     check=lambda: vchk(lambda A, B, C, D: (np.linalg.norm(np.cross(A, B)), np.linalg.norm(A)*np.linalg.norm(B)*math.sin(math.acos(np.dot(A, B)/np.linalg.norm(A)/np.linalg.norm(B))))))
card(S, r"Cross product: direction?", r"Perpendicular to both, by the right-hand rule turning from \(\vec A\) to \(\vec B\)",
     check=lambda: vchk(lambda A, B, C, D: ((np.dot(np.cross(A, B), A), np.dot(np.cross(A, B), B)), (0, 0))))
card(S, r"Geometric meaning of \(|\vec A\times\vec B|\)?", r"The area of the parallelogram spanned by \(\vec A\) and \(\vec B\)")
card(S, r"\(\vec B\times\vec A\) in terms of \(\vec A\times\vec B\)?", r"\(-\vec A\times\vec B\) (anti-commutative)", r"Order matters: swapping the factors flips the sign.",
     check=lambda: vchk(lambda A, B, C, D: (np.cross(B, A), -np.cross(A, B))), mistake=True)
card(S, r"\(\vec A\times\vec B = \vec 0\) means?", r"They're parallel (or one of them is \(\vec 0\))", r"\(\sin 0 = 0\).")
card(S, r"Cross product in components?", r"\(x\): \(A_2B_3 - A_3B_2\)<br>\(y\): \(A_3B_1 - A_1B_3\)<br>\(z\): \(A_1B_2 - A_2B_1\)",
     check=lambda: vchk(lambda A, B, C, D: (np.cross(A, B), np.array([A[1]*B[2]-A[2]*B[1], A[2]*B[0]-A[0]*B[2], A[0]*B[1]-A[1]*B[0]]))))
card(S, r"\(\hat x\times\hat y,\ \hat y\times\hat z,\ \hat z\times\hat x\)?", r"\(\hat z,\ \hat x,\ \hat y\)", r"Cyclic order \(x\to y\to z\to x\) gives a plus sign.",
     check=lambda: all(np.allclose(np.cross(*pq), rr) for pq, rr in [((DEL[0], DEL[1]), DEL[2]), ((DEL[1], DEL[2]), DEL[0]), ((DEL[2], DEL[0]), DEL[1])]) or (_ for _ in ()).throw(AssertionError()))
card(S, r"\(\hat y\times\hat x = \;?\)", r"\(-\hat z\)", r"Reversed (anti-cyclic) order gives a minus sign.", check=lambda: np.allclose(np.cross(DEL[1], DEL[0]), -DEL[2]) or (_ for _ in ()).throw(AssertionError()))
card(S, r"\(\hat x\times\hat x = \;?\)", r"\(\vec 0\)", r"A vector is parallel to itself.")
card(S, r"Right-handed axes means?", r"\(\hat z = \hat x\times\hat y\)")
card(S, r"Cross product as a determinant?", r"\(\vec A\times\vec B = \begin{vmatrix}\hat x & \hat y & \hat z\\ A_1 & A_2 & A_3\\ B_1 & B_2 & B_3\end{vmatrix}\)",
     r"Expanding along the first row gives the component formula.",
     check=lambda: z(sp.Matrix([[sp.Symbol('X1'), sp.Symbol('X2'), sp.Symbol('X3')], sp.symbols('A1 A2 A3'), sp.symbols('B1 B2 B3')]).det()
                     - sp.Matrix(sp.symbols('X1 X2 X3')).dot(sp.Matrix(sp.symbols('A1 A2 A3')).cross(sp.Matrix(sp.symbols('B1 B2 B3'))))))
card(S, r"3×3 determinant (expanding along the first row)?", r"\(\begin{vmatrix}A&B&C\\D&E&F\\G&H&I\end{vmatrix} =\)<br>\(A(EI-FH) + B(FG-DI)\)<br>\(+\,C(DH-EG)\)",
     check=lambda: (lambda s_: z(sp.Matrix(3, 3, s_).det() - (s_[0]*(s_[4]*s_[8]-s_[5]*s_[7]) + s_[1]*(s_[5]*s_[6]-s_[3]*s_[8]) + s_[2]*(s_[3]*s_[7]-s_[4]*s_[6]))))(sp.symbols('A B C D E F G H I')))
card(S, f"Triple product ({H('מכפלה משולשת')}): cyclic property?", r"\(\vec A\cdot(\vec B\times\vec C)\)<br>\(= \vec B\cdot(\vec C\times\vec A)\)<br>\(= \vec C\cdot(\vec A\times\vec B)\)",
     r"All three compute the same volume.", check=lambda: vchk(lambda A, B, C, D: ((np.dot(A, np.cross(B, C)), np.dot(B, np.cross(C, A))), (np.dot(C, np.cross(A, B)),)*2)))
card(S, r"Geometric meaning of \(|\vec A\cdot(\vec B\times\vec C)|\)?", f"The volume of the parallelepiped ({H('מקבילון')}) spanned by the three vectors",
     r"\(|\vec B\times\vec C|\) is the base area; dotting with \(\vec A\) multiplies by the height.")
card(S, r"Triple product as a determinant?", r"\(\vec A\cdot(\vec B\times\vec C) = \det\begin{pmatrix}A_1&A_2&A_3\\B_1&B_2&B_3\\C_1&C_2&C_3\end{pmatrix}\)",
     check=lambda: vchk(lambda A, B, C, D: (np.dot(A, np.cross(B, C)), np.linalg.det(np.array([A, B, C])))))
card(S, r"Component \(A_1\) as a dot product?", r"\(A_1 = \vec A\cdot\hat x\)", r"A component is the projection on that axis.")
card(S, r"Length of \(\vec A\) from components?", r"\(|\vec A| = \sqrt{A_1^2 + A_2^2 + A_3^2}\)")
card(S, r"Is \(\vec A\times(\vec B\times\vec C) = (\vec A\times\vec B)\times\vec C\)?", r"No, the cross product is not associative", r"The parentheses matter.",
     check=lambda: (not np.allclose(np.cross(DEL[0], np.cross(DEL[0], DEL[1])), np.cross(np.cross(DEL[0], DEL[0]), DEL[1]))) or (_ for _ in ()).throw(AssertionError()), mistake=True)
card(S, r"\(\vec A\times(\vec B\times\vec C) = \;?\) (\"BAC − CAB\")", r"\(\vec B(\vec A\cdot\vec C) - \vec C(\vec A\cdot\vec B)\)", r"Follows from the \(\epsilon\epsilon\) identity.",
     check=lambda: vchk(lambda A, B, C, D: (np.cross(A, np.cross(B, C)), B*np.dot(A, C) - C*np.dot(A, B))))
card(S, f"Free index ({H('אינדקס חופשי')})?", r"Appears once in each term; the equation holds for every value 1, 2, 3", r"\(A_i = B_i\) is three equations.")
card(S, f"Bound (dummy) index ({H('אינדקס קשור')})?", r"Appears twice in a term and is summed over 1, 2, 3", r"Its name doesn't matter: \(A_iB_i = A_jB_j\).")
card(S, f"Einstein summation convention ({H('הסכם הסכימה של אינשטיין')})?", r"An index repeated in a term is summed over, without writing \(\sum\)")
card(S, r"\(\vec A\cdot\vec B\) in index notation?", r"\(A_iB_i\)", check=lambda: vchk(lambda A, B, C, D: (np.einsum('i,i', A, B), np.dot(A, B))))
card(S, f"Kronecker delta ({H('הדלתא של קרונקר')}) \\(\\delta_{{ij}}\\)?", r"1 if \(i = j\), 0 if \(i \ne j\)", r"It's the identity matrix in index form.")
card(S, r"\(\delta_{ij}A_j = \;?\)", r"\(A_i\)", r"In the sum over \(j\), only the term \(j = i\) survives.", check=lambda: vchk(lambda A, B, C, D: (np.einsum('ij,j', DEL, A), A)))
card(S, r"\(\delta_{ii} = \;?\)", r"3", r"Summed over \(i\): \(\delta_{11} + \delta_{22} + \delta_{33}\). A common slip is writing 1.",
     check=lambda: close(np.einsum('ii', DEL), 3), mistake=True)
card(S, r"Is \(\delta_{ij}\) symmetric?", r"Yes: \(\delta_{ij} = \delta_{ji}\)")
card(S, f"Levi-Civita symbol ({H('סימן לוי-צ׳יוויטה')}): which components are \\(+1\\)?", r"\(\epsilon_{123} = \epsilon_{231} = \epsilon_{312} = +1\)", r"The cyclic orders of 1, 2, 3.",
     check=lambda: (EPS[0,1,2] == EPS[1,2,0] == EPS[2,0,1] == 1) or (_ for _ in ()).throw(AssertionError()))
card(S, r"Levi-Civita: which components are \(-1\)?", r"\(\epsilon_{132} = \epsilon_{213} = \epsilon_{321} = -1\)", r"The anti-cyclic orders.")
card(S, r"\(\epsilon_{ijk}\) when two indices are equal?", r"0", r"Antisymmetry: for example \(\epsilon_{112} = -\epsilon_{112}\), so it must be 0.")
card(S, r"\(\epsilon_{ijk}\) under a cyclic permutation of the indices?", r"Unchanged: \(\epsilon_{ijk} = \epsilon_{kij} = \epsilon_{jki}\)",
     check=lambda: np.allclose(EPS, np.transpose(EPS, (1, 2, 0))) or (_ for _ in ()).throw(AssertionError()))
card(S, r"\(\epsilon_{ijk}\) when you swap two indices?", r"It flips sign (antisymmetric)", check=lambda: np.allclose(EPS, -np.transpose(EPS, (1, 0, 2))) or (_ for _ in ()).throw(AssertionError()))
card(S, r"\((\vec A\times\vec B)_i\) in index notation?", r"\(\epsilon_{ijk}A_jB_k\)", check=lambda: vchk(lambda A, B, C, D: (np.einsum('ijk,j,k', EPS, A, B), np.cross(A, B))))
card(S, r"\(\vec A\cdot(\vec B\times\vec C)\) in index notation?", r"\(\epsilon_{ijk}A_iB_jC_k\)", check=lambda: vchk(lambda A, B, C, D: (np.einsum('ijk,i,j,k', EPS, A, B, C), np.dot(A, np.cross(B, C)))))
card(S, r"\(\epsilon_{ijk}\epsilon_{i\ell m} = \;?\)", r"\(\delta_{j\ell}\delta_{km} - \delta_{jm}\delta_{k\ell}\)", r"Same first index on both; pair \"same positions\" minus \"crossed positions\".",
     check=lambda: np.allclose(np.einsum('ijk,ilm->jklm', EPS, EPS), np.einsum('jl,km->jklm', DEL, DEL) - np.einsum('jm,kl->jklm', DEL, DEL)) or (_ for _ in ()).throw(AssertionError()))
card(S, r"In \(\epsilon_{ijk}\epsilon_{i\ell m} = \delta_{j\ell}\delta_{km} - \delta_{jm}\delta_{k\ell}\), which indices are free?", r"\(j, k, \ell, m\) (\(i\) is summed)",
     r"So it stands for \(3^4 = 81\) equations. (The notes list the free indices as \(i, j, \ell, m\); that's a slip.)", mistake=True)
card(S, r"\((\vec A\times\vec B)\cdot(\vec C\times\vec D) = \;?\)", r"\((\vec A\cdot\vec C)(\vec B\cdot\vec D) - (\vec A\cdot\vec D)(\vec B\cdot\vec C)\)", r"Write it with two \(\epsilon\)'s and use the \(\epsilon\epsilon\) identity.",
     check=lambda: vchk(lambda A, B, C, D: (np.dot(np.cross(A, B), np.cross(C, D)), np.dot(A, C)*np.dot(B, D) - np.dot(A, D)*np.dot(B, C))))
card(S, r"Two cross products in one expression: why give their dummy indices different names?", r"Otherwise one index appears 4 times and the sums can't be separated",
     r"\(\epsilon_{ijk}A_jB_k\,\epsilon_{i\ell m}C_\ell D_m\), not \(\epsilon_{ijk}A_jB_k\,\epsilon_{ijk}C_jD_k\).", mistake=True)
card(S, r"In index notation, does the order of the factors matter?", r"No", r"Each factor is just a number (a component), so they commute. Only the vector notation needs the order.")

# =====================================================================
S = "L02 Functions and derivatives"
card(S, f"Domain ({H('תחום הגדרה')}) and range ({H('טווח')}) of a function?", r"Domain: all inputs where it's defined. Range: all outputs it can give.")
card(S, r"Domain and range of \(e^x\)?", r"Domain: all real \(x\). Range: \(e^x > 0\).")
card(S, f"Inverse function ({H('פונקציה הופכית')})?", r"\(f^{-1}\) with \(f^{-1}(f(x)) = x\)")
card(S, r"Inverse of \(e^x\), with its domain?", r"\(\ln x\), defined for \(x > 0\)", r"The domain of the inverse is the range of the original.")
card(S, r"Why does \(x^2\) have an inverse only on part of its domain?", r"It isn't one-to-one: \(x\) and \(-x\) give the same value", r"Restrict to \(x \ge 0\); then the inverse is \(\sqrt x\).")
card(S, r"\(\displaystyle\lim_{x\to1}\frac{x^2-1}{x-1} = \;?\)", r"2", r"During the limit \(x \ne 1\), so you may cancel \((x-1)\), leaving \(x + 1\).",
     check=lambda: z(sp.limit((x**2 - 1)/(x - 1), x, 1) - 2))
card(S, r"Derivative (definition)?", r"\(f'(x_0) = \displaystyle\lim_{x\to x_0}\frac{f(x)-f(x_0)}{x-x_0}\)", r"The rate of change of \(f\) at \(x_0\).")
card(S, r"\(\dfrac{d}{dx}x^n = \;?\)", r"\(nx^{n-1}\)", check=lambda: z(sp.diff(x**sp.Symbol('n'), x) - sp.Symbol('n')*x**(sp.Symbol('n') - 1)))
card(S, r"\(\dfrac{d}{dx}\tan x = \;?\)", r"\(\dfrac{1}{\cos^2 x}\)", r"Quotient rule on \(\sin x/\cos x\), then \(\sin^2 + \cos^2 = 1\).", check=lambda: z(sp.diff(sp.tan(x), x) - 1/sp.cos(x)**2))
card(S, r"\(\dfrac{d}{dx}\ln x = \;?\)", r"\(\dfrac1x\)", check=lambda: z(sp.diff(sp.log(x), x) - 1/x))
card(S, r"\(\dfrac{d}{dx}\sinh x\) and \(\dfrac{d}{dx}\cosh x\)?", r"\(\cosh x\) and \(\sinh x\) (no minus sign)", r"Unlike \(\cos\), whose derivative is \(-\sin\).",
     check=lambda: z(sp.diff(sp.sinh(x), x) - sp.cosh(x)) and z(sp.diff(sp.cosh(x), x) - sp.sinh(x)), mistake=True)
card(S, r"Product rule?", r"\((fg)' = f'g + fg'\)", check=lambda: z(sp.diff(sp.Function('f')(x)*sp.Function('g')(x), x) - (sp.Function('f')(x).diff(x)*sp.Function('g')(x) + sp.Function('f')(x)*sp.Function('g')(x).diff(x))))
card(S, r"Quotient rule?", r"\(\left(\dfrac fg\right)' = \dfrac{f'g - fg'}{g^2}\)", r"Numerator: derivative of the TOP first, then minus.",
     check=lambda: numeq(sp.diff(sp.sin(x)/sp.exp(x), x), (sp.cos(x)*sp.exp(x) - sp.sin(x)*sp.exp(x))/sp.exp(2*x), [x]))
card(S, r"Chain rule?", r"\(\dfrac{d}{dx}f(g(x)) = f'(g(x))\,g'(x)\)", r"Also written \(\frac{df}{dx} = \frac{df}{dg}\frac{dg}{dx}\).",
     check=lambda: z(sp.diff(sp.sin(x**3), x) - sp.cos(x**3)*3*x**2))
card(S, r"\(\dfrac{d}{dx}\sin\!\left(\dfrac{a}{x}\right) = \;?\)", r"\(-\dfrac{a}{x^2}\cos\!\left(\dfrac ax\right)\)", r"Chain rule: the inner derivative of \(a/x\) is \(-a/x^2\).",
     check=lambda: z(sp.diff(sp.sin(a/x), x) + a/x**2*sp.cos(a/x)))
card(S, r"\(\dfrac{d}{dx}a^x = \;?\)", r"\(a^x\ln a\)", r"Write \(a^x = e^{x\ln a}\) and use the chain rule.", check=lambda: z(sp.diff(sp.Symbol('A', positive=True)**x, x) - sp.Symbol('A', positive=True)**x*sp.log(sp.Symbol('A', positive=True))))
card(S, r"Derivative of an inverse function?", r"\(\dfrac{d}{dx}f^{-1}(x) = \dfrac{1}{f'\!\left(f^{-1}(x)\right)}\)",
     r"With \(y = f^{-1}(x)\): \(x = f(y)\), so \(1 = f'(y)\,\frac{dy}{dx}\).", check=lambda: numeq(sp.diff(sp.asin(x), x), 1/sp.cos(sp.asin(x)), [x], 0.1, 0.9))
card(S, f"Linear approximation ({H('הקירוב הליניארי')}) near \\(x_0\\)?", r"\(f(x) \approx f(x_0) + f'(x_0)(x - x_0)\)", r"It's the tangent line to the graph at \(x_0\).")
card(S, r"Linear approximation of \(e^x\) near 0?", r"\(1 + x\)", check=lambda: z(sp.series(sp.exp(x), x, 0, 2).removeO() - (1 + x)))
card(S, r"L'Hôpital's rule: the formula?", r"\(\displaystyle\lim\frac{f}{g} = \lim\frac{f'}{g'}\)", r"From the linear approximations of \(f\) and \(g\) near \(x_0\).")
card(S, r"L'Hôpital's rule: when may you use it?", r"When \(f, g \to 0\) (or both \(\to\infty\)) and \(\lim f'/g'\) exists", r"It also works for \(x\to\infty\).")
card(S, r"L'Hôpital: do you differentiate the quotient \(f/g\)?", r"No: differentiate \(f\) and \(g\) separately", r"\(\lim f'/g'\), not \(\lim (f/g)'\).", mistake=True)
card(S, r"Using L'Hôpital on a limit that isn't \(0/0\) or \(\infty/\infty\)?", r"Wrong: the rule doesn't apply", r"Example: \(\lim_{x\to0}\frac{x+1}{x+2} = \frac12\), but \(\frac{1}{1} = 1\).",
     check=lambda: z(sp.limit((x + 1)/(x + 2), x, 0) - sp.Rational(1, 2)), mistake=True)
card(S, r"\(\displaystyle\lim_{x\to0}\frac{\sin x}{x} = \;?\)", r"1", r"L'Hôpital: \(\cos 0/1\).", check=lambda: z(sp.limit(sp.sin(x)/x, x, 0) - 1))
card(S, r"\(\displaystyle\lim_{x\to\infty}x^n e^{-x} = \;?\)", r"0", r"Apply L'Hôpital \(n\) times: the exponential beats any power.", check=lambda: z(sp.limit(x**5*sp.exp(-x), x, sp.oo)))

# =====================================================================
S = "L03 Taylor series"
n_ = sp.Symbol('n', integer=True, nonnegative=True)
card(S, f"Taylor series ({H('טור טיילור')}) of \\(f\\) around \\(x_0\\)?", r"\(f(x) = \displaystyle\sum_{n=0}^{\infty}\frac{f^{(n)}(x_0)}{n!}(x - x_0)^n\)",
     check=lambda: z(sum(sp.diff(sp.exp(2*x)*sp.cos(x), x, j).subs(x, 1)/sp.factorial(j)*(x - 1)**j for j in range(6)) - sp.series(sp.exp(2*x)*sp.cos(x), x, 1, 6).removeO()))
card(S, r"Taylor coefficient \(c_n\)?", r"\(c_n = \dfrac{f^{(n)}(x_0)}{n!}\)",
     r"Differentiate the series \(n\) times and set \(x = x_0\): only the \(n\)-th term survives, as \(n!\,c_n\).")
card(S, r"Taylor series of \(e^x\) around 0?", r"\(1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots\)", check=lambda: z(sp.series(sp.exp(x), x, 0, 4).removeO() - (1 + x + x**2/2 + x**3/6)))
card(S, r"Taylor series of \(\sin x\) around 0?", r"\(x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \dots\)", r"Only odd powers: \(\sin\) is odd.", check=lambda: z(sp.series(sp.sin(x), x, 0, 6).removeO() - (x - x**3/6 + x**5/120)))
card(S, r"Taylor series of \(\cos x\) around 0?", r"\(1 - \dfrac{x^2}{2!} + \dfrac{x^4}{4!} - \dots\)", r"Only even powers. You can also get it by differentiating the \(\sin\) series.",
     check=lambda: z(sp.series(sp.cos(x), x, 0, 6).removeO() - (1 - x**2/2 + x**4/24)))
card(S, r"Taylor series of \((1+x)^p\) around 0?", r"\(1 + px + \dfrac{p(p-1)}{2}x^2 + \dots\)", r"Works for any real \(p\) (for \(|x| < 1\)).",
     check=lambda: z(sp.series((1 + x)**p, x, 0, 3).removeO() - (1 + p*x + p*(p - 1)/2*x**2)))
card(S, r"\(\sqrt{1+x}\) to second order?", r"\(1 + \dfrac x2 - \dfrac{x^2}{8}\)", r"\((1+x)^p\) with \(p = \tfrac12\).", check=lambda: z(sp.series(sp.sqrt(1 + x), x, 0, 3).removeO() - (1 + x/2 - x**2/8)))
card(S, r"\(\dfrac{1}{1-x}\) around 0?", r"\(1 + x + x^2 + x^3 + \dots\) (for \(|x| < 1\))", r"\((1+y)^p\) with \(p = -1\), \(y = -x\).", check=lambda: z(sp.series(1/(1 - x), x, 0, 4).removeO() - (1 + x + x**2 + x**3)))
card(S, r"\(\ln(1+x)\) around 0?", r"\(x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \dots\)", r"Integrate the series of \(\frac{1}{1+x}\) term by term.", check=lambda: z(sp.series(sp.log(1 + x), x, 0, 4).removeO() - (x - x**2/2 + x**3/3)))
card(S, r"Why are a few terms enough when \(|x| \ll 1\)?", r"Each term is much smaller than the one before it")
card(S, r"What does \(\mathcal O(x^n)\) mean?", r"Terms of order \(x^n\) and higher")
card(S, r"How does the linear approximation relate to the Taylor series?", r"It's the Taylor series cut after the \(n = 1\) term")
card(S, r"What does the \(n = 2\) term add to the linear approximation?", r"It accounts for \(f'\) changing near \(x_0\) (at rate \(f''(x_0)\))", r"Similarly, the \(n = 3\) term accounts for \(f''\) changing.")
card(S, r"\(\sin x\) around \(x_0 = \frac{\pi}{2}\) (first terms)?", r"\(1 - \dfrac12\left(x - \dfrac\pi2\right)^2 + \dfrac{1}{24}\left(x - \dfrac\pi2\right)^4 - \dots\)",
     r"Shortcut: \(\sin x = \cos(x - \frac\pi2)\), then use the \(\cos\) series.", check=lambda: z(sp.series(sp.sin(x), x, sp.pi/2, 5).removeO() - (1 - (x - sp.pi/2)**2/2 + (x - sp.pi/2)**4/24)))
card(S, r"Taylor series around \(x_0\): powers of what?", r"Of \((x - x_0)\), not of \(x\)", mistake=True)
card(S, r"Commonly forgotten factor in the Taylor coefficients?", r"The \(\dfrac{1}{n!}\)", mistake=True)
card(S, r"Faster way to expand a product like \(\dfrac{\sin x\,\sqrt{1+2x^2}}{x}\)?", r"Multiply the known series of each factor, keeping terms up to the order you need",
     r"No need to differentiate the whole product.")
card(S, r"\(\dfrac{\sin x\,\sqrt{1+2x^2}}{x}\) to second order?", r"\(1 + \dfrac56 x^2\)", r"\((1 - \frac{x^2}{6})(1 + x^2) = 1 + x^2 - \frac{x^2}{6} + \dots\)",
     check=lambda: z(sp.series(sp.sin(x)*sp.sqrt(1 + 2*x**2)/x, x, 0, 3).removeO() - (1 + sp.Rational(5, 6)*x**2)))
card(S, r"Taylor remainder after the \((\Delta x)^n\) term (Lagrange form)?", r"\(R_n = \dfrac{f^{(n+1)}(\bar x)}{(n+1)!}(\Delta x)^{n+1}\), \(\bar x\) between \(x_0\) and \(x\)",
     r"The theorem doesn't say where exactly \(\bar x\) is.")
def chk_rem():
    xx = math.pi/6; approx = xx - xx**3/6; bound = xx**5/120
    return (abs(math.sin(xx) - approx) <= bound) or (_ for _ in ()).throw(AssertionError())
card(S, r"Error bound for \(\sin x \approx x - \frac{x^3}{6}\)?", r"\(|R_4| \le \dfrac{|x|^5}{5!}\)", r"\(|f^{(5)}(\bar x)| = |\cos\bar x| \le 1\). At \(x = \pi/6\): bound ≈ 0.000328, actual error ≈ 0.000326.", check=chk_rem)

# =====================================================================
S = "L04 Integrals"
card(S, r"Definite integral (definition)?", r"\(\displaystyle\int_a^b f(x)\,dx = \lim_{\Delta x\to0}\sum f(x_i)\,\Delta x\)", r"Split \([a,b]\) into small pieces, add value × width.")
card(S, r"Geometric meaning of \(\int_a^b f\,dx\)?", r"The area between the graph and the \(x\)-axis", r"Parts where \(f < 0\) count as negative area.")
card(S, r"\(\displaystyle\int_a^b dx = \;?\)", r"\(b - a\)", r"The lengths of the pieces add up to the length of the interval.")
card(S, f"Upper and lower Riemann sums ({H('סכום רימן')})?", r"Use the largest / smallest value of \(f\) in each piece", r"The integral is between them; both tend to it as the pieces shrink.")
card(S, f"Antiderivative ({H('פונקציה קדומה')})?", r"\(F\) with \(F'(x) = f(x)\); defined up to an added constant", r"Differentiation erases the constant, so integration can't recover it.")
card(S, r"\(\displaystyle\int\frac{dx}{x} = \;?\)", r"\(\ln|x| + C\)", r"For \(x < 0\): \(\frac{d}{dx}\ln(-x) = \frac{1}{x}\) too.", check=lambda: numeq(sp.diff(sp.log(-x), x), 1/x, [x], -2, -0.2))
card(S, f"Fundamental theorem of calculus ({H('המשפט היסודי')})?", r"\(\displaystyle\int_a^b f(x)\,dx = F(b) - F(a)\)", r"\(F\) is any antiderivative of \(f\).",
     check=lambda: close(quad(math.cos, 0.3, 1.4)[0], math.sin(1.4) - math.sin(0.3)))
card(S, r"Why is \(G(x) = \int_a^x f(t)\,dt\) an antiderivative of \(f\)?", r"Moving \(x\) to \(x + \Delta x\) adds a sliver of area ≈ \(f(x)\Delta x\)", r"So \(\Delta G/\Delta x \to f(x)\).")
card(S, f"Integration by parts ({H('אינטגרציה בחלקים')})?", r"\(\displaystyle\int f g'\,dx = fg - \int f' g\,dx\)", r"Integrate the product rule \((fg)' = f'g + fg'\) and rearrange.",
     check=lambda: z(sp.integrate(x*sp.exp(x), x) - (x*sp.exp(x) - sp.integrate(sp.exp(x), x))))
card(S, r"Integration by parts: how to choose \(f\) and \(g'\)?", r"\(f\): the factor that gets simpler when differentiated (like \(x^n\)). \(g'\): one you can integrate.")
card(S, r"Integration by parts with limits?", r"\(\displaystyle\int_a^b fg'\,dx = \Big[fg\Big]_a^b - \int_a^b f'g\,dx\)")
card(S, r"\(\displaystyle\int x e^x\,dx = \;?\)", r"\(xe^x - e^x + C\)", r"Parts with \(f = x\), \(g' = e^x\).", check=lambda: z(sp.diff(x*sp.exp(x) - sp.exp(x), x) - x*sp.exp(x)))
card(S, r"\(\displaystyle\int_0^{\pi/2} x^2\sin x\,dx = \;?\)", r"\(\pi - 2\)", r"Parts twice: each step lowers the power of \(x\).", check=lambda: close(quad(lambda s: s*s*math.sin(s), 0, math.pi/2)[0], math.pi - 2))
card(S, f"Substitution ({H('הצבה')}): the rule?", r"\(\displaystyle\int_a^b f(g(x))\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du\)", r"With \(u = g(x)\), \(du = g'(x)\,dx\).",
     check=lambda: close(quad(lambda s: math.cos(s*s)*2*s, 0.2, 1.1)[0], quad(math.cos, 0.04, 1.21)[0]))
card(S, r"Substitution in a definite integral: what happens to the limits?", r"Change them to the new variable; then no need to go back to \(x\)", mistake=True)
card(S, r"Substitution: the commonly forgotten step?", r"Replacing \(dx\) using \(du = g'(x)\,dx\)", mistake=True)
card(S, r"\(\displaystyle\int\sin^2x\cos^3x\,dx\)?", r"\(\dfrac{\sin^3x}{3} - \dfrac{\sin^5x}{5} + C\)", r"\(u = \sin x\), and \(\cos^2x = 1 - u^2\).",
     check=lambda: z(sp.diff(sp.sin(x)**3/3 - sp.sin(x)**5/5, x) - sp.sin(x)**2*sp.cos(x)**3))
card(S, r"\(\displaystyle\int\sqrt{1-x^2}\,dx\): which substitution?", r"\(x = \sin\theta\), \(dx = \cos\theta\,d\theta\)", r"Then \(\sqrt{1 - \sin^2\theta} = \cos\theta\) (taking \(-\frac\pi2 \le \theta \le \frac\pi2\)).")
card(S, r"\(\displaystyle\int\sqrt{1-x^2}\,dx = \;?\)", r"\(\tfrac12\left(\arcsin x + x\sqrt{1-x^2}\right) + C\)",
     check=lambda: numeq(sp.diff((sp.asin(x) + x*sp.sqrt(1 - x**2))/2, x), sp.sqrt(1 - x**2), [x], -0.9, 0.9))
card(S, r"Universal trig substitution: when to use it?", r"For rational functions of \(\sin x\) and \(\cos x\)", r"It turns the integrand into a rational function of \(t\).")
card(S, r"Universal substitution \(t = \tan\frac x2\): \(\sin x = \;?\)", r"\(\dfrac{2t}{1+t^2}\)", check=lambda: numeq(2*sp.tan(x/2)/(1 + sp.tan(x/2)**2), sp.sin(x), [x], -2.5, 2.5))
card(S, r"Universal substitution \(t = \tan\frac x2\): \(\cos x = \;?\)", r"\(\dfrac{1-t^2}{1+t^2}\)", check=lambda: numeq((1 - sp.tan(x/2)**2)/(1 + sp.tan(x/2)**2), sp.cos(x), [x], -2.5, 2.5))
card(S, r"Universal substitution \(t = \tan\frac x2\): \(dx = \;?\)", r"\(\dfrac{2\,dt}{1+t^2}\)", r"Differentiate \(x = 2\arctan t\).", check=lambda: z(sp.diff(2*sp.atan(t), t) - 2/(1 + t**2)))
card(S, r"\(\displaystyle\int\frac{dx}{\sin x + \cos x + 1} = \;?\)", r"\(\ln\left|\tan\frac x2 + 1\right| + C\)", r"With \(t = \tan\frac x2\) it becomes \(\int\frac{dt}{t+1}\).",
     check=lambda: numeq(sp.diff(sp.log(sp.tan(x/2) + 1), x), 1/(sp.sin(x) + sp.cos(x) + 1), [x], 0.1, 2.5))
card(S, f"Partial fractions ({H('פירוק לשברים חלקיים')}): the idea?", r"Split a rational function into a sum of simple fractions you can integrate")
card(S, r"\(\dfrac{1}{x^2 + x}\) as partial fractions?", r"\(\dfrac1x - \dfrac{1}{x+1}\)", check=lambda: z(1/x - 1/(x + 1) - 1/(x**2 + x)))
card(S, r"\(\displaystyle\int\frac{dx}{x^2 - a^2} = \;?\)", r"\(\dfrac{1}{2a}\ln\left|\dfrac{x-a}{x+a}\right| + C\)", r"\(\frac{1}{x^2-a^2} = \frac{1}{2a}\left(\frac{1}{x-a} - \frac{1}{x+a}\right)\).",
     check=lambda: numeq(sp.diff(sp.log((x - a)/(x + a))/(2*a), x), 1/(x**2 - a**2), [x, a], 0.1, 0.5) if False else numeq(sp.diff(sp.log((x - 0.3)/(x + 0.3))/(0.6), x), 1/(x**2 - 0.09), [x], 0.5, 2))
card(S, r"Rational function where the top's degree ≥ the bottom's: first step?", r"Polynomial division")
card(S, r"\(\displaystyle\int\frac{2x^2-4x-1}{x-3}\,dx = \;?\)", r"\(x^2 + 2x + 5\ln|x-3| + C\)", r"Division gives \(2x + 2 + \frac{5}{x-3}\).",
     check=lambda: z(sp.cancel((2*x**2 - 4*x - 1)/(x - 3) - (2*x + 2 + 5/(x - 3)))))
card(S, r"Completing the square in \(x^2 + x\)?", r"\(\left(x + \frac12\right)^2 - \frac14\)", check=lambda: z((x + sp.Rational(1, 2))**2 - sp.Rational(1, 4) - (x**2 + x)))
card(S, r"Integral up to \(\infty\): how is it computed?", r"Integrate up to \(b\), then take \(b \to \infty\)")
card(S, r"\(\displaystyle\int_1^{\infty}\frac{dx}{x^2 + x} = \;?\)", r"\(\ln 2\)", r"\(\left[\ln\frac{x}{x+1}\right]_1^\infty = \ln 1 - \ln\frac12\).", check=lambda: close(quad(lambda s: 1/(s*s + s), 1, math.inf)[0], math.log(2)))
card(S, r"\(\displaystyle\int_b^a f\,dx\) in terms of \(\int_a^b f\,dx\)?", r"\(-\displaystyle\int_a^b f\,dx\)")
card(S, r"Indefinite integral: the classic thing to forget?", r"The \(+C\)", mistake=True)

# =====================================================================
S = "L05 Curves and curvilinear coordinates"
card(S, f"Path ({H('מסילה')}) describing a curve?", r"\(\vec r(t) = (x(t), y(t), z(t))\), \(t_i \le t \le t_f\)", r"\(t\) increases monotonically along the curve.")
card(S, r"Is the parametrization of a curve unique?", r"No: any monotonic function \(T(t)\) can replace \(t\)",
     f"Paths describing the same curve are called equivalent paths ({H('מסילות שקולות')}).")
card(S, r"Is the path parameter \(t\) a time?", r"Not necessarily; it's just a label for the points", r"\"Velocity\" along the path is only an analogy.")
card(S, r"\"Velocity\" along a path?", r"\(\vec v(t) = \dot{\vec r}(t) = (\dot x, \dot y, \dot z)\); speed \(v = |\vec v|\)")
card(S, r"Right-handed helix (radius \(a\), pitch parameter \(h\))?", r"\(\vec r(t) = (a\cos t,\ a\sin t,\ ht)\)", r"The left-handed one has \(-a\sin t\) in \(y\).")
card(S, r"Arc length between \(A\) and \(B\) (general form)?", r"\(s_{AB} = \displaystyle\int_A^B |d\vec r|\)<br>\(= \displaystyle\int_A^B\sqrt{dx^2 + dy^2 + dz^2}\)")
card(S, r"Is \(\int\sqrt{dx^2+dy^2+dz^2}\) a triple integral?", r"No, it's one-dimensional", r"\(dx, dy, dz\) aren't independent: the curve ties them together.", mistake=True)
card(S, r"Arc length when the curve is given as \(y(x), z(x)\)?", r"\(s = \displaystyle\int\sqrt{1 + y'(x)^2 + z'(x)^2}\,dx\)", r"Factor \(dx\) out of the square root.",
     check=lambda: close(quad(lambda s: math.sqrt(1 + (2*s)**2), 1, 4)[0], quad(lambda s: math.sqrt((2*s)**2 + (4*s**3)**2), 1, 2)[0]))
card(S, r"Arc length with a parameter \(t\)?", r"\(s = \displaystyle\int_{t_A}^{t_B}\left|\frac{d\vec r}{dt}\right|dt = \int v(t)\,dt\)", r"The \"time\" is fictional; the result is a real length.")
card(S, r"Does the arc length depend on the parametrization?", r"No", r"Example: \((t, t^2, 0)\) on \([1,4]\) and \((t^2, t^4, 0)\) on \([1,2]\) give the same length.",
     check=lambda: close(quad(lambda s: math.sqrt(1 + 4*s*s), 1, 4)[0], quad(lambda s: math.sqrt(4*s*s + 16*s**6), 1, 2)[0]))
card(S, r"Length of wire for the helix \((a\cos t, a\sin t, ht)\) of height \(H\)?", r"\(H\sqrt{1 + a^2/h^2}\)", r"Speed \(\sqrt{a^2 + h^2}\) is constant; \(t\) runs from 0 to \(H/h\).",
     check=lambda: close(quad(lambda s: math.hypot(-1.3*math.sin(s), 1.3*math.cos(s), 0.4), 0, 5/0.4)[0], 5*math.sqrt(1 + 1.3**2/0.4**2)))
card(S, r"Natural (arc-length) parameter \(s\)?", r"\(s(t) = \displaystyle\int_{t_i}^t v(t')\,dt'\), the distance along the curve", r"With \(s\) as the parameter, \(|d\vec r/ds| = 1\).")
card(S, r"Circle of radius \(R\) with the arc-length parameter?", r"\(\vec r(s) = R\left(\cos\frac sR,\ \sin\frac sR,\ 0\right)\)", r"The angle is arc length ÷ radius.",
     check=lambda: z(sp.sqrt(sum(c**2 for c in sp.Matrix([R*sp.cos(sp.Symbol('s')/R), R*sp.sin(sp.Symbol('s')/R)]).diff(sp.Symbol('s')))) - 1) if False else numeq(sp.sqrt(sum(c**2 for c in sp.Matrix([1.7*sp.cos(t/1.7), 1.7*sp.sin(t/1.7)]).diff(t))), 1, [t]))
card(S, f"Orthogonal curvilinear coordinates ({H('קואורדינטות עקומות אורתוגונליות')})?", r"Three families of coordinate lines that meet at right angles")
card(S, r"Curvilinear unit vectors \(\hat e_i\): how do they differ from \(\hat x, \hat y, \hat z\)?", r"Their directions depend on the position")
card(S, f"Scale factor ({H('מקדם קנה מידה')}) \\(h_i\\)?", r"\(dl_i = h_i\,dx_i\): converts a coordinate change into a length",
     r"Example: changing \(\varphi\) by \(d\varphi\) at radius \(r_\perp\) moves you \(r_\perp\,d\varphi\).")
card(S, r"\(d\vec r\) in orthogonal curvilinear coordinates?", r"\(d\vec r = \sum_i h_i\,dx_i\,\hat e_i\)")
card(S, r"Volume element in orthogonal curvilinear coordinates?", r"\(dV = h_1h_2h_3\,dx_1\,dx_2\,dx_3\)", r"A small box with sides \(h_i\,dx_i\).")
card(S, r"Surface element \(d\vec S_{ij}\) in curvilinear coordinates?", r"\(h_i\,dx_i\,h_j\,dx_j\,\hat e_k\) (\(i,j,k\) cyclic)", r"Area of the face times its normal.")
def scale(xyz, qs):
    J = sp.Matrix(xyz).jacobian(qs); return [sp.simplify(sp.sqrt(sum(J[i, c]**2 for i in range(3)))) for c in range(3)]
rp, zz, ppos = sp.symbols('r_p z_ r_s', positive=True)
card(S, r"Cylindrical scale factors \((r_\perp, \varphi, z)\)?", r"\(h_{r_\perp} = 1,\ h_\varphi = r_\perp,\ h_z = 1\)",
     check=lambda: z(sum((s1 - s2)**2 for s1, s2 in zip(scale([rp*sp.cos(ph), rp*sp.sin(ph), zz], [rp, ph, zz]), [1, rp, 1]))))
card(S, r"Cylindrical \(d\vec r\)?", r"\(d\vec r = dr_\perp\,\hat r_\perp + r_\perp\,d\varphi\,\hat\varphi + dz\,\hat z\)")
th_p = sp.Symbol('th_p', positive=True)
card(S, r"Spherical scale factors \((r, \theta, \varphi)\)?", r"\(h_r = 1,\ h_\theta = r,\ h_\varphi = r\sin\theta\)",
     check=lambda: numeq(sum(scale([ppos*sp.sin(th_p)*sp.cos(ph), ppos*sp.sin(th_p)*sp.sin(ph), ppos*sp.cos(th_p)], [ppos, th_p, ph])), 1 + ppos + ppos*sp.sin(th_p), [ppos, th_p, ph], 0.2, 1.4))
card(S, r"Why is \(h_\varphi = r\sin\theta\) in spherical coordinates?", r"Changing \(\varphi\) moves on a circle of radius \(r\sin\theta\) (the distance from the \(z\)-axis)")
card(S, r"Spherical \(d\vec r\)?", r"\(d\vec r = dr\,\hat r + r\,d\theta\,\hat\theta + r\sin\theta\,d\varphi\,\hat\varphi\)")
card(S, r"Spherical: area element on a sphere of radius \(r\)?", r"\(d\vec S_{\theta\varphi} = r^2\sin\theta\,d\theta\,d\varphi\,\hat r\)", r"\(h_\theta h_\varphi = r\cdot r\sin\theta\), pointing along \(\hat r\).")
card(S, r"Cylindrical \(r_\perp\) vs spherical \(r\)?", r"\(r_\perp = \sqrt{x^2+y^2}\) (distance from the \(z\)-axis), \(r = \sqrt{x^2+y^2+z^2}\) (from the origin)",
     r"The notes for lecture 9 write cylindrical \(r\) without the \(\perp\); same meaning.", mistake=True)

# =====================================================================
S = "L06 First-order ODEs"
card(S, f"Differential equation ({H('משוואה דיפרנציאלית')}): what is the unknown?", r"A function (like \(x(t)\))")
card(S, r"Order of a differential equation?", r"The highest derivative that appears")
card(S, r"General first-order equation?", r"\(\dfrac{dx}{dt} = p(t, x)\)")
card(S, f"Separable equation ({H('הפרדת משתנים')}): its form?", r"\(\dfrac{dx}{dt} = \dfrac{m(t)}{n(x)}\)")
card(S, r"Separable equation, step 1?", r"Move everything with \(x\) to the \(dx\) side and everything with \(t\) to the \(dt\) side: \(n(x)\,dx = m(t)\,dt\)")
card(S, r"Separable equation, step 2?", r"Integrate both sides: \(\int n(x)\,dx = \int m(t)\,dt + C\)")
card(S, r"Separable equation, step 3?", r"Solve for \(x(t)\), then fix \(C\) from the initial condition")
card(S, r"Why is \"moving \(dx\) and \(dt\) around\" legitimate?", r"It's really a substitution: \(\int n(x(t))\,\dot x\,dt = \int n(x)\,dx\)")
card(S, r"Solve \(\dot x x^2 + t^2 = 1\), \(x(0) = 1\)?", r"\(x(t) = \sqrt[3]{3t - t^3 + 1}\)", r"\(\int x^2dx = \int(1 - t^2)dt\) gives \(\frac{x^3}{3} = t - \frac{t^3}{3} + C\), with \(C = \frac13\).",
     check=lambda: z(sp.diff((3*t - t**3 + 1)**sp.Rational(1, 3), t)*((3*t - t**3 + 1)**sp.Rational(1, 3))**2 + t**2 - 1))
card(S, f"What does the initial condition ({H('תנאי התחלה')}) do?", r"Fixes the integration constant \(C\)", r"Without it there's a whole family of solutions.")
card(S, r"Using the initial condition without a \(C\)?", r"Definite integrals: \(\displaystyle\int_{x_0}^{X}n(x)\,dx = \int_{t_0}^{T}m(t)\,dt\)", r"The lower limits are the initial values.")
card(S, r"How many constants are in the general solution of a first-order equation?", r"One")
card(S, f"Linear first-order equation ({H('משוואה ליניארית')})?", r"\(\dot x = f(t)\,x + g(t)\)", r"Only the first powers of \(x\) and \(\dot x\) appear.")
card(S, f"Homogeneous ({H('הומוגנית')}) linear equation?", r"\(g(t) = 0\): \(\dot x = f(t)\,x\)")
card(S, r"Solution of \(\dot x = f(t)\,x\)?", r"\(x = C\,e^{F(t)}\), with \(F(t) = \int f(t)\,dt\)", r"Separable: \(\frac{dx}{x} = f\,dt\), so \(\ln x = F + \text{const}\).",
     check=lambda: z(sp.diff(sp.Symbol('C')*sp.exp(sp.integrate(sp.sin(t)*t, t)), t) - sp.sin(t)*t*sp.Symbol('C')*sp.exp(sp.integrate(sp.sin(t)*t, t))))
card(S, r"Linear non-homogeneous equation: the ansatz (variation of constants)?", r"\(x(t) = c(t)\,e^{F(t)}\)", r"Like the homogeneous solution, but the constant becomes a function.")
card(S, r"Variation of constants: what equation does \(c(t)\) satisfy?", r"\(\dot c = g(t)\,e^{-F(t)}\)", r"Substituting the ansatz, the \(f\,c\,e^F\) terms cancel.",
     check=lambda: (lambda c_, F_, g_: z(sp.expand((c_*sp.exp(F_)).diff(t) - (F_.diff(t)*c_*sp.exp(F_) + g_)).subs(c_.diff(t), g_*sp.exp(-F_))))(sp.Function('c')(t), sp.Function('F')(t), sp.Function('g')(t)))
card(S, r"Variation of constants: then \(c(t) = \;?\)", r"\(c(t) = \displaystyle\int g(t)\,e^{-F(t)}\,dt\) (+ constant)", r"This constant stays in the final answer.")
card(S, r"Why don't you need a constant when computing \(F = \int f\,dt\)?", r"It cancels: it appears as \(e^{C}\) in \(x\) and \(e^{-C}\) in \(c(t)\)")
card(S, r"Solve \(\dot x = 5x + t\), \(x(0) = 0\)?", r"\(x(t) = \dfrac{e^{5t} - 1}{25} - \dfrac t5\)",
     check=lambda: (lambda s_: z(sp.diff(s_, t) - 5*s_ - t) and z(s_.subs(t, 0)))((sp.exp(5*t) - 1)/25 - t/5))
card(S, r"Solving \(\ln x = F(t) + C\): the common slip?", r"Forgetting that \(e^{F+C} = A\,e^{F}\): the constant multiplies, not adds", mistake=True)

# =====================================================================
S = "L07 Second-order ODEs"
card(S, r"Linear second-order equation?", r"\(\ddot x + p(t)\,\dot x + q(t)\,x = g(t)\)", r"Nonlinear if terms like \(x^2\), \(\dot x^2\) or \(x\dot x\) appear.")
card(S, r"Initial value problem for a second-order equation: which data?", r"\(x(t_0)\) and \(\dot x(t_0)\)", r"Two integration constants need two conditions.")
card(S, f"Existence and uniqueness ({H('משפט הקיום והיחידות')}) for linear 2nd order?", r"If \(p, q, g\) are continuous on an open interval, the IVP has exactly one solution there")
card(S, r"Why does knowing \(x(t_0)\) and \(\dot x(t_0)\) determine the solution?", r"The equation gives \(\ddot x(t_0)\), so you can step forward to \(t_0 + \Delta t\) and repeat")
card(S, f"Superposition principle ({H('עקרון הסופרפוזיציה')})?", r"For a linear homogeneous equation, \(a_1x_1 + a_2x_2\) is a solution if \(x_1, x_2\) are",
     r"Substituting, the equation splits into one for \(x_1\) and one for \(x_2\), each zero.")
card(S, r"\(\ddot x + p\dot x + qx = 0\) (constant \(p, q\)): the guess?", r"\(x = e^{rt}\)")
card(S, f"Characteristic equation ({H('המשוואה האופיינית')})?", r"\(r^2 + pr + q = 0\)", r"Substituting \(e^{rt}\) gives \(e^{rt}(r^2 + pr + q) = 0\).",
     check=lambda: z(sp.expand((sp.exp(r*t)).diff(t, 2) + p*(sp.exp(r*t)).diff(t) + q*sp.exp(r*t) - sp.exp(r*t)*(r**2 + p*r + q))))
card(S, r"Which number decides the type of solution?", r"The discriminant \(D = p^2 - 4q\)")
card(S, r"\(D > 0\): general solution?", r"\(x = a_1e^{r_1t} + a_2e^{r_2t}\)", r"Two different real roots.")
def chk_double():
    r0 = -p/2; xx = (a + b*t)*sp.exp(r0*t)
    return z((xx.diff(t, 2) + p*xx.diff(t) + p**2/4*xx))
card(S, r"\(D = 0\): general solution?", r"\(x = (a_1 + a_2t)\,e^{rt}\), with \(r = -\frac p2\)", r"One root only, so the second solution is \(te^{rt}\).", check=chk_double)
card(S, r"\(D = 0\) and you write only \(x = ae^{rt}\): what's wrong?", r"Only one constant, so you can't match both \(x(t_0)\) and \(\dot x(t_0)\)", r"The missing solution is \(te^{rt}\).", mistake=True)
def chk_complex():
    l_, m_ = sp.symbols('l m', positive=True); xx = sp.exp(-l_*t)*(a*sp.cos(m_*t) + b*sp.sin(m_*t))
    return z(xx.diff(t, 2) + 2*l_*xx.diff(t) + (l_**2 + m_**2)*xx)
card(S, r"\(D < 0\), roots \(r = -\lambda \pm i\mu\): general real solution?", r"\(x = e^{-\lambda t}(a_1\cos\mu t + a_2\sin\mu t)\)", check=chk_complex)
card(S, r"Complex roots but \(x\) is a real position: why are complex solutions still useful?", r"Their combinations \(\frac12(x_+ + x_-)\) and \(\frac{1}{2i}(x_+ - x_-)\) are real solutions",
     r"Superposition allows any linear combination.")
card(S, r"Difference of two solutions of the NON-homogeneous equation?", r"A solution of the homogeneous equation", r"The \(g(t)\) cancels in the difference.")
card(S, r"General solution of the non-homogeneous equation?", r"Homogeneous solution (2 constants) + one particular solution \(\tilde X\)")
card(S, r"Particular solution guess for \(g = g_0e^{\lambda t}\)?", r"\(\tilde X = c\,e^{\lambda t}\), \(c = \dfrac{g_0}{\lambda^2 + p\lambda + q}\)",
     check=lambda: z((g0 := sp.Symbol('g0')) and ((lambda Xt: Xt.diff(t, 2) + p*Xt.diff(t) + q*Xt - g0*sp.exp(lam*t))(g0/(lam**2 + p*lam + q)*sp.exp(lam*t)))))
card(S, r"Particular solution guess for \(g = g_0\cos\omega t\) (or \(\sin\))?", r"\(\tilde X = A\cos\omega t + B\sin\omega t\)", r"Both terms are needed: the \(\dot x\) term turns cos into sin.")
card(S, r"Guess for \(g = g_0\cos\omega t\) with only \(A\cos\omega t\)?", r"Fails when \(p \ne 0\): you need \(+B\sin\omega t\) too", mistake=True)
card(S, r"Particular solution guess for a polynomial \(g\) of degree \(N\)?", r"A polynomial of degree \(N\)")
card(S, r"Standard guess coincides with a homogeneous solution: fix?", r"Multiply the guess by \(t\) (by \(t^2\) if it's a double root)",
     r"Example: \(\ddot x - 2\dot x + x = e^t\) has particular solution \(\frac12t^2e^t\).",
     check=lambda: (lambda Xt: z(Xt.diff(t, 2) - 2*Xt.diff(t) + Xt - sp.exp(t)))(t**2*sp.exp(t)/2))
card(S, r"\(g\) is a sum or product of functions from the guess table?", r"Use the sum or product of the matching guesses")
def drive():
    A_, B_, g0 = sp.symbols('A B g0'); Xt = A_*sp.cos(w*t) + B_*sp.sin(w*t)
    ex = sp.expand(Xt.diff(t, 2) + p*Xt.diff(t) + q*Xt - g0*sp.cos(w*t))
    sol = sp.solve([ex.coeff(sp.cos(w*t)), ex.coeff(sp.sin(w*t))], [A_, B_], dict=True)[0]
    return sol[A_], sol[B_], g0
card(S, r"\(\ddot x + p\dot x + qx = g_0\cos\omega t\): amplitude \(G\) of the forced oscillation?", r"\(G = \dfrac{g_0}{\sqrt{(q - \omega^2)^2 + p^2\omega^2}}\)",
     check=lambda: (lambda s_: numeq(sp.sqrt(s_[0]**2 + s_[1]**2), s_[2]/sp.sqrt((q - w**2)**2 + p**2*w**2), [p, q, w, s_[2]]))(drive()))
card(S, r"Same equation: phase lag \(\delta\) in \(G\cos(\omega t - \delta)\)?", r"\(\tan\delta = \dfrac{p\,\omega}{q - \omega^2}\)",
     r"Exactly: \(\sin\delta = p\omega/\sqrt{\cdots}\), \(\cos\delta = (q - \omega^2)/\sqrt{\cdots}\), which fixes the quadrant.",
     check=lambda: (lambda s_: numeq(s_[1]/s_[0], p*w/(q - w**2), [p, q, w, s_[2]]))(drive()))
card(S, r"\(A\cos\omega t + B\sin\omega t\) as one cosine?", r"\(G\cos(\omega t - \delta)\), \(G = \sqrt{A^2 + B^2}\), \(\cos\delta = \frac AG,\ \sin\delta = \frac BG\)",
     check=lambda: numeq(sp.sqrt(a**2 + b**2)*sp.cos(w*t - sp.atan2(b, a)), a*sp.cos(w*t) + b*sp.sin(w*t), [a, b, w, t]))
card(S, r"Spring + linear drag \(m\ddot x = -kx - b\dot x\): \(p\) and \(q\)?", r"\(p = b/m,\ q = k/m\)")
card(S, r"Natural frequency of the spring?", r"\(\omega_0 = \sqrt{k/m}\)")
card(S, r"Small drag (\(D < 0\)): oscillation frequency \(\mu\)?", r"\(\mu = \sqrt{\omega_0^2 - \dfrac{b^2}{4m^2}} \lt \omega_0\)", r"Drag slows the oscillation a little.",
     check=lambda: (lambda kk, mm, bb: z(sp.im(sp.solve(r**2 + bb/mm*r + kk/mm, r)[1]).__abs__() - sp.sqrt(kk/mm - bb**2/(4*mm**2))) if False else close(abs(complex(np.roots([1, 0.3/1.2, 5/1.2])[0]).imag), math.sqrt(5/1.2 - 0.3**2/(4*1.2**2))))(5, 1.2, 0.3))
card(S, r"Small drag: decay time of the free oscillation?", r"\(1/\lambda = 2m/b\)", r"\(\lambda = p/2 = b/(2m)\) is minus the real part of the roots.")
card(S, r"Driven damped spring after a long time: what's left?", r"Only the forced oscillation at the driving frequency \(\omega\)",
     r"The homogeneous part decays; the forced part doesn't depend on the initial conditions.")
card(S, f"Resonance ({H('תהודה')})?", r"The forced amplitude is largest when \(\omega \approx \omega_0\), especially with small drag")
card(S, r"Large drag (\(D > 0\)): sign of the roots?", r"Both real and negative", r"\(\sqrt{p^2 - 4q} \lt p\) because \(q \gt 0\).")
card(S, r"When can the \(2\times2\) system for \(A, B\) have no solution?", r"Only if \(p = 0\) and \(q = \omega^2\)", r"No drag and driving exactly at the natural frequency.")

# =====================================================================
S = "L08 Multivariable functions"
f_ = x**2 - x*y + y**3
card(S, f"Partial derivative ({H('נגזרת חלקית')}) \\(\\partial f/\\partial x\\)?", r"The derivative with respect to \(x\), holding the other variables constant")
card(S, r"\(f = x^2 - xy + y^3\): \(f_x\) and \(f_y\)?", r"\(f_x = 2x - y,\quad f_y = -x + 3y^2\)", check=lambda: z(sp.diff(f_, x) - (2*x - y)) and z(sp.diff(f_, y) - (-x + 3*y**2)))
card(S, r"Mixed partials: is \(f_{xy} = f_{yx}\)?", r"Yes, when \(f\) and these derivatives are continuous", r"The notes call this Euler's theorem; it's also known as Schwarz's or Clairaut's theorem.",
     check=lambda: z(sp.diff(sp.exp(x*y)*sp.sin(x + y**2), x, y) - sp.diff(sp.exp(x*y)*sp.sin(x + y**2), y, x)))
card(S, r"Short notations for \(\dfrac{\partial^2 f}{\partial x\,\partial y}\)?", r"\(\partial_x\partial_y f = f_{xy}\)")
card(S, f"Total differential ({H('הדיפרנציאל')}) of \\(f(x,y)\\)?", r"\(df = \dfrac{\partial f}{\partial x}dx + \dfrac{\partial f}{\partial y}dy\)")
card(S, r"\(\dfrac{d}{dt}f(x(t), y(t)) = \;?\)", r"\(\dfrac{\partial f}{\partial x}\dfrac{dx}{dt} + \dfrac{\partial f}{\partial y}\dfrac{dy}{dt}\)", r"Example: \(f = x^2 + y^2\), \(x = t^2\), \(y = t\) gives \(4t^3 + 2t\).",
     check=lambda: z(sp.diff((t**2)**2 + t**2, t) - (2*t**2*2*t + 2*t*1)))
card(S, r"\(\dfrac{d}{dt}f(t, x(t)) = \;?\)", r"\(\dfrac{\partial f}{\partial t} + \dfrac{\partial f}{\partial x}\dfrac{dx}{dt}\)", r"\(t\) appears both directly and through \(x\).",
     check=lambda: z(sp.diff((t*sp.sin(X(t))), t) - (sp.sin(X(t)) + t*sp.cos(X(t))*X(t).diff(t))))
card(S, r"\(f(x,y)\) with \(x(u,v), y(u,v)\): \(\dfrac{\partial f}{\partial u} = \;?\)", r"\(\dfrac{\partial f}{\partial x}\dfrac{\partial x}{\partial u} + \dfrac{\partial f}{\partial y}\dfrac{\partial y}{\partial u}\)",
     check=lambda: (lambda xx, yy: z(sp.diff((xx**2*yy).subs({}), u) - (2*xx*yy*sp.diff(xx, u) + xx**2*sp.diff(yy, u))))(u*v, u + v**2))
card(S, f"Nabla operator ({H('נבלה')})?", r"\(\vec\nabla = (\partial_x, \partial_y, \partial_z)\)", r"A vector of derivative operators.")
card(S, f"Gradient ({H('גרדיאנט')})?", r"\(\vec\nabla f = \left(\dfrac{\partial f}{\partial x}, \dfrac{\partial f}{\partial y}, \dfrac{\partial f}{\partial z}\right)\)")
card(S, r"\(df\) using the gradient?", r"\(df = \vec\nabla f\cdot d\vec r\)")
card(S, f"Directional derivative ({H('נגזרת כיוונית')})?", r"\(D_{\hat a}f = \vec\nabla f\cdot\hat a\), with \(\hat a\) a unit vector", r"Take \(d\vec r = \hat a\,ds\) in \(df = \vec\nabla f\cdot d\vec r\).")
card(S, r"Directional derivative with a non-unit direction vector?", r"Normalize it first", r"Otherwise the rate is multiplied by the vector's length.", mistake=True)
card(S, r"Direction of fastest increase of \(f\), and the rate?", r"Along \(\vec\nabla f\), at rate \(|\vec\nabla f|\)", r"\(D_{\hat a}f = |\vec\nabla f|\cos\theta\) is largest at \(\theta = 0\).")
card(S, f"Level curve ({H('קו גובה')})?", r"The set of points where \(f(x,y)\) has a constant value")
card(S, r"Gradient vs the level curve through a point?", r"Perpendicular", r"Along the level curve \(df = 0 = \vec\nabla f\cdot d\vec r\).",
     check=lambda: z(sp.Matrix([sp.diff(x**2 + 2*y**2, x), sp.diff(x**2 + 2*y**2, y)]).dot(sp.Matrix([-2*y, x]))))
card(S, f"Level surface ({H('משטח רמה')}) of \\(f(x,y,z)\\)?", r"\(f(x,y,z) = w_0\), a constant; \(\vec\nabla f\) is normal to it")
card(S, r"Tangent plane to the graph \(z = f(x,y)\) at \((x_0,y_0)\)?", r"\(z - z_0 = f_x(x - x_0) + f_y(y - y_0)\)", r"The 2-variable linear approximation.")
card(S, r"Tangent plane to a level surface at \(\vec r_0\)?", r"\(\vec\nabla f(\vec r_0)\cdot(\vec r - \vec r_0) = 0\)", r"The plane perpendicular to the gradient.")
card(S, r"Tangent plane to the unit sphere at \((x_0, y_0, z_0)\)?", r"\(x_0x + y_0y + z_0z = 1\)", r"Gradient of \(\frac12(x^2+y^2+z^2)\) is \((x_0, y_0, z_0)\), and \(x_0^2+y_0^2+z_0^2 = 1\).")
card(S, r"Implicit surface \(f(x,y,z) = w_0\): \(\dfrac{\partial z}{\partial x} = \;?\)", r"\(-\dfrac{\partial f/\partial x}{\partial f/\partial z}\)",
     check=lambda: numeq(sp.diff(sp.sqrt(1 - x**2 - y**2), x), -x/sp.sqrt(1 - x**2 - y**2), [x, y], 0.1, 0.6))
def taylor2():
    fx = sp.exp(x)*sp.sin(y); dx, dy = sp.symbols('dx dy')
    T2 = (fx + sp.diff(fx, x)*dx + sp.diff(fx, y)*dy + sp.Rational(1, 2)*(sp.diff(fx, x, 2)*dx**2 + 2*sp.diff(fx, x, y)*dx*dy + sp.diff(fx, y, 2)*dy**2)).subs({x: 0.3, y: 0.5})
    e = 1e-3; return close(float(T2.subs({dx: e, dy: -e})), math.exp(0.3 + e)*math.sin(0.5 - e), 1e-8)
card(S, r"2-variable Taylor series to second order?", r"\(f + f_x\Delta x + f_y\Delta y\)<br>\(+\,\tfrac12(f_{xx}\Delta x^2 + 2f_{xy}\Delta x\Delta y\)<br>\(+\,f_{yy}\Delta y^2)\)",
     r"All derivatives at \((x_0, y_0)\). Note the factor 2 on the mixed term.", check=taylor2)
card(S, r"2-variable Taylor series, compact form?", r"\(f(\vec r_0 + \Delta\vec r) =\)<br>\(\displaystyle\sum_n \frac{1}{n!}(\Delta\vec r\cdot\vec\nabla)^n f(\vec r_0)\)")
card(S, r"\(e^{xy}\) around \((0,0)\) to second order?", r"\(1 + xy\)", r"Only \(f_{xy}(0,0) = 1\) is nonzero. Or: \(e^t\) with \(t = xy\).", check=lambda: z(sp.series(sp.exp(t), t, 0, 2).removeO().subs(t, x*y) - (1 + x*y)))
card(S, r"Critical (suspicious) point of \(f(x,y)\)?", r"\(\vec\nabla f = 0\): \(f_x = f_y = 0\)", r"Then the derivative in every direction is 0.")
card(S, r"Second-derivative test: the quantity \(D\)?", r"\(D = f_{xx}f_{yy} - f_{xy}^2\)", r"The determinant of the matrix of second derivatives.")
card(S, r"\(D \gt 0\) at a critical point?", r"Minimum if \(f_{xx} \gt 0\), maximum if \(f_{xx} \lt 0\)", r"\(f_{xx}\) and \(f_{yy}\) then have the same sign, so either one works.")
card(S, f"\\(D \\lt 0\\) at a critical point?", f"Saddle point ({H('נקודת אוכף')}): min in one direction, max in another")
card(S, r"\(D = 0\) at a critical point?", r"The test can't decide; you need higher-order terms")
card(S, r"\(f = \tfrac12(x^2 - y^2)\) at the origin?", r"Saddle point", r"\(f_{xx} = 1\), \(f_{yy} = -1\), so \(D = -1\).", check=lambda: z(sp.diff(x**2 - y**2, x, 2)/2*sp.diff(x**2 - y**2, y, 2)/2 + 1))
card(S, r"After finding all critical points, what else must you check?", r"The boundary of the domain", r"The largest or smallest value may be on the edge.", mistake=True)

# =====================================================================
S = "L09 Multiple integrals"
card(S, r"\(\iint_S dS\) (integrand 1)?", r"The area of the region \(S\)")
card(S, r"\(\iint_S f\,dS\) when \(f\) is a mass per unit area?", r"The total mass", r"Geometrically: the volume under the graph of \(f\).")
card(S, r"Iterated integral: may the inner limits depend on the outer variable?", r"Yes, e.g. \(\int dx\int_{y_1(x)}^{y_2(x)}dy\,f\)")
card(S, r"Rectangle and \(f(x)g(y)\): the double integral?", r"\(\left(\int f\,dx\right)\left(\int g\,dy\right)\)", r"Only when the limits of each variable don't depend on the other.",
     check=lambda: close(dblquad(lambda yy, xx: xx*yy, 0, 1, 0, 3)[0], 0.5*4.5))
card(S, r"Changing the order of integration over a non-rectangular region?", r"Re-describe the limits for the new order", r"The region stays the same; its description changes.", mistake=True)
card(S, r"Right triangle with legs \(a, b\): area as a double integral?", r"\(\displaystyle\int_0^a dx\int_0^{bx/a}dy = \frac{ab}{2}\)", check=lambda: close(dblquad(lambda yy, xx: 1, 0, 2, 0, lambda xx: 3*xx/2)[0], 3))
card(S, r"Polar coordinates: area element?", r"\(dS = r\,dr\,d\varphi\)", r"A small piece has sides \(dr\) and \(r\,d\varphi\).")
card(S, r"Circle area with \(\int_0^{2\pi}\!d\varphi\int_0^R dr\) (no \(r\))?", r"Gives \(2\pi R\), wrong: the area element needs the factor \(r\)", mistake=True)
card(S, f"Jacobian ({H('יעקוביאן')}) for \\(x, y \\to u, v\\)?", r"\(dx\,dy = \left|\det\dfrac{\partial(x,y)}{\partial(u,v)}\right|du\,dv\)", r"The absolute value keeps the area positive.")
card(S, r"Why does the Jacobian determinant appear?", r"A small \(du\,dv\) becomes a parallelogram whose area is a cross product", r"Its sides are \(\frac{\partial\vec r}{\partial u}du\) and \(\frac{\partial\vec r}{\partial v}dv\).")
card(S, r"Jacobian for polar coordinates?", r"\(r\)", check=lambda: z(sp.Matrix([r*sp.cos(ph), r*sp.sin(ph)]).jacobian([r, ph]).det() - r))
card(S, r"3D Jacobian?", r"\(dV = \left|\det\dfrac{\partial(x,y,z)}{\partial(u,v,w)}\right|du\,dv\,dw\)", r"From the triple product (volume of a parallelepiped).")
card(S, r"Spherical coordinates: \(x, y, z\)?", r"\(x = r\sin\theta\cos\varphi\)<br>\(y = r\sin\theta\sin\varphi\)<br>\(z = r\cos\theta\)", r"\(\theta\) is measured from the \(z\)-axis.")
card(S, r"Spherical coordinates: ranges?", r"\(r \ge 0,\ 0 \le \theta \le \pi,\ 0 \le \varphi \lt 2\pi\)", r"\(\theta\) only goes to \(\pi\), not \(2\pi\).", mistake=True)
card(S, r"Spherical volume element?", r"\(dV = r^2\sin\theta\,dr\,d\theta\,d\varphi\)",
     check=lambda: z(sp.simplify(sp.Matrix([r*sp.sin(th)*sp.cos(ph), r*sp.sin(th)*sp.sin(ph), r*sp.cos(th)]).jacobian([r, th, ph]).det()) - r**2*sp.sin(th)))
card(S, r"Volume of a ball of radius \(R\)?", r"\(\frac43\pi R^3\)", r"\(\int_0^R r^2dr\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\varphi = \frac{R^3}{3}\cdot2\cdot2\pi\).",
     check=lambda: close(tplquad(lambda pp, tt, rr: rr*rr*math.sin(tt), 0, 1.3, 0, math.pi, 0, 2*math.pi)[0], 4/3*math.pi*1.3**3, 1e-6))
card(S, r"Cylindrical volume element?", r"\(dV = r\,dr\,d\varphi\,dz\)", check=lambda: z(sp.Matrix([r*sp.cos(ph), r*sp.sin(ph), t]).jacobian([r, ph, t]).det() - r))
card(S, f"Solid angle element ({H('זווית מרחבית')}) \\(d\\Omega\\)?", r"\(d\Omega = \sin\theta\,d\theta\,d\varphi\)", r"On a sphere of radius \(r\): \(dS = r^2d\Omega\).")
card(S, r"Total solid angle around a point?", r"\(4\pi\)", r"\(\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\varphi = 2\cdot2\pi\). So a sphere's area is \(4\pi R^2\).",
     check=lambda: close(dblquad(lambda pp, tt: math.sin(tt), 0, math.pi, 0, 2*math.pi)[0], 4*math.pi))
card(S, r"Area of a piece of a sphere of radius \(R\) seen at solid angle \(\Omega\)?", r"\(S = R^2\Omega\)", r"Like arc length \(\ell = R\theta\) in 2D.")
card(S, r"Gaussian integral \(\displaystyle\int_{-\infty}^{\infty}e^{-x^2}dx\)?", r"\(\sqrt\pi\)", r"Square it, write as a double integral, switch to polar coordinates.",
     check=lambda: close(quad(lambda s: math.exp(-s*s), -math.inf, math.inf)[0], math.sqrt(math.pi)))

# =====================================================================
S = "L10 Vector fields"
Fx, Fy, Fz = sp.Function('F_x')(x, y, t), sp.Function('F_y')(x, y, t), sp.Function('F_z')(x, y, t)  # t plays z
def curl(F, vs=(x, y, t)): return sp.Matrix([sp.diff(F[2], vs[1]) - sp.diff(F[1], vs[2]), sp.diff(F[0], vs[2]) - sp.diff(F[2], vs[0]), sp.diff(F[1], vs[0]) - sp.diff(F[0], vs[1])])
def div(F, vs=(x, y, t)): return sum(sp.diff(F[i], vs[i]) for i in range(3))
def grad(f, vs=(x, y, t)): return sp.Matrix([sp.diff(f, s) for s in vs])
card(S, f"Scalar field vs vector field ({H('שדה סקלרי / שדה וקטורי')})?", r"A function of position returning a number / a vector")
card(S, r"Gradient: what kind of field does it give?", r"A vector field (from a scalar field)", r"Not every vector field is a gradient.")
card(S, f"Divergence ({H('דיברגנץ')})?", r"\(\vec\nabla\cdot\vec F = \partial_xF_x + \partial_yF_y + \partial_zF_z\)<br>\(= \partial_iF_i\)", r"Vector field in, scalar field out.")
card(S, f"Curl ({H('רוטור')}) in components?", r"\(x\): \(\partial_yF_z - \partial_zF_y\)<br>\(y\): \(\partial_zF_x - \partial_xF_z\)<br>\(z\): \(\partial_xF_y - \partial_yF_x\)",
     check=lambda: z(sum((c1 - c2)**2 for c1, c2 in zip(curl([Fx, Fy, Fz]), [sum(EPS[i, j, kk]*sp.diff([Fx, Fy, Fz][kk], (x, y, t)[j]) for j in range(3) for kk in range(3)) for i in range(3)]))))
card(S, r"Curl in index notation?", r"\(\vec\nabla\times\vec F = \epsilon_{ijk}\,\partial_jF_k\,\hat e_i\)")
card(S, r"Divergence: intuitive meaning?", r"Net outflow per unit volume: a source (\(\gt 0\)) or a sink (\(\lt 0\))")
card(S, r"Curl: intuitive meaning?", r"Swirl: a small paddle wheel would spin, with its axis along the curl (right-hand rule)")
card(S, f"Source-free ({H('חסר-מקורות')}) field?", r"\(\vec\nabla\cdot\vec F = 0\) everywhere")
card(S, f"Irrotational ({H('לא-סיבובי')}) field?", r"\(\vec\nabla\times\vec F = \vec 0\) everywhere")
card(S, r"\(\vec F = \frac12(x, y, 0)\): divergence and curl?", r"Divergence 1, curl 0", r"Irrotational, not source-free.",
     check=lambda: z(div([x/2, y/2, 0]) - 1) and z(sum(c**2 for c in curl([x/2, y/2, 0]))))
card(S, r"\(\vec F = \frac12(-y, x, 0)\): divergence and curl?", r"Divergence 0, curl \(\hat z\)", r"Source-free, swirling around the \(z\)-axis.",
     check=lambda: z(div([-y/2, x/2, 0])) and z(sum((c1 - c2)**2 for c1, c2 in zip(curl([-y/2, x/2, 0]), [0, 0, 1]))))
card(S, f"Conservative field ({H('שדה משמר')}), the notes' sign convention?", r"\(\vec F = -\vec\nabla\phi\)", f"\\(\\phi\\) is the scalar potential ({H('פוטנציאל סקלרי')}). Note the minus.")
card(S, r"Is every conservative field irrotational?", r"Yes: \(\vec\nabla\times\vec\nabla\phi = 0\)", r"\(\partial_j\partial_k\phi\) is symmetric in \(j,k\) and \(\epsilon_{ijk}\) is antisymmetric, so the sum is 0.",
     check=lambda: z(sum(c**2 for c in curl(grad(sp.Function('phi')(x, y, t))))))
card(S, f"Vector potential ({H('פוטנציאל וקטורי')})?", r"A field \(\vec A\) with \(\vec F = \vec\nabla\times\vec A\)")
card(S, r"If \(\vec F = \vec\nabla\times\vec A\), then?", r"\(\vec F\) is source-free: \(\vec\nabla\cdot(\vec\nabla\times\vec A) = 0\)", r"Same symmetric × antisymmetric argument.",
     check=lambda: z(div(curl([sp.Function('A1')(x, y, t), sp.Function('A2')(x, y, t), sp.Function('A3')(x, y, t)]))))
card(S, r"Vector potential of \(\frac12(-y, x, 0)\)?", r"\(\vec A = -\tfrac14(x^2 + y^2)\,\hat z\)", check=lambda: z(sum((c1 - c2)**2 for c1, c2 in zip(curl([0, 0, -(x**2 + y**2)/4]), [-y/2, x/2, 0]))))
card(S, f"Line integral ({H('אינטגרל מסלולי')}) of \\(\\vec F\\) along \\(C\\)?", r"\(\displaystyle\int_C\vec F\cdot d\vec r\)", r"For a force: the work done along the path.")
card(S, r"Computing a line integral with a parameter \(t\)?", r"\(\displaystyle\int_{t_i}^{t_f}\vec F(\vec r(t))\cdot\frac{d\vec r}{dt}\,dt\)")
card(S, r"Does the line integral depend on the parametrization?", r"No (as long as the direction along the curve is the same)", r"\(\frac{d\vec r}{dT}dT = \frac{d\vec r}{dt}dt\).")
card(S, r"\(\int\vec F\cdot d\vec r\) for \(\vec F = (2x, x+y, 0)\) along \((t, t^2, 0)\), \(1 \le t \le 4\)?", r"184.5", r"Integrand: \(2t + 2t^2 + 2t^3\).",
     check=lambda: close(quad(lambda s: 2*s + (s + s*s)*2*s, 1, 4)[0], 184.5) and close(quad(lambda s: 2*s*s*2*s + (s*s + s**4)*4*s**3, 1, 2)[0], 184.5))
card(S, r"Line integral of a conservative field \(\vec F = -\vec\nabla\phi\) from \(\vec r_i\) to \(\vec r_f\)?", r"\(-\left(\phi(\vec r_f) - \phi(\vec r_i)\right)\)", r"Depends only on the end points, not the path.")
card(S, r"Closed-loop integral of a conservative field?", r"0")
card(S, r"Finding \(\phi\) from \(\vec\nabla\phi\), step 1?", r"Integrate \(\partial_x\phi\) over \(x\); the \"constant\" is a function \(C(y,z)\)")
card(S, r"Finding \(\phi\) from \(\vec\nabla\phi\), step 2?", r"Differentiate with respect to \(y\), match \(\partial_y\phi\), and solve for \(C(y,z)\) up to \(C(z)\)")
card(S, r"Finding \(\phi\) from \(\vec\nabla\phi\), step 3?", r"Match \(\partial_z\phi\) to find \(C(z)\), then check by taking the gradient")
card(S, r"\(\vec\nabla\phi = (y+z,\ x+z,\ x+y+z)\): \(\phi = \;?\)", r"\(xy + xz + yz + \tfrac12 z^2 + C\)",
     check=lambda: z(sum((c1 - c2)**2 for c1, c2 in zip(grad(x*y + x*t + y*t + t**2/2), [y + t, x + t, x + y + t]))))
card(S, r"Area element on a surface \(z = f(x,y)\)?", r"\(dS = \sqrt{1 + f_x^2 + f_y^2}\;dx\,dy\)", r"\(dx\,dy\) is the projection: \(dS\cos\alpha\), with \(\cos\alpha = \hat n\cdot\hat z\).",
     check=lambda: close(dblquad(lambda rr, pp: rr/math.sqrt(1.5**2 - rr*rr)*1.5, 0, 2*math.pi, 0, 1.5 - 1e-12)[0], 2*math.pi*1.5**2, 1e-5))
card(S, r"Unit normal to the surface \(z = f(x,y)\) (pointing up)?", r"\(\hat n = \dfrac{(-f_x,\ -f_y,\ 1)}{\sqrt{1 + f_x^2 + f_y^2}}\)")
card(S, f"Flux ({H('שטף')}) of \\(\\vec F\\) through \\(S\\)?", r"\(\displaystyle\iint_S\vec F\cdot\hat n\,dS\)", r"You must choose which way \(\hat n\) points (for a closed surface: usually outward).")
card(S, r"Flux of \(a\vec r\) out of a sphere of radius \(R\)?", r"\(4\pi aR^3\)", r"On the sphere \(\vec F\cdot\hat n = aR\); times the area \(4\pi R^2\).",
     check=lambda: close(dblquad(lambda pp, tt: 0.7*1.3*1.3**2*math.sin(tt), 0, math.pi, 0, 2*math.pi)[0], 4*math.pi*0.7*1.3**3))
card(S, f"Circulation ({H('סירקולציה')}) of \\(\\vec F\\) around a closed curve \\(C\\)?", r"\(\Gamma_C = \displaystyle\oint_C\vec F\cdot d\vec r\)")
card(S, r"Curl as a limit?", r"\((\vec\nabla\times\vec F)\cdot\hat n = \displaystyle\lim_{A\to0}\frac{\Gamma_C}{A}\)", r"Circulation per unit area of a tiny loop perpendicular to \(\hat n\).")
card(S, f"Stokes' theorem ({H('משפט סטוקס')})?", r"\(\displaystyle\oint_C\vec F\cdot d\vec r = \iint_S(\vec\nabla\times\vec F)\cdot\hat n\,dS\)", r"\(S\) is any surface whose boundary is \(C\).")
card(S, r"Stokes: how are the direction of \(C\) and \(\hat n\) related?", r"By the right-hand rule", r"Fingers along \(C\), thumb along \(\hat n\).", mistake=True)
def stokes_chk():
    loop = quad(lambda s: (math.sin(s))*(-math.sin(s)) + (-math.cos(s))*math.cos(s), 0, 2*math.pi)[0]  # a=1, F=(y,-x,z)
    dome = dblquad(lambda pp, tt: -2*math.cos(tt)*math.sin(tt), 0, math.pi/2, 0, 2*math.pi)[0]
    return close(loop, -2*math.pi) and close(dome, -2*math.pi)
card(S, r"Stokes: does it matter which surface you pick?", r"No, any surface bounded by \(C\) gives the same flux of the curl",
     r"Example in the notes: a disk and a dome both give \(-2\pi a^2\) for \(\vec F = (y, -x, z)\).", check=stokes_chk)
card(S, f"Green's theorem ({H('משפט גרין')})?", r"\(\displaystyle\oint_C\vec F\cdot d\vec r = \iint_S\left(\partial_xF_y - \partial_yF_x\right)dS\), \(C\) counterclockwise", r"Stokes' theorem in the plane.")
card(S, r"For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on the curl?", r"\(\vec\nabla\times\vec F = \vec 0\)", r"Curl-free implies conservative via Stokes' theorem.")
card(S, r"For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on closed loops?", r"\(\oint_C\vec F\cdot d\vec r = 0\) for every closed loop \(C\)")
card(S, r"For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on paths?", r"\(\int\vec F\cdot d\vec r\) depends only on the end points, not the path", r"Two paths with the same ends form a closed loop, whose integral is 0.")
card(S, r"When can \"curl = 0\" fail to make the field conservative?", r"When \(\vec F\) isn't smooth somewhere inside the region a loop surrounds",
     r"Stokes needs continuous derivatives on the whole surface.", mistake=True)
def vortex():
    loop = quad(lambda s: (-math.sin(s))*(-math.sin(s)) + math.cos(s)*math.cos(s), 0, 2*math.pi)[0]
    F = [-y/(x**2 + y**2), x/(x**2 + y**2), 0]
    return close(loop, 2*math.pi) and z(curl(F)[2])
card(S, r"\(\vec F = \dfrac{(-y, x, 0)}{x^2+y^2}\): curl, and \(\oint\) around the \(z\)-axis?", r"Curl 0 (off the axis), but \(\oint = 2\pi\)", r"The field blows up on the \(z\)-axis, so Stokes doesn't apply there.", check=vortex)
card(S, f"Gauss's (divergence) theorem ({H('משפט גאוס')})?", r"\(\displaystyle\oint_S\vec F\cdot\hat n\,dS = \iiint_V\vec\nabla\cdot\vec F\,dV\)", r"\(S\) is the closed surface of \(V\); \(\hat n\) points outward.",
     check=lambda: close(4/3*math.pi*1.3**3*3*0.7, 4*math.pi*0.7*1.3**3))
card(S, r"Gauss's theorem: intuitive meaning?", r"Sources inside a volume produce the flux that leaves it")
card(S, r"Gravity field and mass density: the divergence equation?", r"\(\vec\nabla\cdot\vec g = -4\pi G\rho\)", r"The minus: gravity points toward the mass, not away.")
card(S, r"Gauss's theorem for a point mass \(M\): \(\vec g = \;?\)", r"\(\vec g = -\dfrac{GM}{r^2}\hat r\)", r"Sphere of radius \(r\): \(4\pi r^2g(r) = -4\pi GM\).",
     check=lambda: z(4*sp.pi*r**2*(-sp.Symbol('G')*sp.Symbol('M')/r**2) + 4*sp.pi*sp.Symbol('G')*sp.Symbol('M')))
card(S, r"Maxwell: which equation says there are no magnetic charges?", r"\(\vec\nabla\cdot\vec B = 0\)", r"No sources of \(\vec B\).")

# =====================================================================
S = "L11 Rotations and tensors"
Ms = sp.Matrix(2, 2, sp.symbols('M11 M12 M21 M22'))
card(S, r"Matrix element \(M_{ij}\)?", r"Row \(i\), column \(j\)")
card(S, f"Transpose ({H('שיחלוף')})?", r"\((M^T)_{ij} = M_{ji}\)", r"Rows become columns.")
card(S, r"Matrix product in index notation?", r"\(C_{ik} = A_{ij}B_{jk}\)", r"An \(m\times n\) times an \(n\times\ell\) gives \(m\times\ell\).",
     check=lambda: np.allclose(np.einsum('ij,jk->ik', A_ := np.random.rand(2, 3), B_ := np.random.rand(3, 4)), A_ @ B_) or (_ for _ in ()).throw(AssertionError()))
card(S, r"Is \(AB = BA\) for matrices?", r"Not in general", mistake=True, check=lambda: (not np.allclose(np.array([[0, 1], [0, 0]]) @ np.array([[0, 0], [1, 0]]), np.array([[0, 0], [1, 0]]) @ np.array([[0, 1], [0, 0]]))) or (_ for _ in ()).throw(AssertionError()))
card(S, r"\((AB)^T = \;?\)", r"\(B^TA^T\)", r"The order reverses.", check=lambda: np.allclose((A_ := np.random.rand(3, 3)) @ (B_ := np.random.rand(3, 3)), ((B_.T @ A_.T).T)) or (_ for _ in ()).throw(AssertionError()), mistake=True)
card(S, r"Identity matrix in index notation?", r"\(\delta_{ij}\)")
card(S, r"When does \(M^{-1}\) exist?", r"If and only if \(\det M \ne 0\)")
card(S, r"\(2\times2\) determinant?", r"\(M_{11}M_{22} - M_{12}M_{21}\)", check=lambda: z(Ms.det() - (Ms[0, 0]*Ms[1, 1] - Ms[0, 1]*Ms[1, 0])))
card(S, r"Inverse of a \(2\times2\) matrix?", r"\(\dfrac{1}{\det M}\begin{pmatrix}M_{22} & -M_{12}\\ -M_{21} & M_{11}\end{pmatrix}\)", r"Swap the diagonal, negate the off-diagonal, divide by det.",
     check=lambda: z(sum((Ms.inv() - sp.Matrix([[Ms[1, 1], -Ms[0, 1]], [-Ms[1, 0], Ms[0, 0]]])/Ms.det()).applyfunc(sp.simplify))))
def cof():
    M = np.random.rand(3, 3) + np.eye(3); inv = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            minor = np.delete(np.delete(M, j, 0), i, 1)
            inv[i, j] = (-1)**(i + j)*np.linalg.det(minor)/np.linalg.det(M)
    return np.allclose(inv, np.linalg.inv(M)) or (_ for _ in ()).throw(AssertionError())
card(S, r"General inverse (cofactors)?", r"\((M^{-1})_{ij} = \dfrac{(-1)^{i+j}\det\tilde M_{ji}}{\det M}\)", r"\(\tilde M_{ji}\): delete row \(j\) and column \(i\). Note the swapped indices.", check=cof)
card(S, f"Orthogonal matrix ({H('אורתוגונלית')})?", r"\(M^T = M^{-1}\)")
card(S, r"Dot product written with matrices?", r"\(\vec u\cdot\vec v = \vec u^{\,T}\vec v\)", r"A row vector times a column vector.")
card(S, r"Matrix times vector in index notation?", r"\(w_i = M_{ij}v_j\)")
card(S, r"Active vs passive rotation?", r"Active: rotate the contents of space. Passive: rotate the axes.")
Rth = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
card(S, r"2D rotation matrix \(R(\theta)\) (active, counterclockwise)?", r"\(\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}\)",
     r"From \(v_x' = v\cos(\alpha + \theta)\), \(v_y' = v\sin(\alpha + \theta)\).", check=lambda: z(sum((Rth*sp.Matrix([1, 0]) - sp.Matrix([sp.cos(th), sp.sin(th)])).applyfunc(sp.simplify))))
card(S, r"Clockwise rotation by \(\theta\) in terms of \(R(\theta)\)?", r"\(R(-\theta) = R^T(\theta)\)", check=lambda: z(sum((Rth.subs(th, -th) - Rth.T).applyfunc(sp.simplify))))
card(S, r"Rotation matrices: \(R^T = \;?\)", r"\(R^{-1}\) (they're orthogonal)", check=lambda: z(sum((Rth.T*Rth - sp.eye(2)).applyfunc(sp.simplify))))
card(S, r"Why don't rotations change dot products and lengths?", r"\(\vec u'\cdot\vec v' = \vec u^{\,T}R^TR\,\vec v = \vec u\cdot\vec v\)", r"Because \(R^TR = I\).")
card(S, r"Do 2D rotations commute?", r"Yes: \(R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)\)",
     check=lambda: (lambda t1, t2: z(sum((Rth.subs(th, t1)*Rth.subs(th, t2) - Rth.subs(th, t1 + t2)).applyfunc(sp.simplify))))(*sp.symbols('t1 t2')))
card(S, r"Passive rotation of the axes by \(\theta\): new components of a fixed vector?", r"\(\vec v' = R^T(\theta)\,\vec v\)", r"Same as actively rotating the vector by \(-\theta\).")
c_, s_ = sp.cos(th), sp.sin(th)
Rz = sp.Matrix([[c_, -s_, 0], [s_, c_, 0], [0, 0, 1]]); Rx = sp.Matrix([[1, 0, 0], [0, c_, -s_], [0, s_, c_]]); Ry = sp.Matrix([[c_, 0, s_], [0, 1, 0], [-s_, 0, c_]])
def rot_ok(Rm, ax):
    # orthogonal, det 1, fixes its axis, and small angle acts like cross product with the axis (right-hand rule)
    e = 1e-6; Rn = np.array(Rm.subs(th, e).evalf(), dtype=float); vv = rv()
    return (z(sum((Rm.T*Rm - sp.eye(3)).applyfunc(sp.simplify))) and z(sp.simplify(Rm.det() - 1))
            and np.allclose((Rn @ vv - vv)/e, np.cross(DEL[ax], vv), atol=1e-4)) or (_ for _ in ()).throw(AssertionError())
card(S, r"3D rotation about \(\hat z\), \(R_z(\theta)\)?", r"\(\begin{pmatrix}\cos\theta & -\sin\theta & 0\\ \sin\theta & \cos\theta & 0\\ 0 & 0 & 1\end{pmatrix}\)", r"Positive \(\theta\): right-hand rule about the axis.", check=lambda: rot_ok(Rz, 2))
card(S, r"3D rotation about \(\hat x\), \(R_x(\theta)\)?", r"\(\begin{pmatrix}1 & 0 & 0\\ 0 & \cos\theta & -\sin\theta\\ 0 & \sin\theta & \cos\theta\end{pmatrix}\)", r"Cyclic: \(x\to y\to z\) becomes \(y\to z\to x\).", check=lambda: rot_ok(Rx, 0))
card(S, r"3D rotation about \(\hat y\), \(R_y(\theta)\)?", r"\(\begin{pmatrix}\cos\theta & 0 & \sin\theta\\ 0 & 1 & 0\\ -\sin\theta & 0 & \cos\theta\end{pmatrix}\)",
     r"The minus is in the bottom-left: it rotates \(\hat z\) toward \(\hat x\).", check=lambda: rot_ok(Ry, 1), mistake=True)
card(S, r"Do 3D rotations about different axes commute?", r"Not in general; they do to first order for small angles",
     check=lambda: (not np.allclose(np.array(Rx.subs(th, 0.7)*Ry.subs(th, 0.5), dtype=float), np.array(Ry.subs(th, 0.5)*Rx.subs(th, 0.7), dtype=float))) or (_ for _ in ()).throw(AssertionError()))
card(S, r"Scalar, defined by rotations?", r"Unchanged under rotation of the axes: \(s' = s\)")
card(S, r"Vector, defined by rotations?", r"Components transform as \(v_i' = R^T_{ij}v_j\)", r"\(R\) is the rotation of the axes (a passive rotation), as in the notes.")
card(S, r"Rank-2 tensor, defined by rotations?", r"\(T_{ij}' = R^T_{i\ell}R^T_{jm}T_{\ell m}\), i.e. \(T' = R^TTR\)", r"Each index transforms like a vector index.",
     check=lambda: (lambda Rn, T: np.allclose(np.einsum('il,jm,lm->ij', Rn.T, Rn.T, T), Rn.T @ T @ Rn) or (_ for _ in ()).throw(AssertionError()))(np.array(Rz.subs(th, 0.6)*Rx.subs(th, 0.3), dtype=float), np.random.rand(3, 3)))
card(S, f"Tensor product ({H('מכפלה טנזורית')}) \\(\\vec v\\otimes\\vec w\\)?", r"The rank-2 tensor \(T_{ij} = v_iw_j\)", r"As a matrix: \(\vec v\,\vec w^{\,T}\).")
card(S, r"Rank of a product of tensors?", r"The number of free indices left over", r"Example: \(I_{ij}\omega_j\) has one free index, so it's a vector.")
def inertia():
    m_, P = 1.7, np.array([0.3, -1.1, 0.8]); I = m_*(np.dot(P, P)*np.eye(3) - np.outer(P, P)); wv = np.array([0.4, 1.2, -0.5])
    L = m_*np.cross(P, np.cross(wv, P)); KE = 0.5*m_*np.dot(np.cross(wv, P), np.cross(wv, P))
    return (np.allclose(I @ wv, L) and close(0.5*wv @ I @ wv, KE)) or (_ for _ in ()).throw(AssertionError())
card(S, f"Inertia tensor ({H('טנזור האינרציה')})?", r"\(I_{ij} = \displaystyle\iiint\left(\delta_{ij}x_kx_k - x_ix_j\right)\rho\,dV\)", r"Positions measured from the center of mass or the fixed point.", check=inertia)
card(S, r"Angular momentum and kinetic energy from the inertia tensor?", r"\(L_i = I_{ij}\omega_j,\quad E_K = \tfrac12 I_{ij}\omega_i\omega_j\)", check=inertia)
card(S, r"Are \(\vec L\) and \(\vec\omega\) always parallel?", r"No, only for rotation about a principal axis", mistake=True,
     check=lambda: (lambda I_: (np.linalg.norm(np.cross(I_ @ np.array([1, 1, 0]), np.array([1, 1, 0]))) > 1e-6) or (_ for _ in ()).throw(AssertionError()))(np.diag([1.0, 2.0, 3.0])))
card(S, r"Principal axes of a rigid body?", r"The eigenvector directions of the symmetric matrix \(I_{ij}\); the eigenvalues are the principal moments")
card(S, f"Invariant tensor ({H('טנזור אינווריאנטי')})?", r"Its components are the same in every rotated set of axes")
card(S, r"Are there invariant (nonzero) vectors?", r"No", r"Any nonzero vector's components change under some rotation. So physics laws have no \"vector constants\".")
def inv2d():
    for tt in [0.3, 1.1, 2.5]:
        Rn = np.array([[math.cos(tt), -math.sin(tt)], [math.sin(tt), math.cos(tt)]]); T = 1.3*np.eye(2) + 0.7*np.array([[0, 1], [-1, 0]])
        if not np.allclose(Rn.T @ T @ Rn, T): raise AssertionError()
    return True
card(S, r"Invariant rank-2 tensors in 2D?", r"\(a\,\delta_{ij} + b\,\epsilon_{ij}\)", r"With \(\epsilon_{12} = 1\), \(\epsilon_{21} = -1\).", check=inv2d)
card(S, r"Invariant tensors in 3D of rank 2 and rank 3?", r"\(\delta_{ij}\) and \(\epsilon_{ijk}\) (times constants)", r"Higher ranks only as products of these.")
card(S, r"Why is \(\vec A\times\vec B\) a vector?", r"\(\epsilon_{ijk}\) is an invariant rank-3 tensor, so \(\epsilon_{ijk}A_jB_k\) has one free index",
     check=lambda: (lambda Rn, A_, B_: np.allclose(np.cross(Rn.T @ A_, Rn.T @ B_), Rn.T @ np.cross(A_, B_)) or (_ for _ in ()).throw(AssertionError()))(np.array(Rz.subs(th, 0.6)*Ry.subs(th, -0.9), dtype=float), rv(), rv()))

# =====================================================================
# v2 targeted fix
def _find(s):
    idx = [i for i, c in enumerate(cards) if s in c['front']]
    assert len(idx) == 1, (s, len(idx))
    return idx[0]
def insert_after(anchor, build):
    n0 = len(cards); build(); new = cards[n0:]; del cards[n0:]
    i = _find(anchor); cards[i + 1:i + 1] = new
REMOVED = []
def _rm(s): REMOVED.append(cards.pop(_find(s)))

def _l02():
    card("L02 Functions and derivatives", r"A limit gives \(0/0\) because of a common factor like \((x - x_0)\): first thing to try?", r"Factor it out and cancel it",
         r"During the limit \(x \ne x_0\), so dividing by \((x - x_0)\) is allowed.", check=lambda: z(sp.limit((x**2 - 1)/(x - 1), x, 1) - 2))
insert_after("frac{x^2-1}{x-1}", _l02); _rm("frac{x^2-1}{x-1}"); _rm("dfrac{a}{x}\\right) = ")

def _l03():
    S = "L03 Taylor series"
    card(S, r"Expanding around \(x_0 \ne 0\): a shortcut?", r"Write it in terms of \(y = x - x_0\) and use a known series in \(y\)",
         r"Example: \(\sin x = \cos(x - \frac\pi2) = \cos y\), then the \(\cos\) series.", check=lambda: numeq(sp.sin(x), sp.cos(x - sp.pi/2), [x]))
insert_after("x_0 = \\frac{\\pi}{2}", _l03); _rm("x_0 = \\frac{\\pi}{2}"); _rm("sqrt{1+2x^2}}{x}\\) to second order")
def _l03b():
    def chk():
        for nn in range(1, 8):
            for xx in [0.3, 0.9, 1.7]:
                approx = sum((-1)**j*xx**(2*j + 1)/math.factorial(2*j + 1) for j in range((nn + 1)//2) if 2*j + 1 <= nn)
                if abs(math.sin(xx) - approx) > xx**(nn + 1)/math.factorial(nn + 1) + 1e-12: raise AssertionError((nn, xx))
        return True
    card("L03 Taylor series", r"Bounding the error of a truncated \(\sin\) or \(\cos\) series around 0?", r"\(|R_n| \le \dfrac{|x|^{n+1}}{(n+1)!}\)",
         r"Every derivative of \(\sin\) or \(\cos\) is at most 1 in size, so \(|f^{(n+1)}(\bar x)| \le 1\).", check=chk)
insert_after("Error bound for", _l03b); _rm("Error bound for")

def _l04():
    S = "L04 Integrals"
    card(S, r"Integrand with an odd power of \(\cos x\) (times any power of \(\sin x\)): which substitution?", r"\(u = \sin x\): keep one \(\cos x\) for \(du\), turn the rest into \(1 - u^2\)",
         r"\(du = \cos x\,dx\) and \(\cos^2x = 1 - \sin^2x\).", check=lambda: z(sp.diff(sp.sin(x)**3/3 - sp.sin(x)**5/5, x) - sp.sin(x)**2*sp.cos(x)**3))
insert_after("sin^2x\\cos^3x", _l04)
def _l04b():
    card("L04 Integrals", r"Completing the square: \(x^2 + bx = \;?\)", r"\(\left(x + \frac b2\right)^2 - \frac{b^2}{4}\)", r"Useful before integrals like \(\int\frac{dx}{x^2 + bx + c}\).",
         check=lambda: z((x + b/2)**2 - b**2/4 - (x**2 + b*x)))
insert_after("Completing the square in", _l04b)
for s in ["int x e^x\\,dx", "x^2\\sin x\\,dx", "sin^2x\\cos^3x", "int\\sqrt{1-x^2}\\,dx = ", "sin x + \\cos x + 1}", "dfrac{1}{x^2 + x}\\) as partial",
          "2x^2-4x-1", "int_1^{\\infty}", "Completing the square in"]:
    _rm(s)
_rm("Length of wire for the helix")
def _l06():
    card("L06 First-order ODEs", r"After solving a differential equation, how do you check the answer?", r"Substitute it back into the equation, and check the initial condition",
         r"Quick, and it catches algebra and sign errors.")
insert_after("Solve \\(\\dot x = 5x + t", _l06); _rm("Solve \\(\\dot x x^2"); _rm("Solve \\(\\dot x = 5x + t")
def _l08():
    card("L08 Multivariable functions", r"Taylor series of a function of a combination like \(xy\): shortcut?", r"Substitute \(t = xy\) into the known one-variable series",
         r"Example: \(e^{xy} = 1 + xy + \frac{(xy)^2}{2} + \dots\), no partial derivatives needed.",
         check=lambda: z(sp.series(sp.exp(t), t, 0, 3).removeO().subs(t, x*y) - (1 + x*y + x**2*y**2/2)))
insert_after("e^{xy}\\) around", _l08)
for s in ["f = x^2 - xy + y^3", "e^{xy}\\) around", "Tangent plane to the unit sphere", "Right triangle with legs"]: _rm(s)
def _l10():
    S = "L10 Vector fields"
    card(S, r"A field pointing straight away from the origin, like \(\vec r\): divergence or curl?", r"Divergence, no curl",
         r"It spreads out from a source but doesn't swirl: \(\vec\nabla\cdot\vec r = 3\), \(\vec\nabla\times\vec r = \vec 0\).",
         check=lambda: z(div([x, y, t]) - 3) and z(sum(c**2 for c in curl([x, y, t]))))
    card(S, r"A field circling the \(z\)-axis, like \((-y, x, 0)\): divergence or curl?", r"Curl, no divergence",
         r"It swirls but nothing spreads out: curl \(= 2\hat z\), divergence 0.",
         check=lambda: z(div([-y, x, 0])) and z(sum((c1 - c2)**2 for c1, c2 in zip(curl([-y, x, 0]), [0, 0, 2]))))
insert_after("frac12(x, y, 0)\\): divergence", _l10)
def _l10b():
    card("L10 Vector fields", r"Flux through a sphere of radius \(R\) when \(\vec F\cdot\hat n\) is the same everywhere on it?", r"\((\vec F\cdot\hat n)\times4\pi R^2\)",
         r"A constant integrand: multiply by the area.")
insert_after("Flux of \\(a\\vec r\\)", _l10b)
for s in ["frac12(x, y, 0)\\): divergence", "frac12(-y, x, 0)\\): divergence", "Vector potential of", "(2x, x+y, 0)", "(y+z,\\ x+z", "Flux of \\(a\\vec r\\)"]: _rm(s)

# =====================================================================
# Nov 12 audit: missing basic cards
def _audit_nov12():
    L1, L3, L4, L9 = "L01 Vectors", "L03 Taylor series", "L04 Integrals", "L09 Multiple integrals"
    rng = np.random.default_rng(4)
    card(L1, r"Adding two vectors in components?", r"\(\vec A + \vec B =\)<br>\((A_x + B_x,\ A_y + B_y,\ A_z + B_z)\)",
         r"Geometrically: put the tail of \(\vec B\) at the head of \(\vec A\) (the triangle rule).")
    card(L1, r"When are two vectors equal?", r"When all their components are equal: \(A_i = B_i\) for every \(i\)", r"One vector equation is three scalar equations.")
    def chk_angle():
        for _ in range(20):
            A, B = rng.normal(size=3), rng.normal(size=3)
            c = A @ B/(np.linalg.norm(A)*np.linalg.norm(B)); s = np.linalg.norm(np.cross(A, B))/(np.linalg.norm(A)*np.linalg.norm(B))
            assert abs(c**2 + s**2 - 1) < 1e-12
        return True
    card(L1, r"Angle \(\theta\) between two vectors?", r"\(\cos\theta = \dfrac{\vec A\cdot\vec B}{|\vec A|\,|\vec B|}\)", r"Compare the two forms of the dot product: \(|\vec A||\vec B|\cos\theta\) and \(A_iB_i\).", check=chk_angle)
    def chk_proj():
        for _ in range(20):
            A, B = rng.normal(size=3), rng.normal(size=3); Ah = A/np.linalg.norm(A)
            P = (Ah @ B)*Ah
            assert np.allclose(P, (A @ B)/(A @ A)*A) and abs((B - P) @ A) < 1e-12 and np.allclose(np.cross(P, A), 0)
        return True
    card(L1, r"Vector projection of \(\vec B\) onto \(\vec A\)?", r"\((\hat A\cdot\vec B)\,\hat A = \dfrac{\vec A\cdot\vec B}{|\vec A|^2}\,\vec A\)",
         r"It is the part of \(\vec B\) parallel to \(\vec A\). Subtracting it from \(\vec B\) leaves the perpendicular part.", check=chk_proj)
    card(L1, r"Orthonormal basis vectors: \(\hat e_i\cdot\hat e_j = \;?\)", r"\(\delta_{ij}\)", r"Each has length 1 and they are mutually perpendicular. That's why \(A_i = \hat e_i\cdot\vec A\).",
         check=lambda: bool(np.allclose(np.eye(3) @ np.eye(3).T, np.eye(3))))
    card(L3, r"In physics, what kind of quantity should the small parameter of a Taylor expansion be?", r"A dimensionless ratio, like \(x/L \ll 1\)",
         r"\"Small\" means nothing for a quantity with units: small compared to what?")
    def chk_sym():
        xs = sp.Symbol('x'); a_ = sp.Rational(3, 2)
        odd, even = xs**3*sp.cos(xs) + sp.sin(xs), xs**2 + sp.cos(xs)
        return sp.integrate(odd, (xs, -a_, a_)) == 0 and sp.simplify(sp.integrate(even, (xs, -a_, a_)) - 2*sp.integrate(even, (xs, 0, a_))) == 0
    card(L4, r"\(\displaystyle\int_{-a}^{a} f(x)\,dx\) for an odd \(f\)? For an even \(f\)?", r"Odd: \(0\). Even: \(2\displaystyle\int_0^a f(x)\,dx\)",
         r"The areas on the two sides of zero cancel (odd) or are equal (even).", check=chk_sym)
    def chk_avg():
        xs = sp.Symbol('x'); f = 3*xs**2 + 1; m = sp.integrate(f, (xs, 1, 4))/(4 - 1)
        return sp.integrate(f - m, (xs, 1, 4)) == 0
    card(L4, r"Average value of \(f\) on \([a, b]\)?", r"\(\dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,dx\)", r"The height of the rectangle on \([a, b]\) that has the same area.", check=chk_avg)
    def chk_lin():
        xs = sp.Symbol('x'); f, g = sp.sin(xs), xs**2
        return sp.simplify(sp.integrate(3*f - 2*g, (xs, 0, 2)) - (3*sp.integrate(f, (xs, 0, 2)) - 2*sp.integrate(g, (xs, 0, 2)))) == 0 and \
               sp.simplify(sp.integrate(f*g, (xs, 0, 2)) - sp.integrate(f, (xs, 0, 2))*sp.integrate(g, (xs, 0, 2))) != 0
    card(L4, r"Linearity of the integral?", r"\(\displaystyle\int(af + bg)\,dx\)<br>\(= a\displaystyle\int f\,dx + b\displaystyle\int g\,dx\)", r"Sums and constants pass through. There is no such rule for a product \(fg\).", check=chk_lin)
    card(L4, r"Units of \(\displaystyle\int f\,dx\)?", r"The units of \(f\) times the units of \(x\)", r"It is a sum of products \(f\,\Delta x\). Example: \(\int v\,dt\) is a length.")
    def chk_cm():
        # uniform half-disk of radius 1: y_cm = 4/(3 pi), from the integral in polar coordinates
        rr, ph = sp.symbols('r phi', positive=True)
        M = sp.integrate(rr, (rr, 0, 1), (ph, 0, sp.pi)); ycm = sp.integrate(rr*sp.sin(ph)*rr, (rr, 0, 1), (ph, 0, sp.pi))/M
        return sp.simplify(ycm - sp.Rational(4, 3)/sp.pi) == 0
    card(L9, r"Center of mass of a continuous body?", r"\(\vec R_{cm} = \dfrac{1}{M}\displaystyle\int\vec r\,dm\), with \(dm = \rho\,dV\)",
         r"It is the sum \(\frac1M\sum m_i\vec r_i\) with the pieces made infinitely small.", check=chk_cm)
_audit_nov12()
import why_add; why_add.apply(cards)   # final clarity audit (Nov 12): Why texts for cards that had none

# Nov 20 (i): gaps found against tutorials 1-5, the extra handouts, the exam formula sheet and the 2026 review
# problems; appended to the existing subdecks (see nov20_tutorials.py).
import nov20_tutorials; nov20_tutorials.add(card, H, z, close, numeq)

# Nov 22: method card (integral equation -> differentiate), from the rainy-day physics homework (see nov22_integral_eq.py).
import nov22_integral_eq; nov22_integral_eq.add(card, z)
