# Calculus 1, Nov 21: proof techniques Yadin met while proving sqrt(a_n) -> sqrt(a) (homework 1b) and asked to keep.
# Written directly in Hebrew, appended at the END of the deck (existing subdecks only, no ID moves).
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S03 = "03 Sequences"
R = random.Random(2111)
def pts(k=4000):
    out = [(0.0, 0.0), (0.0, 2.5), (3.1, 0.0), (4.0, 4.0)]
    for _ in range(k):
        out.append((R.uniform(0, 10)**R.choice((1, 3)), R.uniform(0, 10)**R.choice((1, 3))))
    return out

def add(H):
    # ================= 01 inequalities =================
    def chk_conj():
        return ok(all(abs((math.sqrt(x) - math.sqrt(y))*(math.sqrt(x) + math.sqrt(y)) - (x - y)) <= 1e-9*max(1, x, y) for x, y in pts()))
    H(S01, "How do you turn a difference of square roots into x - y (conjugate)?",
      r'איך הופכים הפרש של שורשים \(\sqrt{x} - \sqrt{y}\) להפרש \(x - y\)?',
      r'כופלים בצמוד: עבור \(x, y \ge 0\)<br>\(\left(\sqrt{x} - \sqrt{y}\right)\left(\sqrt{x} + \sqrt{y}\right)\)<br>\(= x - y\)',
      r'זה הפרש ריבועים \((p - q)(p + q) = p^2 - q^2\) עם \(p = \sqrt{x}\) ו-\(q = \sqrt{y}\). כך מקשרים הפרש של שורשים ל-\(|x - y|\), שאותו כבר יודעים לחסום.',
      check=chk_conj)
    def chk_cmp():
        return ok(all(abs(math.sqrt(x) - math.sqrt(y)) <= math.sqrt(x) + math.sqrt(y) for x, y in pts()))
    H(S01, "For x, y >= 0: |sqrt x - sqrt y| compared with sqrt x + sqrt y?",
      r'עבור \(x, y \ge 0\): מה היחס בין \(\left|\sqrt{x} - \sqrt{y}\right|\) לבין \(\sqrt{x} + \sqrt{y}\)?',
      r'\(\left|\sqrt{x} - \sqrt{y}\right| \le \sqrt{x} + \sqrt{y}\)',
      r'שני השורשים אי-שליליים: ההפרש בערך מוחלט הוא הגדול פחות הקטן, ולכן לכל היותר הגדול. הסכום הוא לפחות הגדול.',
      check=chk_cmp)
    def chk_sq():
        return ok(all((math.sqrt(x) - math.sqrt(y))**2 <= abs(x - y)*(1 + 1e-12) + 1e-12 for x, y in pts())
                  and abs((math.sqrt(4) - math.sqrt(0))**2 - abs(4 - 0)) < 1e-12)       # equality when y = 0: bound is sharp
    H(S01, "For x, y >= 0: bound (sqrt x - sqrt y)^2 by |x - y|?",
      r'עבור \(x, y \ge 0\): חסם על \(\left(\sqrt{x} - \sqrt{y}\right)^2\) בעזרת \(|x - y|\)?',
      r'\(\left(\sqrt{x} - \sqrt{y}\right)^2 \le |x - y|\)',
      r'כותבים את הריבוע כמכפלה של שני ערכים מוחלטים, חוסמים אחד מהם ב-\(\sqrt{x} + \sqrt{y}\), ומשתמשים בצמוד. לכן גם \(\left|\sqrt{x} - \sqrt{y}\right| \le \sqrt{|x - y|}\).',
      check=chk_sq)
    def chk_abs_trick():
        t = -1.0
        return ok(t*t == 1 and t*2 < t*t and abs(t)*2 >= t*t
                  and all(abs(u)*v >= abs(u)*w for u in (-3, -0.5, 0, 2) for v, w in ((5, 1), (2, 2), (0.1, -4))))
    H(S01, "Why write t^2 as |t||t| before bounding one factor?",
      r'למה כותבים \(t^2\) כ-\(|t| \cdot |t|\) לפני שחוסמים את אחד הגורמים מלמעלה?',
      r'כדי ששני הגורמים יהיו אי-שליליים: כפל של אי-שוויון במספר אי-שלילי לא הופך את הכיוון',
      r'הערך לא משתנה, כי \(t^2 = |t|^2\). דוגמה: עבור \(t = -1\), החלפת גורם אחד ב-\(2\) נותנת \((-1) \cdot 2 = -2\), קטן מ-\(t^2 = 1\), אבל \(|t| \cdot 2 = 2\).',
      check=chk_abs_trick, mistake=True)
    def chk_sqeq():
        vals = [R.uniform(0, 50) for _ in range(3000)] + [0.0, 1.0, 2.0]
        return ok(all((u < v) == (u*u < v*v) for u in vals[:300] for v in vals[:300]) and (-3 < 1) and not ((-3)**2 < 1**2))
    H(S01, "For u, v >= 0: is u < v equivalent to u^2 < v^2?",
      r'עבור \(u, v \ge 0\): האם \(u \lt v\) שקול ל-\(u^2 \lt v^2\)?',
      'כן, כששני הצדדים אי-שליליים',
      r'הפונקציה \(t^2\) עולה ממש עבור \(t \ge 0\). בלי התנאי זה נכשל: \(-3 \lt 1\) אבל \((-3)^2 \gt 1^2\).',
      check=chk_sqeq)

    # ================= 03 Sequences =================
    def chk_any_eps():
        # b_n = b + 1/n: for epsilon' = eps^2 the definition gives an N; the same works for every positive number
        b = 2.0
        for e in (0.5, 0.1, 0.01):
            for ep in (e, e*e, e/2, 3*e):
                N = math.floor(1/ep) + 1
                if not all(abs((b + 1/n) - b) < ep for n in range(N + 1, N + 3000)): return False
        return True
    H(S03, "Using a given limit b_n -> b inside an epsilon-N proof: which number may replace epsilon?",
      r'בהוכחת גבול לפי ההגדרה, כשמשתמשים בנתון \(b_n \to b\): איזה מספר מותר להציב בהגדרה שלו במקום \(\varepsilon\)?',
      r'כל מספר חיובי, גם כזה שתלוי ב-\(\varepsilon\), למשל \(\varepsilon^2\) או \(\frac{\varepsilon}{2}\)',
      r'ההגדרה של \(b_n \to b\) מתקיימת לכל מספר חיובי, ולא רק ל-\(\varepsilon\) שבהוכחה. בוחרים את המספר שמביא בסוף לאי-שוויון שרוצים.',
      check=chk_any_eps)
    H(S03, "How do you find which number to plug into the given limit's definition (scratch work)?",
      r'הוכחת גבול לפי ההגדרה: איך מוצאים איזה מספר להציב בהגדרה של הגבול הנתון?',
      r'בטיוטה, מהסוף להתחלה: חוסמים את מה שצריך להיות קטן מ-\(\varepsilon\) בעזרת המרחק בגבול הנתון',
      r'אז רואים כמה קטן המרחק הזה צריך להיות. בהוכחה עצמה כותבים בסדר הרגיל: קודם הבחירה, ואחריה שרשרת אי-שוויונות שמסתיימת ב-\(\varepsilon\).')
    def chk_wlog():
        # a_n = 1/n: an N that works for eps1 = min(eps, 1/2) also works for eps
        for e in (0.05, 0.4, 1.0, 7.0):
            e1 = min(e, 0.5); N = math.floor(1/e1) + 1
            if not all(1/n < e1 <= e for n in range(N + 1, N + 2000)): return False
        return True
    H(S03, "Epsilon-N proof: may you assume epsilon < 1?",
      r'הוכחת גבול לפי ההגדרה: מותר להניח \(\varepsilon \lt 1\)?',
      r'כן, אם כותבים למה: \(N\) שמתאים ל-\(\varepsilon\) קטן מתאים גם לכל \(\varepsilon\) גדול ממנו',
      r'אם \(|a_n - L| \lt \varepsilon_1\) ו-\(\varepsilon_1 \le \varepsilon\), אז גם \(|a_n - L| \lt \varepsilon\). דרך מסודרת: מוכיחים עבור \(\varepsilon_1 = \min\left(\varepsilon, \frac12\right)\).',
      check=chk_wlog)
    def chk_sqrt_lim():
        for a in (0.0, 0.0, 2.0):
            for seq in (lambda n: a + 1/n, lambda n: a + 1/math.sqrt(n), lambda n: a + (1 + (-1)**n)/n**0.5):
                d = [abs(math.sqrt(seq(n)) - math.sqrt(a)) for n in (10**2, 10**4, 10**6, 10**8)]
                if not (d[-1] < d[0]/10 and all(d[i + 1] < d[i] or d[i + 1] == 0 for i in range(3))): return False
                if not all(abs(math.sqrt(seq(n)) - math.sqrt(a)) <= math.sqrt(abs(seq(n) - a)) + 1e-15 for n in range(1, 500)): return False
        # the q < 0 case really fails at a = 0: a_n = 1/n -> 0 but a_n^(-1) = n -> infinity
        return ok((1/(1/10**6)) > 10**5)
    H(S03, "If a_n >= 0 and a_n -> a, also when a = 0: limit of sqrt(a_n)?",
      r'אם \(a_n \ge 0\) ו-\(a_n \to a\), גם כאשר \(a = 0\): \(\sqrt{a_n} \to \;?\)',
      r'\(\sqrt{a}\)',
      r'החסם \(\left|\sqrt{a_n} - \sqrt{a}\right| \le \sqrt{|a_n - a|}\) שואף לאפס. עבור מעריך שלילי המקרה \(a = 0\) נכשל: \(\frac1n \to 0\) אבל \(\left(\frac1n\right)^{-1} = n\).',
      check=chk_sqrt_lim)

    # ---- Nov 21 (c): limits with infinity that ARE defined, and the full list of indeterminate forms ----
    def chk_inf_over_L():
        cases = [(lambda n: 3*n, lambda n: 2*math.sqrt(3) + 1/n), (lambda n: math.sqrt(n), lambda n: 0.01 + (-1)**n/n**2)]
        for a, b in cases:
            v = [a(n)/b(n) for n in (10**2, 10**4, 10**6, 10**8)]
            if not (all(x > 0 for x in v) and v[-1] > 1e3 and v[-1] > v[0]*10): return False
        return True
    H(S03, "If a_n -> infinity and b_n -> L > 0 (finite): limit of a_n/b_n?",
      r'אם \(a_n \to \infty\) ו-\(b_n\) שואפת למספר סופי \(L \gt 0\): \(\dfrac{a_n}{b_n} \to \;?\)',
      r'\(\infty\)',
      r'החל ממקום מסוים \(0 \lt b_n \lt 2L\), ולכן \(\frac{a_n}{b_n} \gt \frac{a_n}{2L} \to \infty\). דוגמה: \(\frac{3n}{\sqrt{3 + 4/n^2} + \sqrt{3 + 1/n^2}} \to \infty\).',
      check=chk_inf_over_L)
    def chk_L_over_0plus():
        pos = [(1 + 1/n)/(1/n**2) for n in (10, 10**3, 10**5)]
        alt = [1/((-1)**n/n) for n in range(1000, 1010)]
        return ok(pos[0] < pos[1] < pos[2] and pos[2] > 1e9
                  and any(x > 999 for x in alt) and any(x < -999 for x in alt))     # sign keeps flipping: no limit
    H(S03, "If a_n -> L > 0, b_n -> 0 and b_n > 0: limit of a_n/b_n?",
      r'אם \(a_n \to L \gt 0\), \(b_n \to 0\) ו-\(b_n \gt 0\): \(\dfrac{a_n}{b_n} \to \;?\)',
      r'\(\infty\)',
      r'כי \(\frac{1}{b_n} \to \infty\) כש-\(b_n\) שואפת לאפס מצד חיובי. בלי התנאי זה נכשל: עבור \(a_n = 1\) ו-\(b_n = \frac{(-1)^n}{n}\) המנה היא \((-1)^n n\), ואין לה גבול.',
      check=chk_L_over_0plus)
    def chk_forms():
        # each form: two pairs of sequences of that form with different limits (so the form alone decides nothing)
        N = 10**6
        pairs = {
            'inf-inf': ((N + 1) - N, (N + N**0.5) - N),
            '0*inf': ((1/N)*N, (1/N**2)*N),
            '0/0': ((1/N)/(1/N), (1/N**2)/(1/N)),
            'inf/inf': (N/N, N**2/N),
            '1^inf': ((1 + 1/N)**N, (1 + 1/N**2)**N),
            '0^0': ((1/N)**(1/math.log(N)), (1/N)**(1/N)),            # e^-1 and 1
            'inf^0': (N**(1/math.log(N)), N**(1/N)),
        }
        return ok(len(pairs) == 7 and all(abs(a - b) > 0.1 for a, b in pairs.values()))
    H(S03, "Which limit forms are indeterminate (no substituting)?",
      'אילו צורות של גבול אינן מוגדרות, כלומר אסור פשוט להציב בהן?',
      r'\(\infty - \infty,\ \ 0 \cdot \infty,\ \ \frac00,\ \ \frac\infty\infty,\)<br>\(1^\infty,\ \ 0^0,\ \ \infty^0\)',
      r'בכל אחת שני חלקים מושכים לכיוונים מנוגדים, והתוצאה תלויה בקצב: \(n \cdot \frac1n \to 1\) אבל \(n \cdot \frac{1}{n^2} \to 0\). לכן קודם משנים את צורת הביטוי, למשל בצמוד או בהוצאת גורם משותף.',
      check=chk_forms)
