# Calculus 1, Nov 22: patterns from homework sheet 1 (c_n .. e_n, Q3-Q5) that Yadin asked to keep.
# Native Hebrew, appended at the END of the deck (existing subdecks only, no ID moves).
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from fractions import Fraction as F
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S03 = "03 Sequences"
S12 = "12 Series"
R = random.Random(2211)


def add(H):
    # ---- 01: reciprocals flip an inequality only between positive numbers ----
    def chk_recip():
        okk = all((F(1, v) <= F(1, u)) for u in range(1, 40) for v in range(u, 40))
        return ok(okk and (-1 < 2) and (1/(-1) < 1/2))          # signs differ: direction did NOT flip
    H(S01, "Taking reciprocals in 0 < u <= v?",
      r'מעבר להופכיים באי-שוויון \(0 \lt u \le v\)?',
      r'\(\frac1v \le \frac1u\): הכיוון מתהפך',
      r'מחלקים את שני הצדדים ב-\(uv \gt 0\). צריך ששני הצדדים יהיו חיוביים: \(-1 \lt 2\), וגם אחרי המעבר \(-1 \lt \frac12\), כלומר הכיוון לא התהפך.',
      check=chk_recip)

    # ---- 03 Sequences ----
    def chk_partial_sub():
        v = [n*(math.sqrt(1 + 1/n) - 1) for n in (10**2, 10**4, 10**6)]
        return ok(abs(v[-1] - 0.5) < 1e-5 and abs(v[0] - 0.5) < 0.01)
    H(S03, "In a limit, may you replace one part by its limit while another part still depends on n?",
      r'בגבול: מותר להחליף חלק מהביטוי בגבול שלו, למשל את \(\frac{4}{n^2}\) ב-\(0\), כשחלק אחר עדיין תלוי ב-\(n\)?',
      r'לא. מציבים רק כשכל החלקים שואפים לגבולות סופיים (אריתמטיקה של גבולות)',
      r'דוגמה: \(n\left(\sqrt{1 + \frac1n} - 1\right)\). הצבה של \(\frac1n = 0\) בתוך השורש נותנת \(n \cdot 0 = 0\), אבל הגבול האמיתי הוא \(\frac12\) (בעזרת הצמוד).',
      check=chk_partial_sub, mistake=True)

    def chk_sum_sw():
        for n in (1, 2, 7, 50, 1000):
            s = sum(1/math.sqrt(n*n + k) for k in range(1, n + 2))
            lo, hi = (n + 1)/math.sqrt(n*n + n + 1), (n + 1)/math.sqrt(n*n + 1)
            if not (lo <= s + 1e-12 and s <= hi + 1e-12): return False
            if n == 1 and not (s > 1*1/math.sqrt(2)): return False         # with n terms instead of n+1 the bound fails
        N = 10**7
        return ok(abs((N + 1)/math.sqrt(N*N + N + 1) - 1) < 1e-6 and abs((N + 1)/math.sqrt(N*N + 1) - 1) < 1e-6)
    H(S03, "Limit of a sum of similar terms, like sum_{k=1}^{n+1} 1/sqrt(n^2+k)?",
      r'גבול של סכום של איברים דומים, כמו \(\displaystyle\sum_{k=1}^{n+1}\frac{1}{\sqrt{n^2 + k}}\)?',
      r'סנדוויץ׳: מספר האיברים כפול האיבר הקטן ביותר \(\le\) הסכום \(\le\) מספר האיברים כפול האיבר הגדול ביותר',
      r'כאן יש \(n + 1\) איברים (לא \(n\)), הקטן הוא \(\frac{1}{\sqrt{n^2 + n + 1}}\) והגדול \(\frac{1}{\sqrt{n^2 + 1}}\). שני החסמים שואפים ל-\(1\).',
      check=chk_sum_sw)

    def chk_recip_lim():
        return ok(abs(1/10**9) < 1e-8 and 10**9 > 1e8)   # 1/n -> 0 while n has no finite limit
    H(S03, "When may you write lim 1/b_n = 1/lim b_n?",
      r'מתי מותר לכתוב \(\lim\frac{1}{b_n} = \frac{1}{\lim b_n}\)?',
      r'רק כשכבר ידוע ש-\(\lim b_n\) קיים ושונה מ-\(0\)',
      r'אחרת מניחים שגבול קיים לפני שהוכיחו אותו: \(\frac1n \to 0\), אבל ל-\(b_n = n\) אין גבול סופי. לכן מוציאים את החזקה \(-1\) רק מהסדרה שאת הגבול שלה כבר יודעים.',
      check=chk_recip_lim, mistake=True)

    def chk_cesaro():
        for a in (lambda k: (-1)**k/math.sqrt(k), lambda k: 5/k, lambda k: 100.0 if k < 50 else 1/k):
            s = 0.0; v = []
            for n in range(1, 200001):
                s += a(n)
                if n in (10**3, 10**5, 2*10**5): v.append(abs(s/n))
            if not (v[-1] < v[0] and v[-1] < 0.05): return False
        eps = 0.01; aa = lambda k: 100.0 if k < 50 else 1/k
        N1 = next(k for k in range(1, 10**6) if all(abs(aa(j)) < eps/2 for j in range(k + 1, k + 2000)))
        head = sum(abs(aa(j)) for j in range(1, N1 + 1))
        for n in (N1 + 10, 10**6):
            tail = sum(abs(aa(j)) for j in range(N1 + 1, n + 1))
            if not tail/n <= (n - N1)/n*eps/2 + 1e-12: return False
        return ok(head/(2*head/eps + 1) < eps/2)
    H(S03, "If a_n -> 0: how do you prove (a_1 + ... + a_n)/n -> 0?",
      r'אם \(a_n \to 0\): איך מוכיחים ש-\(\dfrac{a_1 + \dots + a_n}{n} \to 0\)?',
      r'מפצלים את הסכום ב-\(N_1\): ראש קבוע חלקי \(n\), וזנב שבו כל \(|a_k| \lt \frac\varepsilon2\)',
      r'עובדים עם ערכים מוחלטים מההתחלה (אי-שוויון המשולש). הראש הוא קבוע חלקי \(n\), ולכן קטן מ-\(\frac\varepsilon2\) עבור \(n\) גדול, והזנב קטן מ-\(\frac{n - N_1}{n}\cdot\frac\varepsilon2 \lt \frac\varepsilon2\).',
      check=chk_cesaro)

    def chk_half():
        eps = 0.1; x = lambda n: 1/n; y = lambda n: 3/math.sqrt(n)
        N1 = math.floor(2/eps) + 1; N2 = math.floor((6/eps)**2) + 1; N = max(N1, N2)
        okk = all(x(n) + y(n) < eps for n in range(N + 1, N + 5000))
        bad = any(x(n) + y(n) >= eps for n in range(min(N1, N2) + 1, N))     # max is needed: min is not enough
        return ok(okk and bad)
    H(S03, "Epsilon proof with two parts, each small from a different point on: what do you choose?",
      r'הוכחת גבול לפי ההגדרה כשיש שני חלקים, וכל אחד קטן החל ממקום אחר: מה בוחרים?',
      r'לכל חלק \(\frac\varepsilon2\), ו-\(N = \max\{N_1, N_2\}\)',
      r'עבור \(n \gt N\) שני החלקים קטנים מ-\(\frac\varepsilon2\) בבת אחת, והסכום קטן מ-\(\varepsilon\). עם \(\varepsilon\) לכל חלק מקבלים רק סכום קטן מ-\(2\varepsilon\).',
      check=chk_half)

    def chk_rec():
        g = lambda t: F(1, 3)*t + 1
        a = [F(1, 2)]
        for _ in range(60): a.append(g(a[-1]))
        okk = all(x < F(3, 2) for x in a) and all(a[i + 1] > a[i] for i in range(60)) and g(F(3, 2)) == F(3, 2)
        okk = okk and all(g(t) < F(3, 2) for t in (F(k, 100) for k in range(-300, 150)))   # the step: t < 3/2 => g(t) < 3/2
        return ok(okk and abs(float(a[-1]) - 1.5) < 1e-20)
    H(S03, "Recursive sequence a_(n+1) = g(a_n): how do you prove it is bounded and monotone?",
      r'סדרה רקורסיבית \(a_{n+1} = g(a_n)\): איך מוכיחים שהיא חסומה ומונוטונית?',
      r'באינדוקציה: בסיס \(n = 1\), וצעד שמעביר את התכונה מ-\(a_n\) ל-\(a_{n+1}\) דרך נוסחת הנסיגה',
      r'את החסם מנחשים לפי \(M = g(M)\) או לפי כמה איברים ראשונים. דוגמה: עבור \(a_{n+1} = \frac13 a_n + 1\), אם \(a_n \lt \frac32\) אז \(a_{n+1} \lt \frac12 + 1 = \frac32\).',
      check=chk_rec)

    # ---- 12 Series ----
    def chk_tel():
        okk = True
        for a, b, d in ((5, -4, 5), (2, 1, 2), (1, 0, 1), (3, 2, 7)):
            for n in range(1, 30):
                if (an := a*n + b) == 0 or an + d == 0: continue
                okk &= F(1, an*(an + d)) == F(1, d)*(F(1, an) - F(1, an + d))
        s = sum(F(1, (5*k - 4)*(5*k + 1)) for k in range(1, 41))
        return ok(okk and s == F(1, 5) - F(1, 5)*F(1, 5*40 + 1))
    H(S12, "Telescoping split of 1/((an+b)(an+b+d))?",
      r'פירוק של \(\dfrac{1}{(an + b)(an + b + d)}\) להפרש של שברים, \(d \ne 0\)?',
      r'\(\dfrac1d\left(\dfrac{1}{an + b} - \dfrac{1}{an + b + d}\right)\)',
      r'במכנה משותף המונה של ההפרש הוא \(d\), ולכן מחלקים ב-\(d\); בודקים בהצבה של \(n = 1\). דוגמה: \(\frac{1}{(5k - 4)(5k + 1)} = \frac15\left(\frac{1}{5k - 4} - \frac{1}{5k + 1}\right)\), וכאן \(d = a = 5\), ולכן הסכום טלסקופי.',
      check=chk_tel)
