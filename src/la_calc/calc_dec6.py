# Calculus 1, Dec 6: a read-through of the whole deck found symbols that no card explained (the quantifiers,
# not, implies, in, subset, the number sets, the absolute value itself, max, the growth-order sign, sign(x)),
# and a few methods Yadin used on homework sheet 2 that no card taught (the non-negative root, the limit of a
# root of a sum of powers, partial limits by splitting the indices, a Cauchy bound that does not depend on p,
# the irrationality of e). All general; none gives a homework answer, and the examples are not the homework's.
# Native Hebrew, appended at the END of the deck, existing subdecks only.
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from fractions import Fraction as F
import sympy as sp
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S02 = "02 Real numbers, sup and inf"
S03 = "03 Sequences"
S10 = "10 Cauchy sequences, limsup, uniform continuity (check syllabus)"
S12 = "12 Series"
R = random.Random(1206)


def add(H):
    # ---------------- 01: notation ----------------
    H(S01, "Symbol: what does the universal quantifier mean?",
      r'מה פירוש הסימן \(\forall\)?',
      r'"לכל": \(\forall x\ P(x)\) אומר ש-\(P(x)\) נכון לכל \(x\)',
      r'כדי להפריך טענה עם \(\forall\) מספיק \(x\) אחד שעבורו \(P(x)\) לא נכון.')

    H(S01, "Symbol: what does the existential quantifier mean?",
      r'מה פירוש הסימן \(\exists\)?',
      r'"קיים": \(\exists x\ P(x)\) אומר שיש לפחות \(x\) אחד שעבורו \(P(x)\) נכון',
      r'כדי להוכיח טענה עם \(\exists\) מספיק למצוא \(x\) אחד. כדי להפריך אותה צריך להראות שאף \(x\) לא מתאים.')

    def chk_neg():
        vals = [F(k, 3) for k in range(-9, 10)]
        return ok(all((not (a < b)) == (a >= b) for a in vals for b in vals))
    H(S01, "Symbol: what does the negation sign mean?",
      r'מה פירוש הסימן \(\neg P\)?',
      r'"לא \(P\)": \(\neg P\) נכון בדיוק כאשר \(P\) לא נכון',
      r'דוגמה: השלילה של \(a \lt b\) היא \(a \ge b\).', check=chk_neg)

    H(S01, "Symbol: what does the implication arrow mean?",
      r'מה פירוש \(A \Rightarrow B\)?',
      r'"אם \(A\) אז \(B\)": \(A\) גורר את \(B\)',
      r'הגרירה נכשלת רק כש-\(A\) נכון ו-\(B\) לא נכון. אם \(A\) לא נכון, היא נחשבת נכונה.')

    H(S01, "Symbol: what does the element-of sign mean?",
      r'מה פירוש \(x \in A\)?',
      r'\(x\) שייך לקבוצה \(A\), כלומר הוא אחד האיברים שלה',
      r'דוגמה: \(3 \in \{1, 2, 3\}\), אבל \(5\) לא שייך לקבוצה הזאת.')

    def chk_subset():
        A, B = {1, 2}, {1, 2, 3}
        return ok(A <= B and B <= B and not (B <= A) and (A <= B and B <= A) == (A == B))
    H(S01, "Symbol: what does the subset sign mean?",
      r'מה פירוש \(A \subseteq B\)?',
      r'כל איבר של \(A\) שייך גם ל-\(B\)',
      r'מותר ש-\(A = B\). כדי להוכיח ש-\(A = B\) מוכיחים \(A \subseteq B\) וגם \(B \subseteq A\).', check=chk_subset)

    H(S01, "Symbols: the standard number sets?",
      r'מה מסמנים \(\mathbb N, \mathbb Z, \mathbb Q, \mathbb R\)?',
      r'\(\mathbb N\): הטבעיים<br>\(\mathbb Z\): השלמים<br>\(\mathbb Q\): הרציונליים (שברים)<br>\(\mathbb R\): הממשיים',
      r'כל קבוצה מוכלת בבאה אחריה: \(\mathbb N \subseteq \mathbb Z \subseteq \mathbb Q \subseteq \mathbb R\).')

    def chk_abs():
        vals = [F(k, 4) for k in range(-40, 41)]
        return ok(all(abs(v) == (v if v >= 0 else -v) and abs(v) >= 0 for v in vals))
    H(S01, "Definition of the absolute value |x|?",
      r'הגדרת הערך המוחלט \(|x|\)?',
      r'\(|x| = x\) כאשר \(x \ge 0\)<br>\(|x| = -x\) כאשר \(x \lt 0\)',
      r'זה המרחק של \(x\) מ-\(0\) על הישר, ולכן הוא אף פעם לא שלילי.', check=chk_abs)

    def chk_max():
        N1, N2 = 7, 12
        N = max(N1, N2)
        return ok(N >= N1 and N >= N2 and max(5, 5) == 5)
    H(S01, "Symbol: what does max{a, b} mean?",
      r'מה פירוש \(\max\{a, b\}\)?',
      r'הגדול מבין \(a\) ו-\(b\) (ואם הם שווים, הערך המשותף)',
      r'דוגמה: \(N = \max\{N_1, N_2\}\) מקיים \(N \ge N_1\) וגם \(N \ge N_2\), ולכן מתאים לשני התנאים.', check=chk_max)

    # ---------------- 01: roots and absolute values ----------------
    def chk_root():
        okk = True
        for x in (F(1), F(4), F(9), F(25, 4), F(2)):
            r = sp.sqrt(sp.Rational(x.numerator, x.denominator))
            okk &= r >= 0 and r**2 == sp.Rational(x.numerator, x.denominator)
            okk &= all(t >= 0 or t**2 == r**2 for t in (r, -r)) and sum(1 for t in (r, -r) if t >= 0) == 1
        return ok(okk and sp.sqrt(4) == 2)
    H(S01, "Which of the two solutions of t^2 = x is the square root?",
      r'\(\sqrt{x}\) עבור \(x \gt 0\): איזה משני הפתרונות של \(t^2 = x\) הוא?',
      r'האי-שלילי: \(\sqrt{4} = 2\), ולא \(-2\)',
      r'הגדרה: \(\sqrt{x}\) הוא המספר האי-שלילי היחיד שריבועו \(x\). כשצריך את שני הפתרונות של \(t^2 = x\), כותבים \(\sqrt{x}\) וגם \(-\sqrt{x}\).',
      check=chk_root)

    def chk_sqrt_sq():
        xs = [F(k, 2) for k in range(-12, 13)]
        okk = all(sp.sqrt(sp.Rational(x.numerator, x.denominator)**2) == abs(sp.Rational(x.numerator, x.denominator)) for x in xs)
        okk &= any(sp.sqrt(sp.Rational(x.numerator, x.denominator)**2) != sp.Rational(x.numerator, x.denominator) for x in xs)  # fails for x < 0
        return ok(okk and sp.sqrt((-3)**2) == 3)
    H(S01, "Is sqrt(x^2) equal to x?",
      r'\(\sqrt{x^2} = \;?\)',
      r'\(|x|\), ולא \(x\)',
      r'כש-\(x \lt 0\), למשל \(x = -3\), מקבלים \(\sqrt{9} = 3\), שזה \(|x|\) ולא \(x\). רק כש-\(x \ge 0\) מתקיים \(\sqrt{x^2} = x\).',
      check=chk_sqrt_sq, mistake=True)

    def chk_abs_diff():
        vals = [F(k, 2) for k in range(-10, 11)]
        okk = all(abs(a - b) <= abs(a) + abs(b) for a in vals for b in vals)
        okk &= all((abs(a - b) == abs(a) + abs(b)) == (a * b <= 0) for a in vals for b in vals)
        return ok(okk)
    H(S01, "How does |a - b| compare with |a| + |b|?",
      r'\(|a - b|\) לעומת \(|a| + |b|\): מה היחס?',
      r'\(|a - b| \le |a| + |b|\), עם שוויון כאשר \(ab \le 0\)',
      r'זה אי-שוויון המשולש עם \(-b\) במקום \(b\), כי \(|-b| = |b|\). מינוס בתוך הערך המוחלט לא הופך את כיוון האי-שוויון.',
      check=chk_abs_diff, mistake=True)

    # ---------------- 02 ----------------
    def chk_sign():
        sg = lambda x: 1 if x > 0 else (0 if x == 0 else -1)
        return ok(all(sg(F(k, 3)) == sp.sign(sp.Rational(k, 3)) for k in range(-9, 10)))
    H(S02, "The sign function sign(x)?",
      r'מהי פונקציית הסימן \(\text{sign}(x)\)?',
      r'\(1\) כש-\(x \gt 0\)<br>\(0\) כש-\(x = 0\)<br>\(-1\) כש-\(x \lt 0\)',
      r'היא קוראת רק את סימן המספר: מקבלת בדיוק שלושה ערכים אפשריים, \(-1\), \(0\) ו-\(1\).', check=chk_sign)

    # ---------------- 03 Sequences ----------------
    H(S03, "What does a_n << b_n mean?",
      r'מה פירוש \(a_n \ll b_n\) כאשר \(n \to \infty\)?',
      r'\(\frac{a_n}{b_n} \to 0\), כש-\(b_n \ne 0\): \(a_n\) זניחה לעומת \(b_n\)',
      r'דוגמה: \(\frac{n}{2^n} \to 0\), ולכן \(n \ll 2^n\). זה הסימן שבו כתוב סדר הגודל של קצב הגידול.',
      check=lambda: ok(sp.limit(sp.Symbol('n', positive=True) / 2**sp.Symbol('n', positive=True), sp.Symbol('n', positive=True), sp.oo) == 0))

    def chk_maxroot():
        okk = True
        for _ in range(60):
            k = R.randint(1, 5)
            a = [R.randint(0, 9) for _ in range(k)]
            M = max(a)
            if M == 0: continue
            n = 3000
            # (sum a_i^n)^(1/n) = M * (sum (a_i/M)^n)^(1/n), computed without overflow
            val = M * math.exp(math.log(sum((x / M)**n for x in a)) / n)
            okk &= M <= val + 1e-12 and val <= M * k**(1 / n) + 1e-12 and abs(val - M) < 0.01 * M
        return ok(okk)
    H(S03, "Limit of the n-th root of a sum of n-th powers of k fixed numbers?",
      r'\(\sqrt[n]{a_1^n + \dots + a_k^n}\) כאשר \(k\) קבוע ו-\(a_i \ge 0\) קבועים: מה הגבול?',
      r'\(M = \max\{a_1, \dots, a_k\}\)',
      r'סנדוויץ׳: הסכום גדול מ-\(M^n\) וקטן מ-\(kM^n\), ולכן השורש בין \(M\) ל-\(\sqrt[n]{k}\,M\), ושניהם שואפים ל-\(M\).',
      check=chk_maxroot)

    def chk_partial():
        okk = True
        for _ in range(40):
            per = R.randint(2, 5)
            c = [R.randint(-4, 4) for _ in range(per)]
            a = lambda n: c[n % per] + 1 / n
            far = [a(n) for n in range(10**5, 10**5 + 10 * per)]
            pts = {round(v) for v in far}
            okk &= pts == set(c)                       # the accumulation points are exactly the values c_j
        alt = lambda n: (-1)**n * (1 + 1 / n)
        okk &= abs(alt(10**6) - 1) < 1e-5 and abs(alt(10**6 + 1) + 1) < 1e-5
        return ok(okk)
    H(S03, "How do you find the set of all partial limits of a sequence?",
      r'איך מוצאים את כל הגבולות החלקיים של סדרה?',
      r'מכסים את כל האינדקסים במספר סופי של תת-סדרות מתכנסות; הגבולות שלהן הם כל הגבולות החלקיים',
      r'כל תת-סדרה מכילה אינסוף איברים מאחת התת-סדרות האלה, ולכן גבולה הוא אחד מהגבולות שלהן. דוגמה: \((-1)^n\left(1 + \frac1n\right)\): בזוגיים הגבול הוא \(1\), באי-זוגיים הגבול הוא \(-1\), והקבוצה היא \(\{1, -1\}\).',
      check=chk_partial)

    # ---------------- 10 Cauchy ----------------
    def chk_geo_tail():
        q = sp.Symbol('q'); n = sp.Symbol('n'); p = sp.Symbol('p')
        k = sp.Symbol('k', integer=True)
        okk = True
        for qv in (F(1, 7), F(1, 3), F(9, 10)):
            for nv in (0, 1, 5, 20):
                for pv in (1, 2, 10, 80):
                    s = sum(qv**(nv + j) for j in range(1, pv + 1))
                    okk &= s == qv**(nv + 1) * (1 - qv**pv) / (1 - qv) and s < qv**(nv + 1) / (1 - qv)
        return ok(okk)
    H(S10, "A bound on q^{n+1} + ... + q^{n+p} that does not depend on p?",
      r'חסם על \(q^{n+1} + \dots + q^{n+p}\) כאשר \(0 \lt q \lt 1\), שלא תלוי ב-\(p\)?',
      r'\(\dfrac{q^{n+1}}{1-q}\)',
      r'לפי נוסחת הסכום ההנדסי הסכום שווה ל-\(\frac{q^{n+1}(1-q^p)}{1-q}\), וזה קטן מהחסם לכל \(p\). חסם שלא תלוי ב-\(p\) הוא מה שקריטריון קושי דורש.',
      check=chk_geo_tail)

    def chk_p_dep():
        eps = F(1, 100)
        n = 30
        # p / 2^n is above eps once p is large, so it can never give "< eps for every p"; the p-free bound 2 * 2^-(n+1) does
        okk = any(F(p, 2**n) >= eps for p in (10**8, 10**9, 10**10))
        okk &= all(F(p, 2**n) < eps for p in (1, 2, 10))                # ...although it is small for small p
        okk &= F(1, 2**n) < eps                                            # a bound without p can stay below eps
        return ok(okk)
    H(S10, "In the Cauchy criterion, may the bound on |a_n - a_{n+p}| depend on p?",
      r'בקריטריון קושי לסדרה: האם החסם על \(|a_n - a_{n+p}|\) יכול להיות תלוי ב-\(p\)?',
      r'לא: \(N\) תלוי רק ב-\(\varepsilon\), והחסם צריך להתאים לכל \(p\) בבת אחת',
      r'חסם כמו \(\frac{p}{2^n}\) גדל עם \(p\), ולכן לכל \(n\) יש \(p\) שמפר אותו. זה מה שקורה כשחוסמים \(p\) איברים ב-\(p\) כפול האיבר הגדול.',
      check=chk_p_dep, mistake=True)

    # ---------------- 12 Series ----------------
    def chk_e_irr():
        import mpmath as mp
        mp.mp.dps = 120
        okk = True
        for n in range(1, 40):
            Sn = sum(mp.mpf(1) / mp.factorial(k) for k in range(n + 1))
            d = mp.e - Sn
            okk &= d > 0 and d < mp.mpf(1) / (mp.factorial(n) * n)
            okk &= abs(mp.factorial(n) * Sn - mp.nint(mp.factorial(n) * Sn)) < mp.mpf(10)**-60       # n! S_n is an integer
            okk &= 0 < mp.factorial(n) * d < mp.mpf(1) / n <= 1
        return ok(okk)
    H(S12, "How do you prove that e is irrational?",
      r'איך מוכיחים ש-\(e\) אי-רציונלי?',
      r'בשלילה: אם \(e = \frac mn\), מוצאים מספר שלם בין \(0\) ל-\(1\)',
      r'המספר הוא \(n!\left(e - S_n\right)\) עבור \(S_n = \sum_{k=0}^{n}\frac{1}{k!}\): הוא שלם כי \(n!\,e\) ו-\(n!\,S_n\) שלמים, וחיובי וקטן מ-\(\frac1n\) כי \(e - S_n \lt \frac{1}{n!\,n}\).',
      check=chk_e_irr)
