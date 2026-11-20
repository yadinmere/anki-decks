# Linear Algebra 1: basic cards added in the Nov 12 audit (no course material was available; standard first-course building blocks).
# Written directly in Hebrew. The first string after the subdeck is an English front, used ONLY for the note ID.
import cmath, math, random
import numpy as np
from helpers import ok

C02 = "02 Complex numbers (check syllabus)"
S03 = "03 Linear systems"
S04 = "04 Matrices"
S05 = "05 Determinants"
S06 = "06 Vector spaces and subspaces"
S07 = "07 Span, independence, basis, dimension"
S08 = "08 Rank"
S09 = "09 Linear transformations"
S10 = "10 Eigenvalues and diagonalization (check syllabus)"
rnd = random.Random(5)
def rc(): return complex(rnd.uniform(-3, 3), rnd.uniform(-3, 3))
def rm(n, m=None): return np.array([[rnd.randint(-3, 3) for _ in range(m or n)] for _ in range(n)], dtype=float)
def rinv(n):
    while True:
        A = rm(n)
        if abs(np.linalg.det(A)) > 0.5: return A

def add(H):
    # ---------------- 02 complex numbers ----------------
    H(C02, "Re z and Im z using the conjugate?", r'\(\operatorname{Re}z\) ו-\(\operatorname{Im}z\) בעזרת הצמוד?', r'\(\operatorname{Re}z = \dfrac{z + \bar z}{2}\) וגם \(\operatorname{Im}z = \dfrac{z - \bar z}{2i}\)',
      r'חיבור של \(z\) ו-\(\bar z\) מבטל את החלק המדומה; חיסור מבטל את החלק הממשי.',
      check=lambda: ok(all(abs((z + z.conjugate())/2 - z.real) < 1e-12 and abs((z - z.conjugate())/2j - z.imag) < 1e-12 for z in [rc() for _ in range(20)])))
    H(C02, "Conjugate of a sum and of a product?", 'הצמוד של סכום ושל מכפלה?', r'\(\overline{z + w} = \bar z + \bar w\) וגם \(\overline{zw} = \bar z\,\bar w\)',
      r'לכן אם \(z\) שורש של פולינום עם מקדמים ממשיים, גם \(\bar z\) שורש.',
      check=lambda: ok(all(abs((z*w).conjugate() - z.conjugate()*w.conjugate()) < 1e-12 and abs((z + w).conjugate() - z.conjugate() - w.conjugate()) < 1e-12 for z, w in [(rc(), rc()) for _ in range(20)])))
    H(C02, "|zw| = ?", r'\(|zw| = \;?\)', r'\(|z||w|\)',
      r'בהצגה קוטבית הגדלים נכפלים. לסכום יש רק אי-שוויון: \(|z + w| \le |z| + |w|\).',
      check=lambda: ok(all(abs(abs(z*w) - abs(z)*abs(w)) < 1e-12 and abs(z + w) <= abs(z) + abs(w) + 1e-12 for z, w in [(rc(), rc()) for _ in range(20)])))
    H(C02, "When is z real, in terms of the conjugate?", r'מתי \(z\) ממשי, בלשון הצמוד?', r'בדיוק כאשר \(z = \bar z\)')
    H(C02, "All solutions of z^n = r e^{i theta}?", r'הפתרונות של \(z^n = re^{i\theta}\)?', r'\(z_k = \sqrt[n]{r}\,e^{i(\theta + 2\pi k)/n}\) עבור \(k = 0, 1, \dots, n-1\)',
      r'העלאה בחזקת \(n\) כופלת את הזווית ב-\(n\); הוספת \(2\pi k\) לזווית לא משנה את המספר.',
      check=lambda: ok(all(abs((r**(1/n)*cmath.exp(1j*(th + 2*math.pi*k)/n))**n - r*cmath.exp(1j*th)) < 1e-9 for n in (2, 3, 5) for k in range(n) for r, th in ((2.0, 0.7), (0.3, -2.1)))))

    # ---------------- 03 linear systems ----------------
    H(S03, "Augmented matrix (A | b)?", r'מטריצת המקדמים המורחבת \((A \mid b)\)?', r'מטריצת המקדמים \(A\), עם עמודת האגף הימני \(b\) מצורפת מימין',
      'פעולות שורה עליה שקולות לפעולות על המשוואות עצמן.')
    H(S03, "Solving a system by Gaussian elimination: the steps?", 'פתרון מערכת בשיטת גאוס: השלבים?', r'מדרגים את \((A \mid b)\), בודקים שאין שורת סתירה, ומבטאים את המשתנים הקשורים בעזרת החופשיים',
      'מספר המשתנים החופשיים הוא מספר הנעלמים פחות הדרגה.')
    H(S03, "When does Ax = b with n unknowns have exactly one solution?", r'מתי למערכת \(Ax = b\) עם \(n\) נעלמים יש פתרון יחיד?', r'כאשר \(\operatorname{rank}A = \operatorname{rank}(A \mid b) = n\)',
      'כלומר יש פתרון, ואין משתנים חופשיים.')
    H(S03, "A system with a parameter: how do you find the number of solutions?", 'מערכת עם פרמטר: איך חוקרים את מספר הפתרונות?', 'מדרגים בלי לחלק בביטוי שתלוי בפרמטר, ואז מפרידים למקרים לפי הערכים שמאפסים איבר פותח',
      'חלוקה בביטוי שיכול להתאפס מאבדת מקרים.', mistake=True)

    # ---------------- 04 matrices ----------------
    H(S04, "The product Ax in terms of the columns of A?", r'המכפלה \(Ax\) בלשון העמודות של \(A\)?', r'צירוף ליניארי של העמודות של \(A\), עם המקדמים \(x_1, \dots, x_n\)',
      r'לכן למערכת \(Ax = b\) יש פתרון בדיוק כאשר \(b\) נמצא במרחב העמודות של \(A\).',
      check=lambda: ok(all(np.allclose(A @ v, sum(v[j]*A[:, j] for j in range(3))) for A, v in [(rm(4, 3), np.array([2., -1, 3])), (rm(3), np.array([0.5, 4, -2]))])))
    H(S04, "Inverse matrix: the definition?", 'מטריצה הופכית: ההגדרה?', r'\(AA^{-1} = A^{-1}A = I\)',
      'אם קיימת הופכית, היא יחידה. רק מטריצה ריבועית יכולה להיות הפיכה.',
      check=lambda: ok(all(np.allclose(A @ np.linalg.inv(A), np.eye(3)) and np.allclose(np.linalg.inv(A) @ A, np.eye(3)) for A in [rinv(3) for _ in range(5)])))
    H(S04, "If A is invertible, what is the solution of Ax = b?", r'אם \(A\) הפיכה, מה הפתרון של \(Ax = b\)?', r'\(x = A^{-1}b\), והוא יחיד',
      r'כופלים משמאל ב-\(A^{-1}\). הסדר חשוב: המכפלה \(bA^{-1}\) בכלל לא מוגדרת.',
      check=lambda: ok(all(np.allclose(A @ (np.linalg.inv(A) @ b), b) for A, b in [(rinv(3), np.array([1., -2, 5])) for _ in range(5)])))
    H(S04, "(cA)^{-1} = ?", r'\((cA)^{-1} = \;?\) עבור \(c \ne 0\)', r'\(\frac1c A^{-1}\)',
      r'בדיקה: \((cA)\cdot\frac1c A^{-1} = I\).',
      check=lambda: ok(all(np.allclose(np.linalg.inv(c*A), np.linalg.inv(A)/c) for A in [rinv(3) for _ in range(4)] for c in (2.0, -0.5))))
    H(S04, "A and B invertible: is A + B invertible?", r'אם \(A\) ו-\(B\) הפיכות, האם \(A + B\) הפיכה?', 'לא בהכרח',
      r'דוגמה: \(I + (-I) = 0\). לעומת זאת, מכפלה של הפיכות תמיד הפיכה.', mistake=True)
    H(S04, "Elementary matrices and invertible matrices: the link?", 'הקשר בין מטריצות אלמנטריות למטריצה הפיכה?', r'\(A\) הפיכה אם ורק אם היא מכפלה של מטריצות אלמנטריות',
      r'כל פעולת שורה היא כפל משמאל במטריצה אלמנטרית, ודירוג של \(A\) ל-\(I\) נותן \(E_k\cdots E_1A = I\).')
    H(S04, "Power of a diagonal matrix?", 'חזקה של מטריצה אלכסונית?', 'מעלים בחזקה כל איבר על האלכסון',
      'מכפלה של מטריצות אלכסוניות היא אלכסונית, עם מכפלת האיברים המתאימים.',
      check=lambda: ok(np.allclose(np.linalg.matrix_power(np.diag([2., -3, 0.5]), 4), np.diag([2.**4, (-3.)**4, 0.5**4]))))

    # ---------------- 05 determinants ----------------
    H(S05, "Geometric meaning of |det A|?", r'המשמעות הגאומטרית של \(|\det A|\)?', r'הפקטור שבו \(A\) מכפילה שטחים (ב-\(2\times2\)) או נפחים (ב-\(3\times3\))',
      r'אם \(\det A = 0\), המרחב "נמעך" למימד נמוך יותר, ולכן \(A\) לא הפיכה.')
    H(S05, "det(A^k) = ?", r'\(\det(A^k) = \;?\)', r'\((\det A)^k\)', r'נובע מ-\(\det(AB) = \det A\cdot\det B\).',
      check=lambda: ok(all(abs(np.linalg.det(np.linalg.matrix_power(A, 3)) - np.linalg.det(A)**3) < 1e-6*max(1, abs(np.linalg.det(A))**3) for A in [rm(3) for _ in range(6)])))
    H(S05, "Do the determinant rules for row operations hold for column operations?", 'האם כללי הדטרמיננטה לפעולות שורה נכונים גם לפעולות עמודה?', 'כן',
      r'כי \(\det(A^T) = \det A\), ושחלוף הופך שורות לעמודות.')

    # ---------------- 06 vector spaces ----------------
    H(S06, "In a vector space: 0·v and c·0?", r'במרחב וקטורי: \(0\cdot v = \;?\) ו-\(c\cdot\vec 0 = \;?\)', 'שניהם וקטור האפס',
      r'ולהפך: אם \(cv = \vec 0\) אז \(c = 0\) או \(v = \vec 0\).')
    H(S06, "Dimension of a direct sum?", r'המימד של סכום ישר \(U \oplus W\)?', r'\(\dim U + \dim W\)',
      r'ממשפט המימדים לסכום, כי \(\dim(U \cap W) = 0\).')
    H(S06, "How do you prove two subspaces are equal?", 'איך מוכיחים ששני תת-מרחבים שווים?', 'הכלה דו-כיוונית, או הכלה בכיוון אחד ושוויון מימדים',
      r'אם \(U \subseteq W\) ו-\(\dim U = \dim W\) אז \(U = W\) (במימד סופי).')

    # ---------------- 07 span, independence, basis ----------------
    H(S07, "Independent set S and a vector v: when is S with v still independent?", r'קבוצה בלתי תלויה \(S\) ווקטור \(v\): מתי \(S \cup \{v\}\) בלתי תלויה?', r'בדיוק כאשר \(v \notin \operatorname{Span}(S)\)',
      'כך בונים בסיס: מוסיפים בכל פעם וקטור שאינו בפרישה של הקודמים.')
    H(S07, "When can a vector be removed from a set without changing its span?", 'מתי אפשר להסיר וקטור מקבוצה בלי לשנות את הפרישה שלה?', 'כאשר הוא צירוף ליניארי של האחרים',
      'כך מדללים קבוצה פורשת עד שמקבלים בסיס.')
    H(S07, "Basis in terms of unique representation?", 'בסיס בלשון "הצגה יחידה"?', 'כל וקטור במרחב נכתב כצירוף ליניארי של אברי הבסיס בדרך אחת ויחידה',
      'קיום ההצגה: הקבוצה פורשת. יחידות ההצגה: הקבוצה בלתי תלויה.')
    H(S07, "When are two vectors linearly dependent?", 'מתי שני וקטורים תלויים ליניארית?', 'כאשר אחד מהם הוא כפולה בסקלר של השני',
      'עבור שלושה וקטורים או יותר כבר לא מספיק לבדוק זוגות.')
    H(S07, "How do you find a basis for the span of given vectors?", r'איך מוצאים בסיס ל-\(\operatorname{Span}\{v_1, \dots, v_k\}\)?', 'שמים את הווקטורים כשורות ומדרגים: השורות שאינן אפס הן בסיס',
      'פעולות שורה לא משנות את מרחב השורות. המימד הוא הדרגה.')
    H(S07, "Standard basis of F^n?", r'הבסיס הסטנדרטי של \(F^n\)?', r'\(e_1, \dots, e_n\), כאשר ב-\(e_i\) יש \(1\) במקום ה-\(i\) ואפסים בכל השאר',
      'הקואורדינטות של וקטור לפי הבסיס הזה הן פשוט הרכיבים שלו.')

    # ---------------- 08 rank ----------------
    H(S08, "rank(A + B) compared with rank A + rank B?", r'\(\operatorname{rank}(A + B)\) לעומת \(\operatorname{rank}A + \operatorname{rank}B\)?', r'\(\operatorname{rank}(A + B)\)<br>\(\le \operatorname{rank}A + \operatorname{rank}B\)',
      r'מרחב העמודות של \(A + B\) מוכל בסכום של מרחבי העמודות.',
      check=lambda: ok(all(np.linalg.matrix_rank(A + B) <= np.linalg.matrix_rank(A) + np.linalg.matrix_rank(B) for A, B in [(np.outer(rm(4, 1), rm(1, 4)), np.outer(rm(4, 1), rm(1, 4))) for _ in range(20)])))

    # ---------------- 09 linear transformations ----------------
    H(S09, "How do you check that a map T is linear?", r'איך בודקים שהעתקה \(T\) ליניארית?', r'בודקים ש-\(T(au + bv) = aT(u) + bT(v)\) לכל \(u, v\) ולכל סקלרים \(a, b\)',
      r'בדיקה מהירה לשלילה: אם \(T(0) \ne 0\), ההעתקה לא ליניארית.')
    H(S09, "How do you find Im T in practice?", r'איך מוצאים את \(\operatorname{Im}T\) בפועל?', r'\(\operatorname{Im}T =\)<br>\(\operatorname{Span}\{T(b_1), \dots, T(b_n)\}\)<br>עבור בסיס \(b_1, \dots, b_n\) של התחום',
      r'כל \(T(v)\) הוא צירוף של \(T(b_i)\). הם פורשים את התמונה, אבל לא בהכרח בסיס שלה.')
    H(S09, "How do you find ker T in practice?", r'איך מוצאים את \(\ker T\) בפועל?', r'פותרים את המערכת ההומוגנית \([T]x = 0\)',
      'מרחב הפתרונות הוא הגרעין, בקואורדינטות. המימד שלו הוא מספר המשתנים החופשיים.')
    H(S09, "T: V -> W surjective, in terms of the image?", r'\(T: V \to W\) על: התנאי בעזרת התמונה?', r'\(\operatorname{Im}T = W\), כלומר \(\dim\operatorname{Im}T = \dim W\)')
    H(S09, "dim V < dim W: can T: V -> W be surjective?", r'\(T: V \to W\) עם \(\dim V \lt \dim W\): האם \(T\) יכולה להיות על?', 'לא',
      r'\(\dim\operatorname{Im}T \le \dim V \lt \dim W\).')
    H(S09, "What does an injective linear map do to an independent set?", 'מה עושה העתקה ליניארית חח״ע לקבוצה בלתי תלויה?', 'מעבירה אותה לקבוצה בלתי תלויה',
      r'אם \(\sum a_iT(v_i) = 0\) אז \(T(\sum a_iv_i) = 0\), ומכיוון ש-\(T\) חח״ע מקבלים \(\sum a_iv_i = 0\).')
    H(S09, "The map T_A(x) = Ax: its kernel and image?", r'ההעתקה \(T_A(x) = Ax\): מהם הגרעין והתמונה?', r'הגרעין: מרחב הפתרונות של \(Ax = 0\). התמונה: מרחב העמודות של \(A\)',
      'לכן מספר העמודות שווה למימד מרחב הפתרונות ועוד הדרגה.',
      check=lambda: ok(all(A.shape[1] == (A.shape[1] - np.linalg.matrix_rank(A)) + np.linalg.matrix_rank(A) and
                           np.allclose(A @ np.linalg.svd(A)[2][np.linalg.matrix_rank(A):].T, 0, atol=1e-9) for A in [rm(3, 5), rm(4, 4), np.outer(rm(4, 1), rm(1, 3))])))

    # ---------------- 10 eigenvalues ----------------
    H(S10, "Finding eigenvalues and eigenvectors: the steps?", 'מציאת ערכים עצמיים ווקטורים עצמיים: השלבים?', r'פותרים \(\det(A - \lambda I) = 0\), ולכל \(\lambda\) פותרים \((A - \lambda I)v = 0\)',
      'השלב השני הוא מערכת הומוגנית; חייב לצאת בה לפחות משתנה חופשי אחד.')
