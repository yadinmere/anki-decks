# Linear Algebra 1: cards added on 20 Nov 2026 (i) after checking the deck against THIS YEAR's course material:
# the 2026/27 syllabus (2121-9511), the course's definitions-and-notation sheet, the lecture slides (units 1-3,
# Prof. Mozyczuk), Lior's handwritten lecture summaries 1-5, the unit 1-2 handouts and tutorials 1-4 (Gal Ben Ayun).
# Written directly in Hebrew, with the course's own terms and notation. The first string after the subdeck is an
# English front, used ONLY for the note ID. Appended at the end, existing subdecks only.
import cmath, math, random, itertools
import numpy as np
import sympy as sp
from helpers import ok

S01 = "01 Fields"
C02 = "02 Complex numbers (check syllabus)"
S03 = "03 Linear systems"
S04 = "04 Matrices"
S05 = "05 Determinants"
S06 = "06 Vector spaces and subspaces"
S07 = "07 Span, independence, basis, dimension"
S08 = "08 Rank"
S09 = "09 Linear transformations"

rnd = random.Random(20)
def rc(): return complex(rnd.uniform(-3, 3), rnd.uniform(-3, 3))
def rm(n, m=None): return np.array([[rnd.randint(-3, 3) for _ in range(m or n)] for _ in range(n)], dtype=float)
def cis(t): return complex(math.cos(t), math.sin(t))

def _zp_solutions(A, b, p):
    n = len(A[0])
    return [x for x in itertools.product(range(p), repeat=n) if all(sum(a*xi for a, xi in zip(row, x)) % p == bi % p for row, bi in zip(A, b))]

def add(H):
    # ---------------- 01 Fields (slides unit 1, fields handout) ----------------
    H(S01, "Field axioms in the course: how many and which groups?", 'אקסיומות השדה בקורס: כמה, ובאילו קבוצות?',
      r'\(11\): חמש לחיבור \(A1\text{-}A5\), חמש לכפל \(M1\text{-}M5\), וחוק הפילוג \(D\)',
      r'בכל קבוצה: סגירות, קיבוץ, חילוף, איבר אדיש, ואיבר נגדי או הפוך. ב-\(M4\) נדרש \(1 \neq 0\), וב-\(M5\) הופכי יש רק לאיברים ששונים מאפס.')
    def chk_cancel():
        for p in (2, 3, 5, 7):
            for a, b, c in itertools.product(range(p), repeat=3):
                if (a + c) % p == (b + c) % p: ok(a == b)
                if c != 0 and (a*c) % p == (b*c) % p: ok(a == b)
        return True
    H(S01, "Cancellation laws in a field?", 'חוקי הצמצום בשדה?',
      r'\(a + c = b + c\) גורר \(a = b\)<br>\(ac = bc\) עם \(c \neq 0\) גורר \(a = b\)',
      r'מוסיפים \(-c\) לשני האגפים, או כופלים בהופכי \(c^{-1}\). בלי התנאי \(c \neq 0\) זה לא נכון: \(a\cdot0 = b\cdot0\) לכל \(a, b\).',
      check=chk_cancel)
    def chk_signs():
        for p in (3, 5, 7):
            for a, b in itertools.product(range(p), repeat=2):
                ok(((-a)*b) % p == (-(a*b)) % p and ((-a)*(-b)) % p == (a*b) % p)
        return True
    H(S01, "(-a)b and (-a)(-b) in any field?", r'\((-a)b\) ו-\((-a)(-b)\) בכל שדה?', r'\((-a)b = -(ab)\) וגם \((-a)(-b) = ab\)',
      r'\(ab + (-a)b = (a + (-a))b\)<br>\(= 0\cdot b = 0\), ולכן \((-a)b\) הוא הנגדי של \(ab\).', check=chk_signs)
    def chk_x2():
        for p in (3, 5, 7, 11):
            ok(sorted(x for x in range(p) if (x*x) % p == 1) == [1, p - 1])
        return ok([x for x in range(2) if (x*x) % 2 == 1] == [1])
    H(S01, "Solutions of x^2 = 1 in a field?", r'הפתרונות של \(x^2 = 1\) בשדה?', r'\(x = 1\) ו-\(x = -1\), ואין אחרים',
      r'\(x^2 - 1 = (x - 1)(x + 1) = 0\), ובשדה מכפלה מתאפסת רק כשאחד הגורמים אפס. ב-\(\mathbb Z_2\) שני הפתרונות הם אותו איבר, כי שם \(1 = -1\).',
      check=chk_x2)
    def chk_char():
        for p in (2, 3, 5, 7, 13):
            s, n = 0, 0
            while True:
                s = (s + 1) % p; n += 1
                if s == 0: break
            ok(n == p)
        return True
    H(S01, "In a finite field, is some sum 1 + 1 + ... + 1 equal to 0?", r'בשדה סופי: האם יש סכום \(1 + 1 + \dots + 1\) ששווה ל-\(0\)?',
      r'כן', r'השדה סופי, ולכן שניים מהסכומים \(1, 1 + 1, \dots\) שווים. מחסרים אותם ומקבלים סכום של אחדות ששווה ל-\(0\) (ב-\(\mathbb Z_p\) צריך \(p\) אחדות).',
      check=chk_char)

    # ---------------- 02 Complex numbers (slides unit 1, tutorials 1-2) ----------------
    def chk_cis():
        for _ in range(20):
            x, y = rnd.uniform(-4, 4), rnd.uniform(-4, 4)
            ok(abs(cis(x)*cis(y) - cis(x + y)) < 1e-12 and abs(cis(x)/cis(y) - cis(x - y)) < 1e-12)
        return True
    H(C02, "cis(theta)?", r'\(\operatorname{cis}\theta\)?', r'\(\operatorname{cis}\theta = \cos\theta + i\sin\theta\), ולכן \(z = |z|\operatorname{cis}\theta\)',
      r'זה הסימון של הקורס להצגה הטריגונומטרית (הקוטבית). \(\operatorname{cis}x\cdot\operatorname{cis}y = \operatorname{cis}(x + y)\) ו-\(\dfrac{\operatorname{cis}x}{\operatorname{cis}y} = \operatorname{cis}(x - y)\).',
      check=chk_cis)
    H(C02, "Arg(z): which range of angles?", r'\(\operatorname{Arg}(z)\): באיזה תחום בוחרים את הזווית?',
      r'בהרצאה \((-\pi, \pi]\); בתרגול \([0, 2\pi)\)',
      r'שתי הבחירות שונות זו מזו בכפולה של \(2\pi\), ונותנות אותו מספר. כדאי לכתוב בתשובה באיזה תחום עובדים.',
      check=lambda: ok(all(-math.pi < cmath.phase(z) <= math.pi and 0 <= cmath.phase(z) % (2*math.pi) < 2*math.pi for z in [rc() for _ in range(20)])))
    def chk_arg():
        for _ in range(50):
            a, b = rnd.uniform(-3, 3), rnd.uniform(-3, 3)
            t = math.atan(b/a) + (math.pi if a < 0 else 0)
            ok(abs(cis(t) - complex(a, b)/abs(complex(a, b))) < 1e-12)
        return True
    H(C02, "Finding the argument of a + bi from a and b?", r'איך מוצאים את הארגומנט של \(a + bi\)?',
      r'מחשבים \(\arctan\frac ba\) ומתקנים לפי הרביע: אם \(a \lt 0\) מוסיפים \(\pi\)',
      r'\(\arctan\) נותן רק זוויות בין \(-\frac\pi2\) ל-\(\frac\pi2\), כלומר רק את חצי המישור הימני. כשהנקודה משמאל לציר המדומה צריך להוסיף \(\pi\) (או להחסיר, כדי להישאר בתחום הרצוי).',
      check=chk_arg)
    def chk_eqpolar():
        for _ in range(20):
            r, t, k = rnd.uniform(0.2, 3), rnd.uniform(-3, 3), rnd.randint(-3, 3)
            ok(abs(r*cis(t) - r*cis(t + 2*math.pi*k)) < 1e-12)
        return ok(abs(cis(0.5) - cis(0.5 + math.pi)) > 1)
    H(C02, "When are r1 cis(t1) and r2 cis(t2) equal?", r'כאשר \(r_1, r_2 \gt 0\), מתי \(r_1\operatorname{cis}\theta_1 = r_2\operatorname{cis}\theta_2\)?',
      r'בדיוק כאשר \(r_1 = r_2\) וגם \(\theta_1 - \theta_2 = 2\pi k\) עבור \(k\) שלם',
      r'הזווית נקבעת רק עד כדי סיבוב שלם. זה הכלי לפתרון משוואות כמו \(z^3 = 1\): משווים גדלים, ומשווים זוויות עם \(2\pi k\).',
      check=chk_eqpolar)
    def chk_bisect():
        for _ in range(30):
            y = rnd.uniform(-3, 3); z = complex(0.5, y)
            ok(abs(abs(z) - abs(z - 1)) < 1e-12)
            w = complex(rnd.uniform(-3, 3), y)
            if abs(w.real - 0.5) > 1e-3: ok(abs(abs(w) - abs(w - 1)) > 1e-6)
        return True
    H(C02, "The set |z - a| = |z - b| in the complex plane (a, b different)?", r'כאשר \(a \neq b\), מהי הקבוצה \(|z - a| = |z - b|\) במישור המרוכב?',
      r'האנך האמצעי לקטע בין \(a\) ל-\(b\)',
      r'\(|z - a|\) הוא המרחק מ-\(z\) ל-\(a\). בתרגול: \(z^4 = (z - 1)^4\) נותן \(|z| = |z - 1|\), ולכן כל הפתרונות על הישר \(\operatorname{Re}z = \frac12\).',
      check=chk_bisect)
    def chk_zbar():
        x, y = sp.symbols('x y', real=True)
        sols = sp.solve([sp.re(sp.expand((x + sp.I*y)**2)) - x, sp.im(sp.expand((x + sp.I*y)**2)) + y], [x, y], dict=True)
        zs = sorted(complex(s[x] + sp.I*s[y]) for s in sols) if False else [complex(s[x] + sp.I*s[y]) for s in sols]
        ok(len(zs) == 4)
        return ok(all(abs(z**2 - z.conjugate()) < 1e-12 for z in zs))
    H(C02, "Equation with z and its conjugate (e.g. z^2 = conj z): how do you start?", r'משוואה עם \(z\) ועם \(\bar z\), כמו \(z^2 = \bar z\): איך מתחילים?',
      r'כותבים \(z = x + iy\) ומשווים חלק ממשי וחלק מדומה, או לוקחים ערך מוחלט לשני האגפים',
      r'שני מספרים מרוכבים שווים בדיוק כשהחלקים הממשיים שווים והחלקים המדומים שווים. ב-\(z^2 = \bar z\) הערך המוחלט נותן \(|z| = 0\) או \(|z| = 1\).',
      check=chk_zbar)
    H(C02, "Pure imaginary number?", 'מספר מדומה טהור?', r'\(z = bi\) עם \(b\) ממשי, כלומר \(\operatorname{Re}z = 0\)',
      r'המספר \(0\) הוא היחיד שהוא גם ממשי וגם מדומה טהור. דוגמה: \(z - \bar z = 2i\operatorname{Im}z\) תמיד מדומה טהור.',
      check=lambda: ok(all(abs((z - z.conjugate()).real) < 1e-12 for z in [rc() for _ in range(20)])))

    # ---------------- 03 Linear systems (slides unit 2, Lior 3-4, tutorials 3-4) ----------------
    H(S03, "Consistent system?", 'מערכת עקבית?', 'מערכת שיש לה לפחות פתרון אחד',
      r'אין בה שורת סתירה. רק במערכת עקבית אפשר לכתוב "פתרון כללי = פתרון פרטי + פתרון כללי של המערכת ההומוגנית".')
    def chk_vecform():
        A = sp.Matrix([[1, 2, 1, 1], [2, 4, 3, 4], [3, 6, 4, 5]]); b = sp.Matrix([4, 9, 13])
        s, t = sp.symbols('s t')
        x = sp.Matrix([3, 0, 1, 0]) + s*sp.Matrix([-2, 1, 0, 0]) + t*sp.Matrix([1, 0, -2, 1])
        return ok(sp.simplify(A*x - b) == sp.zeros(3, 1)) and ok(A.rank() == 2)
    H(S03, "General solution written as vectors?", 'פתרון כללי בכתיב וקטורי?',
      r'\(x = x_0 + t_1v_1 + \dots + t_kv_k\): פתרון פרטי ועוד וקטור אחד לכל משתנה חופשי',
      r'מציבים \(t_i\) במקום כל משתנה חופשי ומפרקים לפי הפרמטרים. הווקטורים \(v_1, \dots, v_k\) פותרים את המערכת ההומוגנית.',
      check=chk_vecform)
    def chk_zp():
        A = [[1, 1, 1], [0, 1, 2]]; b = [1, 2]
        for p in (2, 3, 5):
            ok(len(_zp_solutions(A, b, p)) == p)            # one free variable
        A2 = [[1, 2, 1, 1]]; b2 = [1]
        return ok(all(len(_zp_solutions(A2, b2, p)) == p**3 for p in (2, 3)))
    H(S03, "System over Z_p with k free variables (and no contradiction row): how many solutions?", r'מערכת מעל \(\mathbb Z_p\) עם \(k\) משתנים חופשיים (בלי שורת סתירה): כמה פתרונות?',
      r'בדיוק \(p^k\)', r'כל משתנה חופשי מקבל אחד מ-\(p\) ערכים, וכל בחירה נותנת פתרון אחר. "אינסוף פתרונות" נכון רק מעל שדה אינסופי.',
      check=chk_zp)
    def chk_affine():
        A = rm(2, 4); x1 = rm(4, 1); h = sp.Matrix(sp.Matrix(A.astype(int)).nullspace()[0]); b = A @ x1
        x2 = x1 + np.array(h, dtype=float)
        for s_ in (-2.0, 0.3, 4.0):
            ok(np.allclose(A @ (s_*x1 + (1 - s_)*x2), b))
        return ok(not np.allclose(A @ (x1 + x2), b))
    H(S03, "u, v solve Ax = b: which combinations su + tv also solve it?", r'\(u, v\) פתרונות של \(Ax = b\): אילו צירופים \(su + tv\) הם גם פתרונות?',
      r'אלה שבהם \(s + t = 1\)', r'\(A(su + tv) = sb + tb = (s + t)b\). כשהמערכת אינה הומוגנית, הסכום \(u + v\) כבר אינו פתרון.',
      check=chk_affine)
    H(S03, "Ax = b with b nonzero: is the sum of two solutions a solution?", r'\(Ax = b\) עם \(b \neq 0\): האם סכום של שני פתרונות הוא פתרון?',
      'לא', r'\(A(v_1 + v_2) = b + b = 2b\), ו-\(2b \neq b\) כי \(b \neq 0\). לכן קבוצת הפתרונות אינה תת-מרחב.',
      mistake=True, check=chk_affine)
    def chk_uniq():
        for _ in range(20):
            A = rm(3, 2)
            if np.linalg.matrix_rank(A) == 2:
                ok(sp.Matrix(A.astype(int)).nullspace() == [])
        return True
    H(S03, "Ax = b has a unique solution: what about Ax = 0?", r'ל-\(Ax = b\) יש פתרון יחיד: מה לגבי \(Ax = 0\)?',
      r'גם לה יש רק הפתרון \(x = 0\)', r'אם \(h \neq 0\) פותר את \(Ax = 0\), אז גם \(x_0 + h\) פותר את \(Ax = b\), בסתירה ליחידות.',
      check=chk_uniq)
    def chk_more_unknowns():
        A = [[1, 1, 1], [1, 1, 1]]
        return ok(len(_zp_solutions(A, [1, 0], 5)) == 0 and len(_zp_solutions(A, [1, 1], 5)) == 25)
    H(S03, "More unknowns than equations: can the solution be unique?", 'יותר נעלמים ממשוואות: האם ייתכן פתרון יחיד?',
      r'לא: או שאין פתרון, או שיש יותר מאחד', r'הדרגה לכל היותר מספר המשוואות, ולכן נשאר משתנה חופשי. אם יש שורת סתירה, אין פתרון כלל.',
      check=chk_more_unknowns)
    def chk_square():
        A = sp.Matrix([[1, 2], [2, 4]])
        ok(A.nullspace() != [])
        c = sp.Matrix([1, 0])
        return ok(A.rank() < A.row_join(c).rank())
    H(S03, "Square A, and Ax = 0 has a nonzero solution: is Ax = c solvable for every c?", r'\(A\) ריבועית, ול-\(Ax = 0\) יש פתרון שאינו אפס: האם \(Ax = c\) פתירה לכל \(c\)?',
      r'לא: יש \(c\) שעבורו אין פתרון', r'יש משתנה חופשי, ולכן הדרגה קטנה מ-\(n\) ובצורה המדורגת יש שורת אפסים. בוחרים \(c\) שיוצר שם שורת סתירה.',
      check=chk_square)

    # ---------------- 04 Matrices (slides unit 3, Lior 5, notation sheet) ----------------
    def chk_rowcol():
        A, B = rm(3, 4), rm(4, 2)
        return ok(all(np.allclose((A @ B)[i], A[i] @ B) for i in range(3)) and all(np.allclose((A @ B)[:, j], A @ B[:, j]) for j in range(2)))
    H(S04, "Row i and column j of AB?", r'השורה ה-\(i\) והעמודה ה-\(j\) של \(AB\)?',
      r'\(R_i(AB) = R_i(A)\,B\)<br>\(C_j(AB) = A\,C_j(B)\)',
      r'\(R_i\) ו-\(C_j\) הם הסימונים של הקורס לשורה ולעמודה. הרכיב \((AB)_{i,j}\) הוא השורה \(R_i(A)\) כפול העמודה \(C_j(B)\).',
      check=chk_rowcol)
    def chk_poly():
        A = sp.Matrix([[1, -1], [0, 1]])
        f = 2*A**3 - 3*A + sp.eye(2)
        return ok(f == sp.Matrix([[0, -3], [0, 0]]))
    H(S04, "Polynomial of a matrix f(A): what replaces the constant term?", r'פולינום של מטריצה \(f(A)\): מה בא במקום המקדם החופשי?',
      r'\(f_0I_n\), כי מגדירים \(A^0 = I_n\)', r'אי אפשר לחבר מספר למטריצה. דוגמה: \(f(x) = x^2 + 3\) נותן \(f(A) = A^2 + 3I_n\).',
      check=chk_poly)
    def chk_tri():
        A = sp.Matrix([[1, 2, 3], [0, 4, 5], [0, 0, 6]])
        return ok(all(A[i, j] == 0 for i in range(3) for j in range(3) if i > j) and A.is_upper)
    H(S04, "Upper and lower triangular matrix (index condition)?", r'מטריצה משולשית עליונה / תחתונה?',
      r'עליונה: \(A_{i,j} = 0\) לכל \(i \gt j\)<br>תחתונה: \(A_{i,j} = 0\) לכל \(i \lt j\)',
      r'בעליונה כל מה שמתחת לאלכסון הוא אפס. מטריצה אלכסונית היא גם עליונה וגם תחתונה.', check=chk_tri)
    H(S04, "Diagonal matrix?", 'מטריצה אלכסונית?', r'מטריצה ריבועית עם \(A_{i,j} = 0\) לכל \(i \neq j\)',
      r'על האלכסון מותר כל ערך, גם אפס. אם כל איברי האלכסון שווים זה לזה, זו מטריצה סקלרית \(cI_n\).',
      check=lambda: ok(sp.diag(1, 0, 3).is_diagonal()))
    def chk_nil():
        N = sp.Matrix([[0, 1, 2], [0, 0, 3], [0, 0, 0]])
        return ok(N**3 == sp.zeros(3) and N.det() == 0 and N != sp.zeros(3))
    H(S04, "Nilpotent matrix?", 'מטריצה נילפוטנטית?', r'מטריצה ריבועית שעבורה \(A^k = O\) לחזקה טבעית כלשהי \(k\)',
      r'היא אף פעם לא הפיכה: \((\det A)^k = \det(A^k) = 0\). דוגמה: משולשית עליונה עם אפסים על האלכסון.',
      check=chk_nil)
    def chk_orth():
        t = 0.7; Q = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        U = np.array([[1, 1j], [1j, 1]])/math.sqrt(2)
        return ok(np.allclose(Q.T @ Q, np.eye(2)) and np.allclose(np.linalg.inv(Q), Q.T) and np.allclose(U.conj().T @ U, np.eye(2)))
    H(S04, "Orthogonal and unitary matrices?", 'מטריצה אורתוגונלית / אוניטרית?',
      r'אורתוגונלית (ממשית): \(A^tA = I_n\)<br>אוניטרית (מרוכבת): \(\overline{A}^tA = I_n\)',
      r'אז ההופכית היא \(A^t\), או \(\overline{A}^t\) במקרה המרוכב: אין צורך לדרג. דוגמה: מטריצת סיבוב במישור היא אורתוגונלית.',
      check=chk_orth)
    def chk_aat():
        for _ in range(10):
            A = rm(2, 3)
            ok(np.allclose(A @ A.T, (A @ A.T).T) and np.allclose(A.T @ A, (A.T @ A).T) and abs(np.trace(A @ A.T) - np.trace(A.T @ A)) < 1e-12)
        return True
    H(S04, "A A^T and A^T A: what is special?", r'\(AA^T\) ו-\(A^TA\): מה מיוחד בהן?',
      r'שתיהן ריבועיות וסימטריות, ו-\(\operatorname{tr}(AA^T) = \operatorname{tr}(A^TA)\)',
      r'\((AA^T)^T = (A^T)^TA^T = AA^T\). העקבה שווה כי בשתיהן היא סכום הריבועים של כל הרכיבים של \(A\).', check=chk_aat)
    H(S04, "A^t versus A^T?", r'\(A^t\) לעומת \(A^T\)?', r'אותה מטריצה משוחלפת. דף ההגדרות כותב \(A^t\) והשקפים כותבים \(A^T\)',
      r'\((A^t)_{i,j} = A_{j,i}\). בחלק מהכרטיסים כתוב \(A^T\).')
    def chk_bc():
        A = sp.Matrix([[2, 1], [1, 1]]); B = A.inv(); C = A.inv()
        return ok(A*B == sp.eye(2) and C*A == sp.eye(2) and B == C)
    H(S04, "Course definition of invertible: AB = CA = I. Why is B = C?", r'בהגדרה של הקורס \(A\) הפיכה אם יש \(B, C\) עם \(AB = CA = I_n\). למה \(B = C\)?',
      r'\(B = (CA)B = C(AB) = C\)', r'משתמשים בחוק הקיבוץ של כפל מטריצות. לכן ההופכית יחידה, ומסמנים אותה \(A^{-1}\).', check=chk_bc)

    # ---------------- 05 Determinants (notation sheet, syllabus) ----------------
    def chk_detaxioms():
        A = sp.Matrix(3, 3, lambda i, j: rnd.randint(-3, 3))
        S = A.copy(); S.row_swap(0, 2)
        M = A.copy(); M[1, :] = 5*M[1, :]
        P = A.copy(); P[2, :] = P[2, :] + 4*P[0, :]
        return ok(S.det() == -A.det() and M.det() == 5*A.det() and P.det() == A.det() and sp.eye(3).det() == 1)
    H(S05, "Course definition of the determinant (four properties)?", 'ההגדרה של הדטרמיננטה בקורס?',
      r'\(\det I_n = 1\)<br>החלפת שורות הופכת סימן<br>כפל שורה ב-\(c\) כופל ב-\(c\)<br>הוספת כפולה של שורה לשורה אחרת לא משנה',
      r'ארבע התכונות קובעות את \(\det\) לגמרי: מדרגים לצורה משולשית ועוקבים אחרי הפעולות.', check=chk_detaxioms)
    def chk_minor():
        A = sp.Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]])
        M12 = A.copy(); M12.row_del(0); M12.col_del(1)
        return ok(M12 == sp.Matrix([[4, 6], [7, 10]]))
    H(S05, "Minor M_ij(A)?", r'המינור \(M_{i,j}(A)\)?', r'המטריצה מגודל \((n - 1)\times(n - 1)\) שמתקבלת מ-\(A\) במחיקת השורה ה-\(i\) והעמודה ה-\(j\)',
      r'בהגדרה הרקורסיבית של הדטרמיננטה משתמשים בדטרמיננטות של המינורים, עם הסימנים \((-1)^{i+j}\).', check=chk_minor)
    def chk_recursive():
        for _ in range(5):
            A = sp.Matrix(4, 4, lambda i, j: rnd.randint(-3, 3))
            s = 0
            for j in range(4):
                M = A.copy(); M.row_del(0); M.col_del(j)
                s += (-1)**j*A[0, j]*M.det()
            ok(s == A.det())
        return True
    H(S05, "Recursive definition of det (expansion along the first row)?", 'הגדרה רקורסיבית של הדטרמיננטה?',
      r'\(\det A =\)<br>\(\sum_{j=1}^{n}(-1)^{1+j}A_{1,j}\det M_{1,j}(A)\)',
      r'דטרמיננטה מגודל \(n\) מוגדרת בעזרת דטרמיננטות מגודל \(n - 1\), עד \(\det(a) = a\). בפועל אפשר לפתח לפי כל שורה או עמודה.',
      check=chk_recursive)

    # ---------------- 06 Vector spaces: notation, geometry, standard scalar product (notation sheet) ----------------
    H(S06, "F_{<=k}[x]?", r'\(F_{\le k}[x]\)?', r'מרחב הפולינומים במשתנה \(x\) ממעלה לכל היותר \(k\), עם מקדמים מ-\(F\)',
      r'הסימון של דף ההגדרות. בסיס: \(1, x, \dots, x^k\), ולכן המימד \(k + 1\).',
      check=lambda: ok(sp.Matrix([[1 if i == j else 0 for j in range(4)] for i in range(4)]).rank() == 4))
    def chk_line():
        v0, v1 = np.array([1.0, 2.0]), np.array([3.0, -1.0]); nrm = np.array([1.0, 3.0])        # n perpendicular to v1
        c = nrm @ v0
        return ok(abs(nrm @ v1) < 1e-12 and all(abs(nrm @ (v0 + t*v1) - c) < 1e-12 for t in (-2, 0.5, 3)))
    H(S06, "A line in R^2: the two forms in the course?", r'ישר ב-\(\mathbb R^2\): שתי ההצגות בקורס?',
      r'פרמטרית: \(\{v_0 + tv_1 : t \in \mathbb R\}\)<br>אלגברית: \(ax + by = c\)',
      r'\(v_1\) נקרא וקטור כיוון, ו-\(n = (a, b)\) נקרא וקטור נורמל: הוא מאונך לוקטור הכיוון.', check=chk_line)
    def chk_plane():
        v0, v1, v2 = np.array([1.0, 0, 2]), np.array([0.0, 2, 1]), np.array([1.0, 4, 0])
        nrm = np.cross(v1, v2); d = nrm @ v0
        return ok(all(abs(nrm @ (v0 + t*v1 + s*v2) - d) < 1e-12 for t in (-1, 2) for s in (0.5, 3)))
    H(S06, "A plane in R^3: the two forms in the course?", r'מישור ב-\(\mathbb R^3\): שתי ההצגות בקורס?',
      r'פרמטרית: \(\{v_0 + tv_1 + sv_2 : t, s \in \mathbb R\}\)<br>אלגברית: \(ax + by + cz = d\)',
      r'\(v_1, v_2\) הם וקטורי כיוון, ו-\((a, b, c)\) הוא וקטור נורמל: מאונך לשניהם. ישר או מישור הם תת-מרחב רק כשהם עוברים דרך הראשית.',
      check=chk_plane)
    def chk_dot():
        for _ in range(10):
            v = np.array([rc() for _ in range(3)]); w = np.array([rc() for _ in range(3)])
            ip = lambda a_, b_: sum(x*y.conjugate() for x, y in zip(a_, b_))
            ok(abs(ip(v, v).imag) < 1e-12 and ip(v, v).real > 0 and abs(math.sqrt(ip(v, v).real) - np.linalg.norm(v)) < 1e-12)
            ok(abs(ip(v, w) - ip(w, v).conjugate()) < 1e-12)
        return True
    H(S06, "Standard scalar product on R^n and on C^n (course)?", r'מכפלה סקלרית סטנדרטית ב-\(\mathbb R^n\) וב-\(\mathbb C^n\)?',
      r'\(\langle v, w\rangle = \sum a_ib_i\)<br>ב-\(\mathbb C^n\): \(\langle v, w\rangle = \sum a_i\overline{b_i}\)',
      r'הצמוד דואג ש-\(\langle v, v\rangle = \sum|a_i|^2\) יהיה ממשי ואי-שלילי. האורך: \(\|v\| = \sqrt{\langle v, v\rangle}\).',
      check=chk_dot)
    H(S06, "Orthogonal and collinear vectors (course definitions)?", 'וקטורים מאונכים / קולינאריים?',
      r'מאונכים: \(\langle v, w\rangle = 0\), מסמנים \(v \perp w\)<br>קולינאריים: \(v = cw\) או \(w = cv\) עבור סקלר \(c\)',
      r'שני וקטורים קולינאריים הם בדיוק זוג תלוי ליניארית. וקטור האפס מאונך לכל וקטור וקולינארי לכל וקטור.',
      check=lambda: ok(np.dot([1, 2, 0], [-2, 1, 5]) == 0))

    # ---------------- 07 Span, independence, basis (notation sheet) ----------------
    H(S07, "Span of the empty set?", r'\(\operatorname{Span}(\emptyset)\)?', r'\(\{\vec 0\}\)',
      r'זו ההגדרה בקורס. כך גם ל-\(\{\vec 0\}\) יש בסיס: הקבוצה הריקה, ולכן המימד שלו \(0\).')
    H(S07, "A list in which the same vector appears twice: dependent?", 'רשימת וקטורים שבה אותו וקטור מופיע פעמיים: תלויה?',
      'כן, תלויה ליניארית', r'\(1\cdot v - 1\cdot v = 0\) הוא צירוף לא טריוויאלי. לכן בקורס מגדירים תלות על רשימה (שבה מותרות חזרות), ולא רק על קבוצה.',
      check=lambda: ok(sp.Matrix([[1, 1], [2, 2], [3, 3]]).rank() == 1))
    H(S07, "Finitely generated vector space?", 'מרחב וקטורי נוצר סופית?', 'מרחב שיש לו קבוצה פורשת סופית',
      r'לכל מרחב כזה יש בסיס סופי, ולכן מימד. \(F^n\) ו-\(F_{\le k}[x]\) נוצרים סופית; מרחב כל הפולינומים לא.')

    # ---------------- 08 Rank: notation ----------------
    H(S08, "Notations for the rank, and N(A), Row(A), Col(A)?", r'הסימונים \(\operatorname{rk}A\), \(N(A)\), \(\operatorname{Row}(A)\), \(\operatorname{Col}(A)\)?',
      r'הדרגה, שנכתבת גם \(\operatorname{rank}A\) או \(r(A)\); מרחב הפתרונות של \(Ax = 0\); מרחב השורות; מרחב העמודות',
      r'\(N(A) \subseteq F^n\), \(\operatorname{Row}(A) \subseteq F^n\) ו-\(\operatorname{Col}(A) \subseteq F^m\) עבור \(A\) מגודל \(m\times n\). בכרטיסים אחרים כתוב \(\operatorname{rank}\).',
      check=lambda: ok(sp.Matrix([[1, 2, 3], [2, 4, 6]]).rank() == 1))

    # ---------------- 09 Linear transformations: course notation ----------------
    H(S09, "Linear operator?", 'אופרטור ליניארי?', r'העתקה ליניארית \(T: V \to V\) (מהמרחב לעצמו)',
      r'למטריצה המייצגת שלו משתמשים באותו בסיס בשני הצדדים, ומסמנים \([T]_B\).')
    def chk_rep():
        # T(x, y) = (x + 2y, 3x), B = ((1,1),(1,-1)), B' = standard: column j of [T]^B_{B'} is T(b_j) in B'
        T = np.array([[1.0, 2], [3, 0]]); Bm = np.array([[1.0, 1], [1, -1]])
        M = T @ Bm                                       # [T]^B_{B'} with B' standard
        v = np.array([2.0, 5.0]); vB = np.linalg.solve(Bm, v)
        return ok(np.allclose(M @ vB, T @ v))
    H(S09, "Course notation for the representing matrix: which basis goes on top?", r"בסימון של הקורס \([T]^B_{B'}\): איזה בסיס למעלה?",
      r"למעלה \(B\), הבסיס של התחום \(V\); למטה \(B'\), הבסיס של \(W\)",
      r"כך \([T]^B_{B'}[v]_B = [T(v)]_{B'}\): ה-\(B\) שלמעלה פוגש את \([v]_B\). בספרים אחרים הסדר הפוך, אז בודקים את הסימון לפני שמשתמשים בנוסחה.",
      check=chk_rep)
