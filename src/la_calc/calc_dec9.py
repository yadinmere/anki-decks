# Calculus 1, Dec 9: the limit definitions for every combination of x -> (x0, inf, -inf) and f -> (L, inf, -inf).
# Yadin wrote out all 9 cases (Cauchy and Heine); the deck had only 4 of the 18. Instead of 14 near-identical cards
# he chose building blocks: the "x part" for each of the three places, the missing "f part" (-inf), and one Heine
# template. (L and +inf for f already exist: cards "epsilon-delta definition" and "lim f = inf: the definition?".)
# Native Hebrew, appended at the END of the deck, existing subdeck 04 only.
import math
from fractions import Fraction as F
from helpers import ok

S04 = "04 Limits of functions"


def add(H):
    def chk_x0():
        # f = 1/x^2 at x0 = 0: delta = 1/sqrt(M) works on the punctured neighbourhood; f(0) is irrelevant
        for M in (0.5, 1, 10, 1e4):
            d = 1/math.sqrt(M)
            ok(all(1/(x*x) > M for k in range(1, 400) for x in (d*k/401, -d*k/401)))
        return True
    H(S04, "Limit definition: the part for x -> x0?",
      r'בהגדרת קושי של גבול כאשר \(x \to x_0\): מה החלק שמתאר את \(x\)?',
      r'קיים \(\delta \gt 0\) כך שלכל \(x\) עם <br>\(0 \lt |x - x_0| \lt \delta\)',
      r'כל הגדרה מורכבת משני חלקים: החלק של \(x\) והחלק של מה ש-\(f\) שואפת אליו. מצרפים כל חלק של \(x\) לכל חלק של \(f\).',
      check=chk_x0)

    def chk_inf():
        # f = 1/x -> 0 as x -> inf: N = 1/eps works for every x > N (real x, N need not be an integer)
        for eps in (0.7, 0.1, 1e-3):
            N = 1/eps
            ok(all(abs(1/x) < eps for x in (N + 0.001, N*1.5, N*10, N + 1e6)))
        return True
    H(S04, "Limit definition: the part for x -> infinity?",
      r'בהגדרת קושי של גבול כאשר \(x \to \infty\): מה החלק שמתאר את \(x\)?',
      r'קיים \(N \gt 0\) כך שלכל \(x \gt N\)',
      r'במקום \(\delta\) קטן יש \(N\) גדול: \(x\) קרוב לאינסוף פירושו גדול מספיק. כאן \(x\) ממשי, ולא רק טבעי כמו בסדרה.',
      check=chk_inf)

    def chk_minf():
        # e^x -> 0 as x -> -inf: N = ln(1/eps) works for every x < -N; and x < -N is the same as x < m with m = -N
        for eps in (0.5, 0.1, 1e-4):
            N = math.log(1/eps)
            ok(all(math.exp(x) < eps for x in (-N - 0.001, -2*N - 1, -N - 50)))
        return ok(all((x < -N) == (x < m) for N in (0.5, 3, 40) for m in (-N,) for x in (-100, -N - 1, -N, 0, 5)))
    H(S04, "Limit definition: the part for x -> -infinity?",
      r'בהגדרת קושי של גבול כאשר \(x \to -\infty\): מה החלק שמתאר את \(x\)?',
      r'קיים \(N \gt 0\) כך שלכל \(x \lt -N\)',
      r'באופן שקול כותבים \(x \lt m\) עם \(m \lt 0\), כמו בסיכום של לנדסמן: זה אותו תנאי עם \(m = -N\).',
      check=chk_minf)

    def chk_fminf():
        # f = -1/x^2 at 0: for every m < 0, delta = 1/sqrt(-m) gives f(x) < m on the punctured neighbourhood
        for m in (-0.5, -1, -10, -1e4):
            d = 1/math.sqrt(-m)
            ok(all(-1/(x*x) < m for k in range(1, 400) for x in (d*k/401, -d*k/401)))
        return True
    H(S04, "Limit definition: the part for f -> -infinity?",
      r'בהגדרת קושי של גבול: מה החלק שמתאר \(f \to -\infty\)?',
      r'לכל \(m \lt 0\) קיים (החלק של \(x\)) כך ש-\(f(x) \lt m\)',
      r'הפונקציה יורדת מתחת לכל רצפה שלילית. זו ההגדרה של \(f \to \infty\) כשמחליפים כל \(f(x) \gt M\) ב-\(f(x) \lt m\).',
      check=chk_fminf)

    def chk_heine():
        # 1/x at 0 has no limit: x_n = 1/n and y_n = -1/n give +inf and -inf; e^x as x -> -inf along x_n = -n gives 0
        ok(all(1/F(1, n) == n and 1/F(-1, n) == -n for n in range(1, 200)))
        return ok(all(math.exp(-n) < 1/n for n in range(1, 200)))
    H(S04, "Heine definition for every kind of limit?",
      r'הגדרת היינה ל-\(\displaystyle\lim_{x\to a} f(x) = b\), כאשר כל אחד מ-\(a\) ו-\(b\) הוא מספר או אינסוף עם סימן?',
      r'לכל סדרה \(x_n \to a\) מתקיים \(f(x_n) \to b\) <br>כש-\(a\) מספר דורשים גם \(x_n \ne a\)',
      r'הדרישה \(x_n \ne a\) באה מהסביבה המנוקבת: הערך בנקודה עצמה לא משנה. כש-\(a\) אינסוף אין נקודה להוציא.',
      check=chk_heine)
