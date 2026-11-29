# Calculus 1, Nov 29: techniques from homework sheet 2 (bounded differences, the recursive sequence
# s_{n+1} = (s_n + 1)/3) and the questions around it that Yadin chose to keep (he dropped one item:
# the "first bad index" proof). All cards are general methods; none gives a homework answer, and the
# examples are deliberately NOT the homework's sequences. Native Hebrew, appended at the END of the
# deck, existing subdecks only. H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from fractions import Fraction as F
import sympy as sp
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S03 = "03 Sequences"
S04 = "04 Limits of functions"
R = random.Random(2911)


def rand_seq(n, lo=-5, hi=5):
    return [F(R.randint(lo * 10, hi * 10), 10) for _ in range(n)]


def add(H):
    # ---------------- 01 ----------------
    def chk_tri_n():
        okk = True
        for _ in range(400):
            xs = rand_seq(R.randint(1, 12))
            okk &= abs(sum(xs)) <= sum(abs(x) for x in xs)
            pos = [abs(x) for x in xs]
            okk &= abs(sum(pos)) == sum(abs(x) for x in pos)          # equality when all have the same sign
        return ok(okk and abs(1 + (-1)) < abs(1) + abs(-1))
    H(S01, "Triangle inequality for a sum of n terms?",
      r'אי-שוויון המשולש לסכום של \(n\) מחוברים?',
      r'\(|x_1 + \dots + x_n|\)<br>\(\le |x_1| + \dots + |x_n|\)',
      r'באינדוקציה: מפעילים את \(|a + b| \le |a| + |b|\) עם \(a = x_1 + \dots + x_{n-1}\) ו-\(b = x_n\). יש שוויון כשכל המחוברים באותו סימן.',
      check=chk_tri_n)

    def chk_neg_strict():
        cs = [F(k, 4) for k in range(-12, 13)]
        okk = all((not (a > c)) == (a <= c) for a in cs for c in cs)
        okk &= any((not (a > c)) and not (a < c) for a in cs for c in cs)   # a = c is in the negation, not in a < c
        okk &= all((not (a >= c)) == (a < c) for a in cs for c in cs)
        return ok(okk)
    H(S01, "What is the negation of a > c?",
      r'מהי השלילה של \(a \gt c\)?',
      r'\(a \le c\): גם המקרה של שוויון שייך לשלילה',
      r'בהוכחה בשלילה קל לשכוח את המקרה \(a = c\), ואז הסתירה לא מכסה אותו. באותו אופן השלילה של \(a \ge c\) היא \(a \lt c\).',
      check=chk_neg_strict, mistake=True)

    # ---------------- 03 Sequences ----------------
    def chk_telescope():
        okk = True
        for _ in range(200):
            a = rand_seq(R.randint(1, 15))
            for n in range(1, len(a) + 1):
                okk &= a[n - 1] == a[0] + sum(a[k] - a[k - 1] for k in range(1, n))   # 0-based: a[k] = a_{k+1}
        return ok(okk)
    H(S03, "How do you write a_n using a_1 and the differences?",
      r'איך כותבים את \(a_n\) בעזרת \(a_1\) וההפרשים בין איברים סמוכים?',
      r'\(a_n = a_1 + \displaystyle\sum_{k=1}^{n-1}(a_{k+1} - a_k)\)',
      r'הסכום טלסקופי: כל איבר באמצע מופיע פעם עם פלוס ופעם עם מינוס. כך מידע על ההפרשים, כמו חסם או סימן, הופך למידע על \(a_n\) עצמה.',
      check=chk_telescope)

    def chk_bdiff():
        okk = True
        for _ in range(300):
            L = F(R.randint(1, 30), 10)
            a = [rand_seq(1)[0]]
            for _ in range(40):
                a.append(a[-1] + L * F(R.randint(-100, 100), 100))          # |a_{n+1} - a_n| <= L
            okk &= all(abs(a[n - 1]) <= abs(a[0]) + (n - 1) * L for n in range(1, len(a) + 1))
        lin = [7 * n for n in range(1, 50)]                                 # a_n = nL: the bound is reached
        okk &= all(abs(lin[n - 1]) == abs(lin[0]) + (n - 1) * 7 for n in range(1, 50))
        return ok(okk)
    H(S03, "If |a_{n+1} - a_n| <= L for all n: how fast can |a_n| grow?",
      r'אם \(|a_{n+1} - a_n| \le L\) לכל \(n\): כמה מהר יכולה \(|a_n|\) לגדול?',
      r'לכל היותר באופן ליניארי:<br>\(|a_n| \le |a_1| + (n-1)L\)',
      r'כותבים את \(a_n\) כ-\(a_1\) ועוד סכום של \(n - 1\) הפרשים, ומפעילים את אי-שוויון המשולש: כל הפרש תורם לכל היותר \(L\). החסם הדוק: \(a_n = nL\) מגיעה אליו.',
      check=chk_bdiff)

    def chk_ratio_lt1():
        a = [1 + F(1, n) for n in range(1, 400)]
        okk = all(abs(a[i + 1] / a[i]) < 1 for i in range(len(a) - 1))
        return ok(okk and abs(float(1 + F(1, 10**9)) - 1) < 1e-8)
    H(S03, "If |a_{n+1}/a_n| < 1 for every n, does a_n -> 0?",
      r'אם \(\left|\frac{a_{n+1}}{a_n}\right| \lt 1\) לכל \(n\): האם \(a_n \to 0\)?',
      r'לא בהכרח: זה אומר רק ש-\(|a_n|\) יורדת. מבחן המנה דורש שהגבול של המנה יהיה קטן מ-\(1\)',
      r'דוגמה: \(a_n = 1 + \frac1n\) יורדת, ולכן המנה קטנה מ-\(1\), אבל \(a_n \to 1\). כשהמנה מתקרבת ל-\(1\), כל צעד מקטין את הסדרה פחות ופחות.',
      check=chk_ratio_lt1, mistake=True)

    def chk_ratio_mono():
        a = [F(n * n, 2**n) for n in range(1, 60)]                         # a[i] = a_{i+1}; ratio -> 1/2
        okk = a[0] < a[1] < a[2] and all(a[i] > a[i + 1] for i in range(2, 58))   # up to n = 3, then strictly down
        b = [F(-1, 2)**n for n in range(1, 30)]
        okk &= all(abs(b[i + 1]) < abs(b[i]) for i in range(28))
        okk &= any(b[i + 1] > b[i] for i in range(28)) and any(b[i + 1] < b[i] for i in range(28))
        return ok(okk)
    H(S03, "Ratio test |a_{n+1}/a_n| -> q < 1: what does it give about monotonicity?",
      r'אם \(\left|\frac{a_{n+1}}{a_n}\right| \to q \lt 1\): מה ידוע על מונוטוניות?',
      r'\(|a_n|\) יורדת ממש החל ממקום מסוים; כש-\(a_n \gt 0\) זו הסדרה עצמה',
      r'החל ממקום מסוים המנה קטנה מקבוע \(r \lt 1\), ולכן \(|a_{n+1}| \lt |a_n|\). לא בהכרח מההתחלה, כי \(\frac{n^2}{2^n}\) עולה עד \(n = 3\), ולא בהכרח \(a_n\) עצמה, כי \(\left(-\frac12\right)^n\) מחליפה סימן.',
      check=chk_ratio_mono)

    def chk_rec_mono():
        a = F(5)
        okk = True
        for _ in range(60):
            nxt = a / 2 + 1
            okk &= (a - nxt) == (a - 2) / 2 and a > 2 and a - nxt > 0
            a = nxt
        x = sp.symbols('x')
        return ok(okk and sp.simplify(x - (x / 2 + 1) - (x - 2) / 2) == 0)
    H(S03, "Recursive sequence a_{n+1} = g(a_n): how to prove monotonicity without induction?",
      r'סדרה רקורסיבית \(a_{n+1} = g(a_n)\): איך מוכיחים מונוטוניות בלי אינדוקציה?',
      r'כותבים את \(a_n - a_{n+1} = a_n - g(a_n)\) כביטוי ב-\(a_n\), וקובעים את הסימן שלו בעזרת חסם שכבר הוכח',
      r'דוגמה: עבור \(a_{n+1} = \frac{a_n}{2} + 1\) מתקיים \(a_n - a_{n+1} = \frac{a_n - 2}{2}\). אם כבר הוכח ש-\(a_n \gt 2\) לכל \(n\), הסדרה יורדת.',
      check=chk_rec_mono)

    def chk_fixed_pt():
        c = sp.symbols('c')
        okk = sp.simplify(((c + 2) / 2 + 1 - 2) - c / 2) == 0            # a = c + 2: c_{n+1} = c_n / 2
        a = F(11)
        for n in range(1, 50):
            okk &= (a - 2) == F(9) / 2**(n - 1)
            a = a / 2 + 1
        return ok(okk)
    H(S03, "Recursive sequence with L = g(L): why look at c_n = a_n - L?",
      r'סדרה רקורסיבית \(a_{n+1} = g(a_n)\), ו-\(L\) מקיים \(L = g(L)\): למה כדאי להסתכל על \(c_n = a_n - L\)?',
      r'\(a_n \to L\) בדיוק כש-\(c_n \to 0\), ולרוב לסדרה \(c_n\) יש נוסחת נסיגה פשוטה יותר',
      r'דוגמה: עבור \(a_{n+1} = \frac{a_n}{2} + 1\) ו-\(L = 2\) מקבלים \(c_{n+1} = \frac12 c_n\), סדרה הנדסית ששואפת לאפס. כך אפשר להשתמש בכלים לסדרות ששואפות לאפס, כמו מבחן המנה (כשהאיברים שונים מאפס).',
      check=chk_fixed_pt)

    def chk_dec_inf():
        a = [2 + F(1, n) for n in range(1, 2000)]
        m = 2
        okk = all(x > m for x in a) and all(a[i + 1] < a[i] for i in range(len(a) - 1))
        for eps in (F(1, 10), F(1, 1000)):
            N = next(i for i, x in enumerate(a) if x < m + eps)
            okk &= all(m <= x < m + eps for x in a[N:])                  # one close term -> all later terms close
        return ok(okk)
    H(S03, "Decreasing sequence bounded below: where does it converge?",
      r'סדרה יורדת וחסומה מלרע: לאן היא מתכנסת?',
      r'לאינפימום של קבוצת האיברים שלה',
      r'לפי האפיון של אינפימום \(m\) יש איבר \(a_N \lt m + \varepsilon\). הסדרה יורדת, ולכן כל האיברים שאחריו נמצאים בין \(m\) ל-\(a_N\), כלומר קרובים ל-\(m\) יותר מ-\(\varepsilon\).',
      check=chk_dec_inf)

    def chk_inf_vs_lim():
        a = [n % 2 for n in range(1, 200)]                                  # 1, 0, 1, 0, ...
        okk = min(a) == 0 and a.count(1) == a.count(0) + 1                    # inf = 0, but 1 keeps coming back
        okk &= all(any(x == 1 for x in a[N:]) for N in range(150))           # never "all close to 0 from some point"
        return ok(okk)
    H(S03, "Infimum of a sequence's terms vs its limit: the difference in the epsilon condition?",
      r'אינפימום של איברי סדרה לעומת גבול: מה ההבדל בתנאי ה-\(\varepsilon\)?',
      r'אינפימום: קיים איבר אחד קרוב<br>גבול: כל האיברים קרובים, החל ממקום מסוים',
      r'דוגמה: לסדרה \(1, 0, 1, 0, \dots\) האינפימום הוא \(0\), אבל אין לה גבול. בסדרה יורדת שני התנאים מתלכדים: אחרי איבר קרוב כל האיברים קרובים.',
      check=chk_inf_vs_lim)

    def chk_one_minus():
        n = sp.symbols('n', positive=True)
        okk = sp.simplify((1 - 1 / n) - 1 / (1 + 1 / (n - 1))) == 0
        okk &= sp.limit((1 - 1 / n)**n, n, sp.oo) == sp.exp(-1)
        okk &= sp.limit((1 + 1 / (n - 1))**n, n, sp.oo) == sp.E
        okk &= sp.simplify((1 + 1 / (n - 1))**n - (1 + 1 / (n - 1))**(n - 1) * (1 + 1 / (n - 1))) == 0
        return ok(okk and abs((1 - 1e-7)**1e7 - math.exp(-1)) < 1e-6)
    H(S03, "How do you get lim (1 - 1/n)^n from the limit of (1 + 1/n)^n?",
      r'איך מחשבים את \(\lim\left(1 - \frac1n\right)^n\) בעזרת הגבול של \(\left(1 + \frac1n\right)^n\)?',
      r'הופכים את הבסיס: \(1 - \frac1n = \dfrac{1}{1 + \frac{1}{n-1}}\), והגבול יוצא \(\frac1e\)',
      r'במכנה \(\left(1 + \frac{1}{n-1}\right)^n\) שווה ל-\(\left(1 + \frac{1}{n-1}\right)^{n-1}\) כפול \(1 + \frac{1}{n-1}\). הגורם הראשון שואף ל-\(e\) והשני ל-\(1\).',
      check=chk_one_minus)

    def chk_q_bern():
        okk = True
        for q in (F(1, 2), F(-3, 4), F(9, 10), F(-1, 7)):
            h = 1 / abs(q) - 1
            okk &= h > 0 and abs(q) == 1 / (1 + h)
            okk &= all(abs(q)**n <= 1 / (1 + n * h) for n in range(1, 300))
            okk &= all(-abs(q)**n <= q**n <= abs(q)**n for n in range(1, 50))
        return ok(okk)
    H(S03, "How do you prove q^n -> 0 for 0 < |q| < 1?",
      r'איך מוכיחים ש-\(q^n \to 0\) כאשר \(0 \lt |q| \lt 1\)?',
      r'כותבים \(|q| = \frac{1}{1+h}\) עם \(h \gt 0\). לפי ברנולי<br>\(|q|^n \le \frac{1}{1+nh} \to 0\)',
      r'\((1+h)^n \ge 1 + nh\) גדל לפחות כמו \(nh\), ולכן ההופכי שלו שואף לאפס. בסוף \(-|q|^n \le q^n \le |q|^n\) וסנדוויץ׳.',
      check=chk_q_bern)

    def chk_anbn():
        okk = True
        for a, b in ((1, 2), (-3, 4), (5, -7), (F(1, 2), F(2, 3))):
            okk &= abs(F(a)**60 / F(b)**60) < F(1, 10**3) and F(a)**5 / F(b)**5 == (F(a) / F(b))**5
        okk &= (-3 < 2) and all(abs(F(-3, 2)**n) >= 1 for n in range(1, 40))   # a < b but no limit 0
        return ok(okk)
    H(S03, "a^n / b^n -> ? when |a| < |b|",
      r'\(\dfrac{a^n}{b^n} \to \;?\) כאשר \(|a| \lt |b|\)',
      r'\(0\), כי זה \(\left(\frac ab\right)^n\) עם \(\left|\frac ab\right| \lt 1\)',
      r'התנאי הוא על הערכים המוחלטים ולא על \(a \lt b\). עבור \(a = -3\) ו-\(b = 2\) מתקיים \(a \lt b\), אבל \(\left(-\frac32\right)^n\) לא שואפת לאפס.',
      check=chk_anbn)

    # ---------------- 04 (uses lim_{x->0}(1+x)^{1/x} = e from both sides, card in 04) ----------------
    def chk_1inf():
        n = sp.symbols('n', positive=True)
        okk = sp.limit((1 + 1 / n)**(2 * n), n, sp.oo) == sp.exp(2)
        okk &= sp.limit((1 + 1 / n**2)**n, n, sp.oo) == 1
        okk &= sp.limit((1 - 3 / n)**n, n, sp.oo) == sp.exp(-3)
        x = sp.symbols('x')
        okk &= sp.limit((1 + x)**(1 / x), x, 0, '-') == sp.E and sp.limit((1 + x)**(1 / x), x, 0, '+') == sp.E
        return ok(okk)
    H(S04, "Limit of (1 + a_n)^{b_n} with a_n -> 0: what does it depend on?",
      r'גבול מהצורה \(\left(1 + a_n\right)^{b_n}\) כאשר \(a_n \to 0\) ו-\(a_n \ne 0\): ממה הוא תלוי?',
      r'מהגבול של \(a_nb_n\): אם \(a_nb_n \to L\) סופי, הגבול הוא \(e^L\)',
      r'כותבים \(\left[(1 + a_n)^{1/a_n}\right]^{a_nb_n}\), והבסיס שואף ל-\(e\). לכן המעריך חייב להתאים: \(\left(1 + \frac1n\right)^{2n} \to e^2\) ו-\(\left(1 + \frac{1}{n^2}\right)^n \to e^0 = 1\).',
      check=chk_1inf)
