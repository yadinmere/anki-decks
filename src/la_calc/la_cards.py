# Linear Algebra 1 - core first-semester theory.
# Not repeated here (already in the Math Methods deck): AB != BA, (AB)^T, 2x2 det/inverse,
# cofactor inverse, "when does M^-1 exist", 3x3 det expansion, orthogonal matrices, transpose definition.
import itertools
import numpy as np
import sympy as sp
from helpers import make, H, ok, z, close, rnd, rmat, randinv
cards, card = make()
CS = " (check syllabus)"
R = lambda M: np.linalg.matrix_rank(M)
det = np.linalg.det
def many(f, k=40):
    for _ in range(k): f()
    return True

def chk_line_of_solutions():
    A = rmat(2, 3); u = rmat(3, 1).ravel(); v = u + np.linalg.svd(A)[2][-1]   # v - u in the null space
    return ok(np.allclose(A @ v, A @ u) and np.allclose(A @ (u + rnd.uniform(-5, 5)*(v - u)), A @ u))
def chk_dim_sum():
    U, W = rmat(5, 3, -1, 1), rmat(5, 3, -1, 1)
    # dim(U cap W) computed directly: solve U a = W c, intersection = {U a}
    N = sp.Matrix(np.hstack([U, -W]).astype(int)).nullspace()
    inter = R(np.array([[float(x) for x in (sp.Matrix(U.astype(int)) * n[:3, :])] for n in N]).T) if N else 0
    return ok(R(np.hstack([U, W])) == R(U) + R(W) - inter)
def chk_rank_inv():
    A, P, Q = rmat(4, 3, -1, 1), randinv(4), randinv(3)
    return ok(R(P @ A) == R(A) == R(A @ Q))

# =====================================================================
S = "01 Fields"
card(S, f"Field ({H('שדה')})?", r"A set with \(+\) and \(\cdot\) obeying the usual rules, where every nonzero element has a multiplicative inverse",
     r"Examples: \(\mathbb Q, \mathbb R, \mathbb C\).")
card(S, r"Is \(\mathbb Z\) a field?", r"No", r"\(2\) has no inverse in \(\mathbb Z\): \(\frac12 \notin \mathbb Z\).")
card(S, r"\(\mathbb Z_p\) (integers mod \(p\)): when is it a field?", r"Exactly when \(p\) is prime", r"If \(p = ab\) then \(a\cdot b = 0\) with \(a, b \ne 0\), so \(a\) has no inverse.",
     check=lambda: ok(all((all(any((a*b) % p == 1 for b in range(p)) for a in range(1, p))) == sp.isprime(p) for p in range(2, 30))))
card(S, r"In \(\mathbb Z_5\): \(3 + 4 = \;?\) and \(3\cdot4 = \;?\)", r"\(2\) and \(2\)", r"Compute normally, then take the remainder mod 5.", check=lambda: ok((3 + 4) % 5 == 2 and (3*4) % 5 == 2))
card(S, r"Inverse of \(2\) in \(\mathbb Z_5\)?", r"\(3\)", r"\(2\cdot3 = 6 = 1\) in \(\mathbb Z_5\).", check=lambda: ok((2*3) % 5 == 1))
card(S, r"In any field: \(a\cdot0 = \;?\)", r"\(0\)", r"\(a\cdot0 = a(0 + 0) = a\cdot0 + a\cdot0\); subtract \(a\cdot0\) from both sides.")
card(S, r"In a field, \(ab = 0\) ⇒ ?", r"\(a = 0\) or \(b = 0\)", r"If \(a \ne 0\), multiply by \(a^{-1}\): \(b = 0\).")

# =====================================================================
S = "02 Complex numbers" + CS
card(S, r"\(i^2 = \;?\)", r"\(-1\)")
card(S, r"Conjugate \(\bar z\) of \(z = a + bi\)?", r"\(a - bi\)")
card(S, r"\(z\bar z = \;?\)", r"\(|z|^2 = a^2 + b^2\)", r"Always a real number \(\ge 0\).", check=lambda: z(sp.expand((3 + 4*sp.I)*(3 - 4*sp.I)) - 25))
card(S, r"How to compute \(\frac{1}{a + bi}\)?", r"Multiply top and bottom by \(a - bi\): \(\dfrac{a - bi}{a^2 + b^2}\)", check=lambda: z(sp.simplify(1/(3 + 4*sp.I) - (3 - 4*sp.I)/25)))
card(S, r"Polar form of \(z\)?", r"\(z = r(\cos\theta + i\sin\theta) = re^{i\theta}\)", r"\(r = |z|\), \(\theta\) = angle from the positive real axis.")
card(S, r"Multiplying complex numbers in polar form?", r"Multiply the sizes, add the angles", check=lambda: close(2*np.exp(0.7j)*3*np.exp(1.1j), 6*np.exp(1.8j)))
card(S, f"De Moivre's formula ({H('נוסחת דה-מואבר')})?", r"\((\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta\)", check=lambda: close((np.cos(.4) + 1j*np.sin(.4))**7, np.cos(2.8) + 1j*np.sin(2.8)))
card(S, r"How many solutions does \(z^n = w\) have (\(w \ne 0\))?", r"Exactly \(n\)", r"They're equally spaced on a circle, \(\frac{2\pi}{n}\) apart.",
     check=lambda: ok(len(set(sp.solve(sp.Symbol('q')**5 - (1 + sp.I), sp.Symbol('q')))) == 5))
card(S, r"Fundamental theorem of algebra?", r"Every polynomial of degree \(n \ge 1\) has a root in \(\mathbb C\) (so \(n\) roots with multiplicity)")
card(S, r"Real polynomial with a root \(z\): what about \(\bar z\)?", r"\(\bar z\) is also a root", r"Non-real roots of real polynomials come in conjugate pairs.",
     check=lambda: ok(all(abs(np.polyval([1, -2, 3, 5], np.conj(r))) < 1e-9 for r in np.roots([1, -2, 3, 5]))))

# =====================================================================
S = "03 Linear systems"
card(S, f"Elementary row operations ({H('פעולות שורה אלמנטריות')})?", r"Swap two rows; multiply a row by a nonzero scalar; add a multiple of one row to another")
card(S, r"Do row operations change the solution set of a system?", r"No", r"Every row operation can be undone by another row operation.")
card(S, f"Row echelon form ({H('מטריצה מדורגת')})?", r"Zero rows at the bottom; each leading entry is to the right of the one above it")
card(S, f"Leading entry / pivot ({H('איבר פותח')})?", r"The first nonzero entry in a row")
card(S, r"Reduced row echelon form (canonical form)?", r"Echelon form, every pivot is 1, and each pivot is the only nonzero entry in its column", r"It's unique for each matrix; the plain echelon form is not.")
card(S, f"Free variable ({H('משתנה חופשי')})?", r"A variable whose column has no pivot", r"It can take any value; the pivot variables are then expressed through it.")
card(S, r"When does a system have no solution?", r"When the echelon form has a row \((0 \cdots 0 \mid b)\) with \(b \ne 0\)", r"That row says \(0 = b\).")
card(S, r"A system with solutions: how many?", r"Exactly one if there are no free variables; infinitely many otherwise (over \(\mathbb R\) or \(\mathbb C\))")
card(S, r"How many solutions can a linear system have over \(\mathbb R\)?", r"0, 1, or infinitely many", r"Never exactly 2: if \(u \ne v\) are solutions, so is every \(u + t(v - u)\).", mistake=True,
     check=lambda: many(chk_line_of_solutions))

card(S, f"Homogeneous system ({H('מערכת הומוגנית')}) \\(Ax = 0\\): can it have no solution?", r"No, \(x = 0\) is always a solution")
card(S, r"Homogeneous system with more unknowns than equations?", r"It has a nonzero solution", r"At most one pivot per row, so some column has no pivot: a free variable.",
     check=lambda: many(lambda: ok(3 - R(rmat(2, 3)) >= 1)))
card(S, r"All solutions of \(Ax = b\) in terms of one solution \(x_p\)?", r"\(x = x_p + x_h\), where \(x_h\) runs over all solutions of \(Ax = 0\)", r"The difference of two solutions of \(Ax = b\) solves \(Ax = 0\).")
card(S, r"Do column swaps count as row operations?", r"No; swapping columns renames the unknowns", mistake=True)

# =====================================================================
S = "04 Matrices"
card(S, r"Size of \(AB\) when \(A\) is \(m\times n\) and \(B\) is \(n\times p\)?", r"\(m\times p\)", r"The inner sizes must match.")
card(S, r"\(AB = 0\) ⇒ \(A = 0\) or \(B = 0\)?", r"No", r"Example: \(A = B = \begin{pmatrix}0&1\\0&0\end{pmatrix}\) gives \(AB = 0\).", mistake=True,
     check=lambda: ok(np.allclose(np.array([[0, 1], [0, 0]]) @ np.array([[0, 1], [0, 0]]), 0)))
card(S, r"\(AB = AC\) ⇒ \(B = C\)?", r"Only if \(A\) is invertible", r"Otherwise \(A(B - C) = 0\) doesn't force \(B - C = 0\).", mistake=True)
card(S, r"\((A + B)^2 = \;?\)", r"\(A^2 + AB + BA + B^2\)", r"Not \(A^2 + 2AB + B^2\) unless \(AB = BA\).", mistake=True,
     check=lambda: many(lambda: (lambda A, B: ok(np.allclose((A + B) @ (A + B), A@A + A@B + B@A + B@B)))(rmat(3), rmat(3))))
card(S, r"\((AB)^{-1} = \;?\)", r"\(B^{-1}A^{-1}\)", r"Reverse order: to undo \(B\) then \(A\), first undo \(A\).",
     check=lambda: many(lambda: (lambda A, B: ok(np.allclose(np.linalg.inv(A @ B), np.linalg.inv(B) @ np.linalg.inv(A))))(randinv(3), randinv(3))))
card(S, r"\((A^T)^{-1} = \;?\)", r"\((A^{-1})^T\)", check=lambda: many(lambda: (lambda A: ok(np.allclose(np.linalg.inv(A.T), np.linalg.inv(A).T)))(randinv(3))))
card(S, r"Square matrices: \(AB = I\) ⇒ \(BA = \;?\)", r"\(I\) as well", r"So for square matrices, a one-sided inverse is already the inverse.")
card(S, r"Finding \(A^{-1}\) by row reduction?", r"Row reduce \((A \mid I)\) to \((I \mid A^{-1})\)", r"If you can't reach \(I\) on the left, \(A\) isn't invertible.",
     check=lambda: (lambda A: ok(sp.Matrix(A).row_join(sp.eye(3)).rref()[0][:, 3:] == sp.Matrix(A).inv()))(sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]])))
card(S, f"Elementary matrix ({H('מטריצה אלמנטרית')})?", r"The result of one row operation on \(I\)", r"Multiplying \(EA\) does that same row operation on \(A\).",
     check=lambda: (lambda A, E: ok(np.allclose(E @ A, A + np.outer([0, 0, 1], 5*A[0]))))(rmat(3), np.eye(3) + 5*np.outer([0, 0, 1], [1, 0, 0])))
card(S, r"Invertible square \(A\): equivalent conditions (a few)?", r"\(Ax = 0\) only for \(x = 0\); \(A\) row reduces to \(I\); rank \(= n\); \(\det A \ne 0\)")
card(S, f"Symmetric ({H('סימטרית')}) / antisymmetric matrix?", r"\(A^T = A\) / \(A^T = -A\)")
card(S, r"Diagonal of an antisymmetric matrix?", r"All zeros", r"\(a_{ii} = -a_{ii}\) gives \(a_{ii} = 0\) (when \(1 + 1 \ne 0\)).")
card(S, r"Any square matrix as symmetric + antisymmetric?", r"\(A = \frac{A + A^T}{2} + \frac{A - A^T}{2}\)",
     check=lambda: (lambda A: ok(np.allclose((A + A.T)/2, ((A + A.T)/2).T) and np.allclose((A - A.T)/2, -((A - A.T)/2).T)))(rmat(4)))
card(S, f"Trace ({H('עקבה')})?", r"Sum of the diagonal entries")
card(S, r"\(\operatorname{tr}(AB) = \;?\)", r"\(\operatorname{tr}(BA)\)", r"Even though \(AB \ne BA\) in general.",
     check=lambda: many(lambda: (lambda A, B: ok(close(np.trace(A @ B), np.trace(B @ A))))(rmat(3, 4), rmat(4, 3))))

# =====================================================================
S = "05 Determinants"
card(S, r"Swapping two rows: effect on \(\det\)?", r"Multiplies it by \(-1\)", check=lambda: (lambda A: ok(close(det(A[[1, 0, 2]]), -det(A))))(rmat(3)))
card(S, r"Multiplying one row by \(c\): effect on \(\det\)?", r"Multiplies it by \(c\)", check=lambda: (lambda A: ok(close(det(np.vstack([3*A[0], A[1:]])), 3*det(A))))(rmat(3)))
card(S, r"Adding a multiple of one row to another: effect on \(\det\)?", r"None", check=lambda: (lambda A: ok(close(det(np.vstack([A[0], A[1] + 7*A[0], A[2]])), det(A))))(rmat(3)))
card(S, r"\(\det(cA)\) for an \(n\times n\) matrix?", r"\(c^n\det A\)", r"Each of the \(n\) rows gets multiplied by \(c\).", mistake=True,
     check=lambda: many(lambda: (lambda A: ok(close(det(2*A), 2**4*det(A))))(rmat(4))))
card(S, r"\(\det(AB) = \;?\)", r"\(\det A\cdot\det B\)", check=lambda: many(lambda: (lambda A, B: ok(close(det(A @ B), det(A)*det(B))))(rmat(3), rmat(3))))
card(S, r"\(\det(A + B) = \det A + \det B\)?", r"No, not in general", r"Example: \(\det(I + I) = 2^n\), not \(2\) (for \(n \ge 2\)).", mistake=True, check=lambda: ok(close(det(2*np.eye(3)), 8)))
card(S, r"\(\det(A^T)\)? \(\det(A^{-1})\)?", r"\(\det A\); \(\dfrac{1}{\det A}\)",
     check=lambda: (lambda A: ok(close(det(A.T), det(A)) and close(det(np.linalg.inv(A)), 1/det(A))))(randinv(4)))
card(S, r"Determinant of a triangular matrix?", r"The product of the diagonal entries", check=lambda: (lambda A: ok(close(det(np.triu(A)), np.prod(np.diag(A)))))(rmat(4)))
card(S, r"Matrix with a zero row or two equal rows: \(\det\)?", r"\(0\)", r"Equal rows: swapping them changes nothing but flips the sign, so \(\det = -\det\).")
card(S, r"Practical way to compute a large determinant?", r"Row reduce to triangular form, tracking swaps and scalings, then multiply the diagonal")
card(S, f"Cofactor expansion ({H('פיתוח לפי שורה')}): which rows/columns?", r"Any row or any column, with signs \((-1)^{i+j}\)", r"Pick the row or column with the most zeros.")
card(S, f"Cramer's rule ({H('כלל קרמר')})?", r"\(x_i = \dfrac{\det A_i}{\det A}\), where \(A_i\) = \(A\) with column \(i\) replaced by \(b\)", r"Only for square \(A\) with \(\det A \ne 0\).",
     check=lambda: (lambda A, b: ok(np.allclose([det(np.column_stack([b if j == i else A[:, j] for j in range(3)]))/det(A) for i in range(3)], np.linalg.solve(A, b))))(randinv(3), rmat(3, 1).ravel()))
card(S, r"Adjugate formula?", r"\(A\cdot\operatorname{adj}(A) = \det(A)\,I\)", r"So \(A^{-1} = \frac{1}{\det A}\operatorname{adj}A\) when \(\det A \ne 0\).",
     check=lambda: (lambda M: ok(M*M.adjugate() == M.det()*sp.eye(3)))(sp.Matrix([[1, 2, 0], [3, -1, 4], [2, 2, 5]])))

# =====================================================================
S = "06 Vector spaces and subspaces"
card(S, f"Vector space ({H('מרחב וקטורי')}) over a field \\(F\\)?", r"A set with addition and scalar multiplication obeying the 8 axioms", r"Examples: \(F^n\), matrices, polynomials, functions.")
card(S, f"Subspace ({H('תת-מרחב')}) test?", r"Nonempty (contains \(0\)) and closed under addition and scalar multiplication")
card(S, r"Fastest way to show a set is NOT a subspace?", r"Show \(0\) isn't in it, or find a failure of closure", r"Example: the line \(y = x + 1\) doesn't contain \((0,0)\).")
card(S, r"Is the solution set of \(Ax = b\) a subspace?", r"Only when \(b = 0\)", r"If \(b \ne 0\), \(x = 0\) isn't a solution.", mistake=True)
card(S, r"Is the union \(U\cup W\) of subspaces a subspace?", r"Usually not: only if one contains the other", r"Example: the \(x\)-axis ∪ the \(y\)-axis doesn't contain \((1,0) + (0,1)\).", mistake=True)
card(S, r"Is the intersection \(U\cap W\) of subspaces a subspace?", r"Yes, always")
card(S, r"Sum of subspaces \(U + W\)?", r"\(\{u + w : u \in U,\ w \in W\}\)", r"It's the smallest subspace containing both.")
card(S, f"Direct sum ({H('סכום ישר')}) \\(U\\oplus W\\)?", r"\(U + W\) with \(U\cap W = \{0\}\)", r"Then each vector splits as \(u + w\) in exactly one way.")
card(S, r"Subspaces of \(\mathbb R^3\)?", r"\(\{0\}\), lines through 0, planes through 0, and \(\mathbb R^3\)")

# =====================================================================
S = "07 Span, independence, basis, dimension"
card(S, f"Linear combination ({H('צירוף ליניארי')})?", r"\(a_1v_1 + \dots + a_kv_k\) with scalars \(a_i\)")
card(S, f"Span ({H('פרישה')}) of \\(v_1, \\dots, v_k\\)?", r"The set of all linear combinations of them", r"It's always a subspace.")
card(S, f"Linearly independent ({H('בלתי תלויים ליניארית')})?", r"\(a_1v_1 + \dots + a_kv_k = 0\) only when all \(a_i = 0\)")
card(S, r"Linearly dependent means?", r"One of the vectors is a linear combination of the others (for 2 or more vectors)")
card(S, r"Any set containing the zero vector?", r"Is linearly dependent", r"\(1\cdot0 = 0\) is a nontrivial combination.")
card(S, r"Checking independence of vectors in \(F^n\) in practice?", r"Put them as columns, row reduce: independent iff every column has a pivot",
     check=lambda: many(lambda: (lambda A: ok((R(A) == 3) == (abs(det(A.T @ A)) > 1e-9)))(rmat(4, 3, -1, 1))))
card(S, r"Pairwise independent ⇒ independent?", r"No", r"Example: \((1,0), (0,1), (1,1)\): no two are parallel, but together they're dependent.", mistake=True,
     check=lambda: ok(R(np.array([[1, 0], [0, 1], [1, 1]])) == 2))
card(S, f"Basis ({H('בסיס')})?", r"A linearly independent spanning set")
card(S, f"Dimension ({H('מימד')})?", r"The number of vectors in any basis", r"All bases of the same space have the same size.")
card(S, r"\(\dim F^n\), \(\dim M_{m\times n}(F)\), \(\dim\mathbb R_n[x]\)?", r"\(n\), \(mn\), \(n + 1\)", r"\(\mathbb R_n[x]\) = polynomials of degree \(\le n\); basis \(1, x, \dots, x^n\).", mistake=True)
card(S, r"In a space of dimension \(n\): more than \(n\) vectors?", r"Are linearly dependent")
card(S, r"In a space of dimension \(n\): fewer than \(n\) vectors?", r"Can't span the space")
card(S, r"Exactly \(n\) vectors in a space of dimension \(n\)?", r"Independent ⇔ spanning ⇔ basis", r"So you only need to check one of the two conditions.")
card(S, r"Can every independent set be extended to a basis?", r"Yes (in a finite-dimensional space)")
card(S, r"Subspace \(U \subseteq V\) with \(\dim U = \dim V\)?", r"\(U = V\) (finite dimension)")
card(S, f"Dimension of a sum ({H('משפט המימדים לסכום')})?", r"\(\dim(U + W) =\)<br>\(\dim U + \dim W - \dim(U\cap W)\)", r"Like counting a union: subtract what was counted twice.",
     check=lambda: many(chk_dim_sum, k=15))

card(S, f"Coordinates ({H('וקטור קואורדינטות')}) \\([v]_B\\)?", r"The coefficients that write \(v\) in the basis \(B\)", r"They're unique because \(B\) is independent.")

# =====================================================================
S = "08 Rank"
card(S, f"Rank ({H('דרגה')}) of a matrix?", r"The number of pivots in its echelon form", r"= dimension of the column space = dimension of the row space.")
card(S, r"Row rank vs column rank?", r"Always equal", check=lambda: many(lambda: (lambda A: ok(R(A) == R(A.T)))(rmat(4, 6, -1, 1))))
card(S, r"Do row operations change the row space? The column space?", r"Row space: no. Column space: yes (but its dimension stays)", mistake=True)
card(S, r"Basis for the column space of \(A\)?", r"The columns of the ORIGINAL \(A\) in the pivot positions", r"Not the columns of the echelon form.", mistake=True,
     check=lambda: (lambda M: ok(sp.Matrix.hstack(*[M[:, j] for j in M.rref()[1]]).rank() == M.rank()))(sp.Matrix([[1, 2, 1, 0], [2, 4, 0, 2], [3, 6, 1, 2]])))
card(S, r"Basis for the row space of \(A\)?", r"The nonzero rows of the echelon form")
card(S, r"Rank of an \(m\times n\) matrix is at most?", r"\(\min(m, n)\)")
card(S, r"Solutions of \(Ax = 0\) (\(n\) unknowns): dimension of the solution space?", r"\(n - \operatorname{rank}A\)", r"One free variable per column without a pivot.",
     check=lambda: many(lambda: (lambda A: ok(len(sp.Matrix(A.astype(int)).nullspace()) == 5 - R(A)))(rmat(3, 5, -1, 1)), k=20))
card(S, r"When does \(Ax = b\) have a solution (in terms of rank)?", r"When \(\operatorname{rank}A = \operatorname{rank}(A\mid b)\)", r"Equivalently: \(b\) is in the column space of \(A\).")
card(S, r"\(\operatorname{rank}(AB)\) compared to \(\operatorname{rank}A\) and \(\operatorname{rank}B\)?", r"\(\le \min(\operatorname{rank}A, \operatorname{rank}B)\)",
     check=lambda: many(lambda: (lambda A, B: ok(R(A @ B) <= min(R(A), R(B))))(rmat(4, 3, -1, 1), rmat(3, 4, -1, 1))))
card(S, r"Multiplying by an invertible matrix: effect on rank?", r"None", check=lambda: many(chk_rank_inv))


# =====================================================================
S = "09 Linear transformations"
card(S, f"Linear transformation ({H('העתקה ליניארית')})?", r"\(T(u + v) = T(u) + T(v)\) and \(T(cv) = cT(v)\)")
card(S, r"\(T(0) = \;?\) for a linear \(T\)", r"\(0\)", r"\(T(0) = T(0\cdot0) = 0\cdot T(0) = 0\). So if \(T(0) \ne 0\), \(T\) isn't linear.", mistake=True)
card(S, r"Is \(T(x) = x + 1\) on \(\mathbb R\) linear?", r"No", r"\(T(0) = 1 \ne 0\). (Its graph is a line, but \"linear map\" means more.)", mistake=True)
card(S, r"A linear map is determined by?", r"Its values on a basis", r"Any choice of images for the basis vectors gives exactly one linear map.")
card(S, f"Kernel ({H('גרעין')})?", r"\(\ker T = \{v : T(v) = 0\}\)", r"Always a subspace of the domain.")
card(S, f"Image ({H('תמונה')})?", r"\(\operatorname{Im}T = \{T(v)\}\)", r"Always a subspace of the codomain; for a matrix it's the column space.")
card(S, f"Rank–nullity theorem ({H('משפט המימדים')})?", r"\(\dim V = \dim\ker T + \dim\operatorname{Im}T\)", r"\(V\) = the domain. What's lost to the kernel is missing from the image.",
     check=lambda: many(lambda: (lambda A: ok(len(sp.Matrix(A.astype(int)).nullspace()) + R(A) == 6))(rmat(4, 6, -1, 1)), k=20))
card(S, r"\(T\) injective in terms of the kernel?", r"\(\ker T = \{0\}\)", r"\(T(u) = T(v) \Leftrightarrow T(u - v) = 0\).")
card(S, r"\(T: V \to W\) with \(\dim V = \dim W\) (finite): injective vs surjective?", r"Injective ⇔ surjective ⇔ bijective", r"From rank–nullity.")
card(S, r"\(T: V \to W\) with \(\dim V \gt \dim W\): can \(T\) be injective?", r"No", r"\(\dim\ker T \ge \dim V - \dim W \gt 0\).")
card(S, f"Isomorphism ({H('איזומורפיזם')})?", r"A bijective linear map", r"Finite-dimensional spaces over \(F\) are isomorphic iff they have the same dimension.")
card(S, f"Representing matrix ({H('מטריצה מייצגת')}) \\([T]_B^C\\): column \\(j\\)?", r"\([T(b_j)]_C\): the coordinates of \(T\) of the \(j\)-th basis vector", r"Then \([T]_B^C[v]_B = [T(v)]_C\).")
card(S, r"Matrix of a composition \(S\circ T\)?", r"\([S][T]\) (product in this order)", r"\(T\) acts first, so its matrix is on the right.",
     check=lambda: (lambda A, B, v: ok(np.allclose(A @ (B @ v), (A @ B) @ v)))(rmat(3), rmat(3), rmat(3, 1)))
card(S, f"Change-of-basis (transition) matrix ({H('מטריצת מעבר')}) from \\(B\\) to \\(C\\)?", r"The matrix whose columns are \([b_j]_C\)", r"It turns \(B\)-coordinates into \(C\)-coordinates. Courses name the direction differently, so check yours.")
card(S, r"Matrix of \(T\) in a new basis: the formula?", r"\([T]_C = P^{-1}[T]_BP\), where \(P\) = transition matrix from \(C\) to \(B\)", r"\(P\) turns \(C\)-coordinates into \(B\)-coordinates; then \(T\); then back.",
     check=lambda: (lambda A, P, c: ok(np.allclose(np.linalg.inv(P) @ A @ P @ c, np.linalg.inv(P) @ (A @ (P @ c)))))(rmat(3), randinv(3), rmat(3, 1)))
card(S, f"Similar matrices ({H('מטריצות דומות')})?", r"\(B = P^{-1}AP\) for some invertible \(P\)", r"Same linear map, different basis. They share det, trace, rank and eigenvalues.",
     check=lambda: (lambda A, P: (lambda B: ok(close(det(B), det(A)) and close(np.trace(B), np.trace(A)) and R(B) == R(A) and np.allclose(np.sort_complex(np.linalg.eigvals(B)), np.sort_complex(np.linalg.eigvals(A)), atol=1e-6)))(np.linalg.inv(P) @ A @ P))(rmat(3), randinv(3)))

# =====================================================================
S = "10 Eigenvalues and diagonalization" + CS
card(S, f"Eigenvector ({H('וקטור עצמי')}) and eigenvalue ({H('ערך עצמי')})?", r"\(Av = \lambda v\) with \(v \ne 0\)", r"\(A\) keeps \(v\) on its own line (only stretches or flips it). The zero vector never counts.")
card(S, f"Characteristic polynomial ({H('פולינום אופייני')})?", r"\(p(\lambda) = \det(\lambda I - A)\)", r"Its roots are exactly the eigenvalues.")
card(S, r"\(\lambda\) is an eigenvalue of \(A\) iff?", r"\(\det(A - \lambda I) = 0\)", r"There's a nonzero \(v\) with \((A - \lambda I)v = 0\) iff \(A - \lambda I\) isn't invertible.")
card(S, r"\(0\) is an eigenvalue of \(A\) iff?", r"\(A\) is not invertible", check=lambda: ok(close(min(abs(np.linalg.eigvals(np.array([[1., 2], [2, 4]])))), 0)))
card(S, r"Eigenspace of \(\lambda\)?", r"\(\ker(A - \lambda I)\)", r"All eigenvectors of \(\lambda\), plus the zero vector.")
card(S, r"Sum and product of the eigenvalues (with multiplicity, over \(\mathbb C\))?", r"Sum \(= \operatorname{tr}A\); product \(= \det A\)",
     check=lambda: many(lambda: (lambda A: ok(close(sum(np.linalg.eigvals(A)), np.trace(A)) and close(np.prod(np.linalg.eigvals(A)), det(A))))(rmat(4))))
card(S, r"Eigenvalues of a triangular matrix?", r"The diagonal entries", check=lambda: (lambda A: ok(np.allclose(np.sort(np.linalg.eigvals(np.triu(A)).real), np.sort(np.diag(A)))))(rmat(4)))
card(S, r"Do row operations preserve eigenvalues?", r"No", r"Eigenvalues come from \(\det(A - \lambda I)\); row reducing \(A\) changes it.", mistake=True)
card(S, r"Eigenvalues of \(A^k\) and \(A^{-1}\)?", r"\(\lambda^k\) and \(\frac1\lambda\) (same eigenvector)", r"\(A^2v = A(\lambda v) = \lambda^2v\).",
     check=lambda: (lambda A: ok(np.allclose(np.sort_complex(np.linalg.eigvals(np.linalg.matrix_power(A, 3))), np.sort_complex(np.linalg.eigvals(A)**3), atol=1e-6)))(np.array([[2., 1, 0], [1, 3, 1], [0, 1, 4]])))
card(S, f"Diagonalizable ({H('לכסין')})?", r"\(P^{-1}AP = D\) diagonal for some invertible \(P\)", r"The columns of \(P\) are eigenvectors; \(D\) holds the eigenvalues in the same order.",
     check=lambda: (lambda A: (lambda w, P: ok(np.allclose(np.linalg.inv(P) @ A @ P, np.diag(w))))(*np.linalg.eig(A)))(np.array([[2., 1], [1, 2]])))
card(S, r"\(n\times n\) matrix diagonalizable iff?", r"It has \(n\) linearly independent eigenvectors")
card(S, r"Eigenvectors of different eigenvalues?", r"Are linearly independent")
card(S, r"\(n\) different eigenvalues ⇒ ?", r"Diagonalizable", r"The converse is false: \(I\) is diagonal but has only one eigenvalue.", mistake=True)
card(S, f"Algebraic vs geometric multiplicity ({H('ריבוי אלגברי / גיאומטרי')})?", r"Algebraic: multiplicity as a root of \(p(\lambda)\). Geometric: \(\dim\) of the eigenspace")
card(S, r"Geometric multiplicity compared to algebraic?", r"\(1 \le\) geometric \(\le\) algebraic")
card(S, r"Diagonalizability test with multiplicities?", r"\(p(\lambda)\) splits into linear factors, and geometric \(=\) algebraic for every eigenvalue")
card(S, r"\(\begin{pmatrix}1&1\\0&1\end{pmatrix}\): diagonalizable?", r"No", r"Eigenvalue 1 has algebraic multiplicity 2 but only a 1-dimensional eigenspace.", mistake=True,
     check=lambda: ok(not sp.Matrix([[1, 1], [0, 1]]).is_diagonalizable() and len(sp.Matrix([[1, 1], [0, 1]]).eigenvects()[0][2]) == 1))
card(S, r"\(A = PDP^{-1}\) ⇒ \(A^k = \;?\)", r"\(PD^kP^{-1}\)", r"The inner \(P^{-1}P\) pairs cancel; \(D^k\) just raises each diagonal entry to the power \(k\).",
     check=lambda: (lambda A: (lambda w, P: ok(np.allclose(P @ np.diag(w**5) @ np.linalg.inv(P), np.linalg.matrix_power(A, 5))))(*np.linalg.eig(A)))(np.array([[2., 1], [1, 2]])))
card(S, r"Real rotation by \(90°\) in \(\mathbb R^2\): real eigenvalues?", r"None", r"No direction stays on its own line; over \(\mathbb C\) the eigenvalues are \(\pm i\).",
     check=lambda: ok(np.allclose(sorted(np.linalg.eigvals(np.array([[0., -1], [1, 0]])), key=lambda q: q.imag), [-1j, 1j])))
card(S, f"Cayley–Hamilton theorem ({H('משפט קיילי-המילטון')})?", r"\(p(A) = 0\): every matrix satisfies its own characteristic polynomial",
     check=lambda: (lambda M: ok(sum((c*M**(len(M.charpoly().all_coeffs()) - 1 - k) for k, c in enumerate(M.charpoly().all_coeffs())), sp.zeros(3)) == sp.zeros(3)))(sp.Matrix([[1, 2, 0], [3, -1, 4], [2, 2, 5]])))

# ---- Hebrew version (Nov 12): all text in Hebrew, math taken from the verified English cards ----
# ---- Nov 12 audit: missing basic cards, written directly in Hebrew (see la_new.py) ----
def hcard(sub, en_front, f, b, w="", check=None, mistake=False):
    card(sub, en_front, "", "", check=check, mistake=mistake); cards[-1]['he'] = (f, b, w)
import la_new; la_new.add(hcard)
# ---- Nov 20: checked against the official BGU syllabus and Shachar Ovadia's summary (see la_book.py) ----
import la_book; la_book.add(hcard)
# ---- Nov 20 (i): checked against this year's course material (syllabus 2026/27, notation sheet, slides, tutorials; see la_nov20.py) ----
import la_nov20; la_nov20.add(hcard)
# Eigenvalues/diagonalization are NOT in the official syllabus of 201.1.9511 (Linear Algebra for EE 1);
# cards can't be removed, so they get the tag not_in_course (suspend in Anki: Browse > tag:not_in_course).
_n = 0
for _c in cards:
    if _c['sub'].startswith("10 Eigenvalues"):
        _c['extra_tags'] = ["not_in_course"]; _n += 1
assert _n == 21, _n

from he_hook import hebrew
hebrew(cards, "he_la")
