# Calculus 1, Dec 8: methods and mistakes from a day of practice for the sequences quiz (epsilon-N proofs of
# products and squares, proofs of a_n -> infinity, a Cauchy bound, the b_n/a_n trick from quiz 2025).
# Yadin chose these 10 from a list of 12 (he left out "multiplying by a constant above 1 inside a chain" and
# "a double root: (t-1)^2 > 0 for t != 1"). All general; the examples are not homework answers.
# Native Hebrew, appended at the END of the deck, existing subdecks only.
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from fractions import Fraction as F
import sympy as sp
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S03 = "03 Sequences"
S10 = "10 Cauchy sequences, limsup, uniform continuity (check syllabus)"
R = random.Random(1208)
GRID = [F(k, 4) for k in range(-12, 13)]


def add(H):
    # ---------------- 01 ----------------
    def chk_abs():
        # c|a| = |ca| for EVERY a  <=>  c >= 0
        return ok(all(all(c*abs(a) == abs(c*a) for a in GRID) == (c >= 0) for c in GRID))
    H(S01, "When is c|a| = |ca| for every a?",
      r'מתי \(c\,|a| = |c\,a|\) לכל \(a\)?',
      r'בדיוק כאשר \(c \ge 0\)',
      r'אז \(c = |c|\), ולכן \(c\,|a| = |c|\,|a| = |ca|\). כש-\(c\) שלילי צד שמאל שלילי: \(-2\cdot|3| = -6\) אבל \(|-2\cdot3| = 6\).',
      mistake=True, check=chk_abs)

    def chk_cubes():
        x, y = sp.symbols('x y')
        return ok(sp.expand((x - y)*(x**2 + x*y + y**2) - (x**3 - y**3)) == 0)
    H(S01, "Difference of cubes?",
      r'פירוק של \(x^3 - y^3\)?',
      r'\(x^3 - y^3\) <br>\(= (x - y)(x^2 + xy + y^2)\)',
      r'בפתיחת הסוגריים האיברים האמצעיים מצטמצמים. כך מוציאים את \(x - y\) כגורם, למשל כדי להוכיח ש-\(a_n^3 \to a^3\) או בצמוד לשורש שלישי.',
      check=chk_cubes)

    # ---------------- 03 ----------------
    def chk_prod():
        an, bn, a, b = sp.symbols('a_n b_n a b')
        ok(sp.expand(an*(bn - b) + b*(an - a) - (an*bn - a*b)) == 0)
        # the chain with the chosen epsilons gives < eps (random instances satisfying the two conditions)
        for _ in range(4000):
            eps = R.uniform(1e-3, 3); M = R.uniform(0.1, 20); bb = R.uniform(-15, 15); aa = R.uniform(-M, M)
            an_ = R.uniform(-M, M); bn_ = bb + R.uniform(-1, 1)*eps/(2*M)*0.999
            if abs(an_ - aa) >= eps/(2*(abs(bb) + 1)): an_ = aa + R.uniform(-1, 1)*eps/(2*(abs(bb) + 1))*0.999
            if abs(an_) > M: continue
            ok(abs(an_*bn_ - aa*bb) < eps)
        return True
    H(S03, "Product of limits by the definition: how to start?",
      r'איך מוכיחים לפי ההגדרה ש-\(a_n \to a\) ו-\(b_n \to b\) גוררים \(a_nb_n \to ab\)?',
      r'מוסיפים ומחסירים \(a_nb\): <br>\(a_nb_n - ab\) <br>\(= a_n(b_n - b) + b(a_n - a)\)',
      r'חוסמים \(|a_n| \le M\) עם \(M \gt 0\), ובוחרים \(\frac{\varepsilon}{2M}\) בהגדרה של \(b_n \to b\) ואת \(\frac{\varepsilon}{2(|b| + 1)}\) בהגדרה של \(a_n \to a\). כך, גם כש-\(b = 0\), כל חלק קטן מחצי אפסילון.',
      check=chk_prod)

    def chk_sq():
        an, L = sp.symbols('a_n L')
        ok(sp.expand((an - L)*(an + L) - (an**2 - L**2)) == 0)
        for _ in range(4000):
            eps = R.uniform(1e-3, 3); M = R.uniform(0.1, 20); LL = R.uniform(-M, M)
            an_ = LL + R.uniform(-1, 1)*eps/(M + abs(LL))*0.999
            if abs(an_) > M: continue
            ok(abs(an_ + LL) <= M + abs(LL) and abs(an_**2 - LL**2) < eps)
        return True
    H(S03, "Square of a limit by the definition: how?",
      r'איך מוכיחים לפי ההגדרה ש-\(a_n \to L\) גורר \(a_n^2 \to L^2\)?',
      r'\(|a_n^2 - L^2| = |a_n - L|\,|a_n + L|\), וחוסמים <br>\(|a_n + L| \le M + |L|\)',
      r'כאן \(M \gt 0\) חוסם את \(|a_n|\), כי סדרה מתכנסת חסומה. בוחרים בהגדרה של \(a_n \to L\) את \(\frac{\varepsilon}{M + |L|}\), ואז המכפלה קטנה מ-\(\varepsilon\).',
      check=chk_sq)

    def chk_sup():
        seq = [F(-5)]*10
        return ok(max(seq) == -5 and not all(abs(t) <= max(seq) for t in seq) and all(abs(t) <= max(abs(s) for s in seq) + 1 for t in seq))
    H(S03, "A bound on |a_n|: does sup a_n do it?",
      r'בהוכחה צריך חסם על \(|a_n|\): האם \(\sup a_n\) מתאים?',
      r'לא: \(\sup a_n\) חוסם רק את \(a_n\) מלמעלה. צריך \(M \gt 0\) עם \(|a_n| \le M\)',
      r'דוגמה: אם \(a_n = -5\) לכל \(n\), אז \(\sup a_n = -5\) אבל \(|a_n| = 5\). אפשר לקחת \(M = \sup|a_n| + 1\).',
      mistake=True, check=chk_sup)

    def chk_inf():
        ok(all(n - math.sqrt(n) >= math.sqrt(n) for n in range(4, 20000)))
        for M in (0.3, 1, 1.5, 2.7, 10, 37.2, 500):
            N = max(4, math.floor(M**2) + 1)
            ok(all(n - math.sqrt(n) > M for n in range(N, N + 5000)))
        return ok(not (3 - math.sqrt(3) >= math.sqrt(3)))   # the bound really needs n >= 4
    H(S03, "Proving a_n -> infinity by the definition: the method?",
      r'איך מוכיחים לפי ההגדרה ש-\(a_n \to \infty\)?',
      r'חוסמים \(a_n \ge b_n\) בביטוי פשוט, ובוחרים \(N\) טבעי כך ש-\(b_n \gt M\) לכל \(n \ge N\)',
      r'אם החסם נכון רק החל מ-\(n_0\), לוקחים \(N\) שהוא גם לפחות \(n_0\). דוגמה: \(n - \sqrt n \ge \sqrt n\) כש-\(n \ge 4\), ולכן \(N = \max\{4, [M^2] + 1\}\).',
      check=chk_inf)

    def chk_frac():
        ok(all(n*n/(2 + math.cos(n)) >= n*n/3 for n in range(1, 5000)))
        ok(any(n*n/(2 + math.cos(n)) < n*n/2 for n in range(1, 50)))   # replacing by 2 is NOT a lower bound
        return ok(all(n*n/(n + 1) >= n/2 for n in range(1, 5000)))
    H(S03, "A lower bound for a positive fraction with a varying denominator?",
      r'חסם מלמטה לשבר חיובי שהמכנה שלו משתנה, כמו \(\frac{n^2}{2 + \cos n}\)?',
      r'מחליפים את המכנה בערך הגדול ביותר שלו: <br>\(\frac{n^2}{2 + \cos n} \ge \frac{n^2}{3}\)',
      r'מכנה גדול יותר נותן שבר קטן יותר כשהמונה חיובי. החלפה בערך הקטן ביותר של המכנה נותנת חסם מלמעלה, וזו טעות נפוצה.',
      check=chk_frac)

    def chk_cesaro():
        for _ in range(300):
            M = R.uniform(0.5, 30); N = R.randint(1, 40)
            head = [R.uniform(-100, 100) for _ in range(N - 1)]
            S = sum(head); tail_n = 2*(N - 1) - S/M
            n = max(N, math.floor(tail_n) + 1)
            seq = head + [2*M + R.uniform(1e-6, 5) for _ in range(n - N + 1)]
            ok(sum(seq)/n > M)
        return True
    H(S03, "a_n -> infinity: how to prove the average -> infinity?",
      r'אם \(a_n \to \infty\): איך מוכיחים ש-\(\frac{a_1 + \dots + a_n}{n} \to \infty\)?',
      r'מפעילים את הנתון עם \(2M\), מפצלים את הסכום ב-\(N\), ומראים שהממוצע גדול מ-\(M\) החל ממקום מסוים',
      r'הזנב נותן בערך \(2M\), והשאר הוא קבוע חלקי \(n\) ושואף ל-\(0\). העודף של \(M\) בולע אותו, ועם \(M\) עצמו מקבלים רק \(M\) פחות משהו קטן.',
      check=chk_cesaro)

    def chk_ratio():
        for _ in range(3000):
            a = [R.uniform(0.2, 5) for _ in range(6)]; b = [R.uniform(-5, 5)]
            for k in range(5): b.append(b[-1]*a[k + 1]/a[k] + R.uniform(0, 2))
            ok(all(b[k + 1]/a[k + 1] >= b[k]/a[k] - 1e-12 for k in range(5)))
        bb = [1 + F(1, n) for n in range(1, 20)]          # a_n = b_n = 1 + 1/n: condition holds, b_n decreases
        return ok(all(bb[k + 1] >= bb[k]*bb[k + 1]/bb[k] for k in range(18)) and all(bb[k + 1] < bb[k] for k in range(18)))
    H(S03, "Given a_n > 0 and b_{n+1} >= b_n a_{n+1}/a_n: which sequence increases?",
      r'נתון \(a_n \gt 0\) ו-\(b_{n+1} \ge b_n\frac{a_{n+1}}{a_n}\): איזו סדרה עולה?',
      r'\(\frac{b_n}{a_n}\): מחלקים ב-\(a_{n+1} \gt 0\) ומקבלים <br>\(\frac{b_{n+1}}{a_{n+1}} \ge \frac{b_n}{a_n}\)',
      r'הסדרה \(b_n\) עצמה לא בהכרח עולה: עבור \(a_n = b_n = 1 + \frac1n\) התנאי מתקיים והיא יורדת. אם \(\frac{b_n}{a_n}\) וגם \(a_n\) מתכנסות, \(b_n = \frac{b_n}{a_n}\cdot a_n\) מתכנסת כמכפלה.',
      check=chk_ratio)

    # ---------------- 10 ----------------
    def chk_cauchy():
        ok(all(abs(F(1, n) - F(1, m)) < F(1, n) for n in range(1, 60) for m in range(n + 1, n + 60)))
        return ok(all(F(1, n) - F(1, n + 1) <= F(1, n) - F(1, m) for n in range(1, 60) for m in range(n + 1, n + 60)))
    H(S10, "Cauchy proof: bounding |1/n - 1/m| for m > n?",
      r'בהוכחת קושי: איך חוסמים את \(\left|\frac1n - \frac1m\right|\) כאשר \(m \gt n\)?',
      r'\(\frac1n - \frac1m \lt \frac1n\): מורידים את האיבר החיובי שמוחסר',
      r'החסם לא תלוי ב-\(m\), וזה מה שקריטריון קושי דורש. הצבה של \(m = n + 1\) נותנת את ההפרש הקטן ביותר, ולכן היא לא חוסמת מלמעלה.',
      check=chk_cauchy)
