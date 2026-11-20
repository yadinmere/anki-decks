# Linear Algebra 1: cards added on 20 Nov 2026 after checking the deck against
# (a) the official BGU syllabus of 201.1.9511 "Linear Algebra for EE 1" (fields and complex numbers,
#     linear systems, vector spaces/basis/dimension, matrix algebra, inverse, determinant, Cramer,
#     linear maps: kernel, image, matrix representation), and
# (b) Shachar Ovadia's summary book (BGU EE shared Drive), chapters inside that syllabus only.
# Written directly in Hebrew. The first string after the subdeck is an English front, used ONLY for the note ID.
import cmath, math, random
import numpy as np
import sympy as sp
from helpers import ok
from la_new import C02, S04, S05, S07

rnd = random.Random(11)
def rm(n): return np.array([[rnd.randint(-3, 3) for _ in range(n)] for _ in range(n)], dtype=float)

def _elem_check():
    A = rm(3)
    I = np.eye(3)
    E1 = I[[1, 0, 2]]                                   # swap rows 0,1
    E2 = I.copy(); E2[2] *= 5                           # row 2 times 5
    E3 = I.copy(); E3[0] += 4*I[2]                      # row 0 += 4*row 2
    B1 = A[[1, 0, 2]]
    B2 = A.copy(); B2[2] *= 5
    B3 = A.copy(); B3[0] += 4*A[2]
    return np.allclose(E1 @ A, B1) and np.allclose(E2 @ A, B2) and np.allclose(E3 @ A, B3)

def _adj_check():
    for n in (2, 3, 4):
        for _ in range(5):
            M = sp.Matrix(n, n, lambda i, j: rnd.randint(-3, 3))
            if sp.simplify(M.adjugate().det() - M.det()**(n - 1)) != 0: return False
    M = sp.Matrix([[1, 2, 3], [2, 4, 6], [0, 1, 1]])          # singular case too
    return M.det() == 0 and M.adjugate().det() == 0

def _arg_check():
    for _ in range(20):
        z = complex(rnd.uniform(-3, 3), rnd.uniform(-3, 3))
        r, th = abs(z), cmath.phase(z)
        if abs(r*cmath.exp(1j*th) - z) > 1e-12 or abs(r*cmath.exp(1j*(th + 2*math.pi)) - z) > 1e-12: return False
    return True

def add(H):
    H(C02, "Argument of a complex number?", r'ארגומנט של מספר מרוכב \(z \ne 0\)?',
      r'הזווית \(\theta\) בין החלק החיובי של הציר הממשי לבין הקטע מהראשית אל \(z\)',
      r'הוא נקבע עד כדי כפולה של \(2\pi\). בהצגה הקוטבית \(z = re^{i\theta}\) הוא ה-\(\theta\), ו-\(r = |z|\).',
      check=lambda: ok(_arg_check()))
    H(S04, "Identity matrix I?", r'מטריצת היחידה \(I\)?',
      r'מטריצה ריבועית עם \(1\) על האלכסון ו-\(0\) בכל מקום אחר',
      r'לכל \(A\) מהגודל המתאים \(AI = IA = A\), כמו \(1\) בכפל מספרים. כפולה \(cI\) נקראת מטריצה סקלרית.',
      check=lambda: ok(all(np.allclose(A @ np.eye(3), A) and np.allclose(np.eye(3) @ A, A) for A in [rm(3) for _ in range(5)])))
    H(S04, "Elementary matrix E times A?", r'מטריצה אלמנטרית \(E\) כפול \(A\): מה מקבלים?',
      r'את \(A\) אחרי אותה פעולת שורה שיצרה את \(E\) מתוך \(I\)',
      r'לכן כל דירוג הוא כפל משמאל במטריצות אלמנטריות. זו הסיבה שדירוג של \((A \mid I)\) נותן את \(A^{-1}\).',
      check=lambda: ok(_elem_check()))
    H(S05, "det(adj A) for an n x n matrix?", r'\(\det(\operatorname{adj}A)\) עבור \(A\) מגודל \(n\times n\)?',
      r'\((\det A)^{n-1}\)',
      r'לוקחים \(\det\) של שני האגפים ב-\(A\cdot\operatorname{adj}A = \det(A)\,I\). בחלק מהספרים \(\operatorname{adj}A\) נקראת "המטריצה הצמודה".',
      check=lambda: ok(_adj_check()))
    H(S07, "Span(S) versus the subspaces that contain S?", r'\(\operatorname{Span}(S)\) לעומת תתי-המרחבים שמכילים את \(S\)?',
      r'\(\operatorname{Span}(S)\) הוא תת-מרחב, והקטן ביותר שמכיל את \(S\)',
      r'תת-מרחב סגור לחיבור ולכפל בסקלר. לכן כל תת-מרחב שמכיל את \(S\) מכיל גם את כל הצירופים הליניאריים שלה.')
