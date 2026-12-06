# Calculus 1, Nov 20: cards added after reading Landesman's full-semester summary (169 pages, lectures 1-26,
# course 201-1-9671) page by page against the deck. Written directly in Hebrew, appended at the END (no ID moves).
# Some of these (derivative rules, Taylor/Lagrange, Maclaurin series) also exist in ENGLISH in the Math Methods
# deck; they are repeated here on purpose because the calculus course is studied in Hebrew (Yadin was told).
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, cmath
import sympy as sp
from helpers import ok, close

S01 = "01 Logic, induction and inequalities"
S03 = "03 Sequences"
S04 = "04 Limits of functions"
S05 = "05 Continuity"
S06 = "06 Derivatives"
S08 = "08 L'Hopital and Taylor"
S10 = "10 Cauchy sequences, limsup, uniform continuity (check syllabus)"
S11 = "11 Powers and logarithms"
S12 = "12 Series"
x, n_ = sp.Symbol('x', positive=True), sp.Symbol('n', positive=True, integer=True)
xr = sp.Symbol('xr', real=True)
def zz(e): return ok(sp.simplify(e) == 0, f"not zero: {sp.simplify(e)}")

def add(H):
    # ================= 03 Sequences =================
    def chk_ratio_big():
        # log|a_n| for a_n = 2^n/n, n!/3^n, -(1.5)^n (ratios tend to 2, infinity, 1.5)
        logs = [lambda n: n*math.log(2) - math.log(n), lambda n: math.lgamma(n + 1) - n*math.log(3), lambda n: n*math.log(1.5)]
        rat = [math.exp(L(201) - L(200)) for L in logs]
        return ok(all(r > 1.4 for r in rat) and all(L(400) > L(200) + 50 for L in logs))
    H(S03, "Ratio test for sequences: ratio limit q > 1?", r'מבחן המנה לסדרה שכל איבריה שונים מאפס: מה אם \(\left|\frac{a_{n+1}}{a_n}\right| \to q \gt 1\)?',
      r'\(|a_n| \to \infty\): הסדרה מתבדרת',
      r'מנקודה מסוימת \(|a_{n+1}| \ge r|a_n|\) עבור קבוע \(r \gt 1\), ולכן \(|a_n|\) גדל לפחות כמו \(r^n\). זה נכון גם כאשר \(q = \infty\).',
      check=chk_ratio_big)
    def chk_ratio_one():
        n = n_
        cases = [(1/n, 0), (sp.Integer(1), 1), (n, sp.oo)]
        return ok(all(sp.limit(a.subs(n, n + 1)/a, n, sp.oo) == 1 and sp.limit(a, n, sp.oo) == L for a, L in cases))
    H(S03, "Ratio test for sequences: ratio limit exactly 1?", r'מבחן המנה לסדרה שכל איבריה שונים מאפס: מה אם \(\left|\frac{a_{n+1}}{a_n}\right| \to 1\)?',
      'המבחן לא מכריע: הסדרה יכולה לשאוף לאפס, למספר אחר או לאינסוף',
      r'דוגמאות שבכולן המנה שואפת ל-\(1\): \(\frac1n \to 0\), \(1 \to 1\), \(n \to \infty\).', check=chk_ratio_one, mistake=True)
    H(S03, "Limit of a quotient of polynomials in n: the method?", r'גבול של מנת פולינומים ב-\(n\): השיטה?',
      r'מחלקים את המונה ואת המכנה בחזקה הגבוהה ביותר של \(n\) במכנה',
      r'אז כל איבר מהצורה \(\frac{c}{n^k}\) שואף לאפס. דוגמה: \(\frac{n^2 + 5n + 8}{6n^2 + 2n + 3} \to \frac16\).',
      check=lambda: ok(sp.limit((n_**2 + 5*n_ + 8)/(6*n_**2 + 2*n_ + 3), n_, sp.oo) == sp.Rational(1, 6)))
    def chk_power_seq():
        a = 2.7
        for q in (0.5, 1/3, -2.0, 7/4):
            close(((a + 1/1e6)**q), a**q, 1e-5)
            close((a + 1e-9)**q, a**q, 1e-8)
        return True
    H(S03, "If a_n -> a > 0 and q is rational: limit of a_n^q?", r'אם \(a_n \to a \gt 0\) ו-\(q\) רציונלי: \(a_n^q \to \;?\)', r'\(a^q\)',
      r'בפרט \(\sqrt[k]{a_n} \to \sqrt[k]{a}\). כך מוציאים שורש מתוך גבול.', check=chk_power_seq)
    H(S03, "Convergence in the broad sense?", 'סדרה "מתכנסת במובן הרחב"?',
      r'מתכנסת למספר ממשי, או שואפת ל-\(\infty\) או ל-\(-\infty\)',
      r'"מתכנסת" בלי תוספת פירושה רק גבול ממשי (סופי). הסדרה \((-1)^n\) לא מתכנסת גם במובן הרחב.')
    H(S03, "Sequence not bounded above: which subsequence must it have?", 'סדרה שאינה חסומה מלעיל: איזו תת-סדרה יש לה?',
      r'תת-סדרה ששואפת ל-\(\infty\)',
      r'זה החלק השני של בולצאנו-ויירשטראס. באותו אופן, לסדרה שאינה חסומה מלרע יש תת-סדרה ששואפת ל-\(-\infty\).')
    H(S03, "L is a partial limit: characterization with neighbourhoods?", r'\(L\) גבול חלקי של \(a_n\): אפיון בעזרת סביבות?',
      r'לכל \(\varepsilon \gt 0\) יש אינסוף איברים בקטע \((L - \varepsilon, L + \varepsilon)\)',
      r'כלומר אינסוף אינדקסים \(n\), לא בהכרח אינסוף ערכים שונים. בגבול רגיל זה חזק יותר: כל האיברים חוץ ממספר סופי.',
      check=lambda: ok(sum(1 for n in range(1, 2001) if abs((-1)**n - 1) < 0.1) == 1000))
    def chk_dn():
        for d in (lambda n: n**1.5 + 0.37, lambda n: math.sqrt(n) + 0.5, lambda n: 3.3*n):
            close((1 + 1/d(10**8))**d(10**8), math.e, 1e-4)
        return True
    H(S03, "If d_n -> infinity (not necessarily integers): limit of (1 + 1/d_n)^(d_n)?",
      r'אם \(d_n \to \infty\) (לא בהכרח טבעיים): \(\left(1 + \frac{1}{d_n}\right)^{d_n} \to \;?\)', r'\(e\)',
      r'חוסמים אותה בין שתי סדרות עם \([d_n]\) ועם \([d_n] + 1\), ומשתמשים בכלל הסנדוויץ׳.', check=chk_dn)
    def chk_e():
        from fractions import Fraction as Fr
        a = [Fr(n + 1, n)**n for n in range(1, 400)]                       # a[n-1] = (1 + 1/n)^n
        part = lambda n: sum(Fr(1, math.factorial(k)) for k in range(n + 1))
        okk = a[1] == Fr(9, 4) and all(a[i] < a[i + 1] for i in range(len(a) - 1))   # increasing, a_2 = 9/4 > 2
        okk &= all(a[n - 1] <= part(n) <= 3 - Fr(1, 12) for n in range(1, 60))        # binomial bound and the 3 - 1/12 cap
        okk &= all(Fr(1, math.factorial(k)) <= Fr(1, 2**(k - 1)) for k in range(1, 30))
        okk &= all(Fr(1, math.factorial(k)) < Fr(1, 2**(k - 1)) for k in range(3, 30))  # strict from k = 3
        okk &= Fr(1, 2) + 1 + 1 + sum(Fr(1, 2**(k - 1)) for k in range(4, 200)) + Fr(1, 6) < 3 - Fr(1, 13)
        return ok(okk and 2 < math.e < 3)
    H(S03, "Between which integers is e, and why?", r'בין אילו מספרים שלמים נמצא \(e\), ולמה?', r'\(2 \lt e \lt 3\)',
      r'הסדרה עולה והאיבר השני שלה הוא \(\frac94\), ולכן הגבול גדול מ-\(2\). מהבינום היא קטנה מ-\(\sum_{k=0}^{n}\frac{1}{k!}\), ומכיוון ש-\(\frac{1}{2^{k-1}} \ge \frac{1}{k!\,}\) עם אי-שוויון ממש מ-\(k = 3\), הסכום אינו עולה על \(3 - \frac{1}{12}\).', check=chk_e)

    # ================= 10 Cauchy sequences, limsup =================
    H(S10, "limsup of a sequence that is not bounded above?", r'\(\limsup a_n\) של סדרה שאינה חסומה מלעיל?', r'\(\infty\)',
      r'באותו אופן \(\liminf a_n = -\infty\) כשהסדרה אינה חסומה מלרע.')
    def chk_liminf():
        a = [(-1)**n*(1 + 1/n) for n in range(1, 20001)]
        tails = [min(a[k:]) for k in range(0, 15000, 500)]
        return ok(all(tails[i] <= tails[i + 1] for i in range(len(tails) - 1)) and abs(tails[-1] - (-1)) < 1e-3)
    H(S10, "Formula for liminf using infimum (bounded sequence)?", r'נוסחה ל-\(\liminf a_n\) בעזרת אינפימום (סדרה חסומה)?',
      r'\(\liminf a_n =\)<br>\(\displaystyle\lim_{n\to\infty}\inf\{a_n, a_{n+1}, \dots\}\)',
      r'האינפימום של הזנב עולה עם \(n\) וחסום, ולכן הגבול קיים. זה הגבול החלקי הקטן ביותר.', check=chk_liminf)
    def chk_cauchy():
        a = lambda n: sum(math.sin(k)/2**k for k in range(1, n + 1))
        return ok(all(abs(a(n + p) - a(n)) <= 1/2**n + 1e-15 for n in range(1, 25) for p in range(1, 30)))
    H(S10, "How do you prove a sequence is Cauchy (without knowing its limit)?", 'איך מוכיחים שסדרה היא סדרת קושי (בלי לדעת את הגבול)?',
      r'חוסמים את \(|a_{n+p} - a_n|\) בביטוי שלא תלוי ב-\(p\) ושואף לאפס',
      r'דוגמה: עבור \(a_n = \sum_{k=1}^{n}\frac{\sin k}{2^k}\) מקבלים \(|a_{n+p} - a_n| \le \frac{1}{2^n}\).', check=chk_cauchy)

    # ================= 12 Series =================
    def chk_ratio_cmp():
        a = lambda n: 1/(n*n*2**n); b = lambda n: 1/(n*n)          # a_{n+1}/a_n <= b_{n+1}/b_n, sum b converges
        okk = all(a(n + 1)/a(n) <= b(n + 1)/b(n) for n in range(1, 200))
        okk = okk and all(a(n + 1) <= a(1)/b(1)*b(n + 1) + 1e-18 for n in range(1, 200))
        return ok(okk and sum(a(n) for n in range(1, 400)) < sum(b(n) for n in range(1, 400)))
    H(S12, "Ratio comparison test for positive series?", 'מבחן ההשוואה של המנות (טורים חיוביים)?',
      r'אם \(\frac{a_{n+1}}{a_n} \le \frac{b_{n+1}}{b_n}\) ממקום מסוים ו-\(\sum b_n\) מתכנס, אז \(\sum a_n\) מתכנס',
      r'כופלים את האי-שוויונות ומקבלים \(a_{n+1} \le \frac{a_1}{b_1}\,b_{n+1}\), ואז מבחן ההשוואה.', check=chk_ratio_cmp)
    def chk_gen_ratio():
        a = lambda n: (-1.5)**n/n
        return ok(abs(a(301)/a(300)) > 1.4 and abs(a(300)) > 1e40)
    H(S12, "General series with |a_(n+1)/a_n| -> q > 1: only not absolutely convergent, or divergent?",
      r'טור כללי עם \(\left|\frac{a_{n+1}}{a_n}\right| \to q \gt 1\): הוא רק לא מתכנס בהחלט, או מתבדר?', 'מתבדר',
      r'ממקום מסוים \(|a_{n+1}| \gt |a_n|\), ולכן \(a_n\) לא שואף לאפס. כאשר \(q \lt 1\) הטור מתכנס בהחלט.', check=chk_gen_ratio)
    H(S12, "Cauchy product of two series (from n = 0)?", r'מכפלת קושי של \(\sum a_n\) ו-\(\sum b_n\), כשהאינדקסים מתחילים מאפס?',
      r'\(\sum c_n\) עם \(c_n = \displaystyle\sum_{i=0}^{n} a_i b_{n-i}\)',
      r'אוספים את כל המכפלות \(a_ib_j\) עם אותו סכום אינדקסים \(i + j = n\), כמו בכפל פולינומים.',
      check=lambda: ok(sp.expand(sum(sp.Symbol(f'a{i}')*xr**i for i in range(4))*sum(sp.Symbol(f'b{j}')*xr**j for j in range(4))).coeff(xr, 3)
                       == sum(sp.Symbol(f'a{i}')*sp.Symbol(f'b{3 - i}') for i in range(4))))
    def chk_cauchy_prod():
        X, Y = 1.3, -0.7
        a = [X**k/math.factorial(k) for k in range(60)]; b = [Y**k/math.factorial(k) for k in range(60)]
        c = [sum(a[i]*b[n - i] for i in range(n + 1)) for n in range(60)]
        return close(sum(c), math.exp(X)*math.exp(Y), 1e-12) and close(sum(c), math.exp(X + Y), 1e-12)
    H(S12, "Cauchy's theorem on the product of series?", 'משפט קושי למכפלת טורים?',
      r'אם שני הטורים מתכנסים בהחלט, אז \(\sum c_n\) מתכנס בהחלט, וסכומו \(A\cdot B\)',
      r'\(A, B\) הם סכומי שני הטורים. כך מוכיחים \(e^x e^y = e^{x+y}\) ישירות מהטורים.', check=chk_cauchy_prod)
    def chk_taylor_series_test():
        return ok(all(abs(n**3*(1/n - math.sin(1/n)) - 1/6) < 1e-3 for n in (100, 1000, 5000)))
    H(S12, "Series like sum(1/n - sin(1/n)): how do you test convergence?", r'טור כמו \(\sum\left(\frac1n - \sin\frac1n\right)\): איך בודקים התכנסות?',
      r'מוצאים בעזרת טיילור את הסדר של \(a_n\), ומשווים גבולית ל-\(\sum\frac{1}{n^p}\)',
      r'כאן \(\frac1n - \sin\frac1n\) מתנהג כמו \(\frac{1}{6n^3}\), ולכן הטור מתכנס כמו \(\sum\frac{1}{n^3}\).', check=chk_taylor_series_test)

    # ================= 04 Limits of functions =================
    H(S04, "Arithmetic of limits of functions?", r'אריתמטיקה של גבולות פונקציות: אם \(f \to a\) ו-\(g \to b\) (סופיים) ב-\(x_0\)?',
      r'\(f \pm g \to a \pm b\), \(fg \to ab\), ו-\(\frac fg \to \frac ab\) אם \(b \ne 0\)',
      'מוכיחים בעזרת היינה: זו בדיוק האריתמטיקה של גבולות סדרות.',
      check=lambda: ok(sp.limit((sp.sin(xr) + 2)*(xr + 3)/(sp.cos(xr) + 1), xr, 0) == sp.Rational(3)))

    # ================= 05 Continuity =================
    H(S05, "Image of an interval under a continuous function?", 'פונקציה רציפה על קטע (כלשהו): מה התמונה שלה?', 'גם היא קטע (או נקודה אחת)',
      r'לפי משפט ערך הביניים התמונה לא מדלגת על ערכים. סוג הקטע יכול להשתנות: \(x^2\) מעבירה את \((-1,1)\) ל-\([0,1)\).',
      check=lambda: ok(min(t*t for t in [k/1000 - 0.999 for k in range(1999)]) == 0 and max(t*t for t in [k/1000 - 0.999 for k in range(1999)]) < 1))
    def chk_floor():
        m = 3
        return ok(math.floor(m + 1e-9) == m and math.floor(m - 1e-9) == m - 1 and math.floor(m) == m)
    H(S05, "Floor [x] at an integer m: continuity?", r'הערך השלם \([x]\): רציפות בנקודה שלמה \(m\)?', 'רציפה מימין ולא משמאל',
      r'מימין הערך נשאר \(m\), ומשמאל הגבול הוא \(m - 1\). בכל נקודה שאינה שלמה \([x]\) רציפה.', check=chk_floor)

    # ================= 06 Derivatives =================
    f, g, F = sp.Function('f')(xr), sp.Function('g')(xr), sp.Function('F')
    H(S06, "Product rule?", 'כלל המכפלה?', r"\((fg)' = f'g + fg'\)",
      r'כש-\(x\) משתנה מעט, כל פונקציה תורמת את השינוי שלה כשהשנייה כמעט קבועה. ההוכחה משתמשת בכך ש-\(g\) רציפה.',
      check=lambda: zz(sp.diff(f*g, xr) - (f.diff(xr)*g + f*g.diff(xr))))
    H(S06, "Quotient rule?", 'כלל המנה?', r"\(\left(\dfrac fg\right)' = \dfrac{f'g - fg'}{g^2}\), כאשר \(g \ne 0\)",
      r"כלל המכפלה על \(f\cdot\frac1g\), עם \(\left(\frac1g\right)' = -\frac{g'}{g^2}\). הסדר במונה חשוב: קודם \(f'g\).",
      check=lambda: zz(sp.diff(f/g, xr) - (f.diff(xr)*g - f*g.diff(xr))/g**2))
    H(S06, "Chain rule?", 'כלל השרשרת?', r"\((F\circ f)'(x_0)\)<br>\(= F'(f(x_0))\cdot f'(x_0)\)",
      r'דורש ש-\(f\) גזירה ב-\(x_0\) ו-\(F\) גזירה ב-\(f(x_0)\). את הנגזרת החיצונית מחשבים בנקודה הפנימית \(f(x_0)\).',
      check=lambda: zz(sp.diff(sp.sin(xr**3 + 1), xr) - sp.cos(xr**3 + 1)*3*xr**2) and zz(sp.diff(F(f), xr) - sp.Subs(sp.Derivative(F(sp.Symbol('u')), sp.Symbol('u')), sp.Symbol('u'), f).doit()*f.diff(xr)))
    def chk_inv():
        y0 = sp.Rational(1, 3)
        return zz(sp.diff(sp.asin(xr), xr).subs(xr, y0) - 1/sp.cos(sp.asin(y0))) and zz(sp.diff(sp.atan(xr), xr) - 1/(1 + xr**2))
    H(S06, "Derivative of an inverse function at y0 = f(x0)?", r'נגזרת של פונקציה הפוכה ב-\(y_0 = f(x_0)\)?',
      r"\((f^{-1})'(y_0) = \dfrac{1}{f'(x_0)}\), אם \(f'(x_0) \ne 0\)",
      r'גוזרים את \(f^{-1}(f(x)) = x\) בכלל השרשרת. צריך גם ש-\(f\) תהיה רציפה ומונוטונית ממש ליד \(x_0\).', check=chk_inv)
    H(S06, "Power rule (x^alpha)'?", r"\((x^\alpha)' = \;?\)", r'\(\alpha x^{\alpha-1}\), לכל \(\alpha\) ממשי, כאשר \(x \gt 0\)',
      r'כותבים \(x^\alpha = e^{\alpha\ln x}\) וגוזרים. עבור \(\alpha = n\) טבעי זה נכון לכל \(x\).',
      check=lambda: zz(sp.diff(x**sp.Rational(7, 3), x) - sp.Rational(7, 3)*x**sp.Rational(4, 3)) and zz(sp.diff(x**sp.Symbol('al', real=True), x) - sp.Symbol('al', real=True)*x**(sp.Symbol('al', real=True) - 1)))
    H(S06, "(ln x)'?", r"\((\ln x)' = \;?\)", r'\(\dfrac1x\) (עבור \(x \gt 0\))',
      r'זו נגזרת של הפונקציה ההפוכה ל-\(e^x\): \(\frac{1}{e^{\ln x}} = \frac1x\).', check=lambda: zz(sp.diff(sp.log(x), x) - 1/x))
    H(S06, "(a^x)'?", r"\((a^x)' = \;?\) (\(a \gt 0\))", r'\(a^x\ln a\)',
      r'\(a^x = e^{x\ln a}\), וכלל השרשרת מוציא את \(\ln a\). הטעות הנפוצה היא \(x\,a^{x-1}\): זה כלל החזקה, והוא לא מתאים כשהמשתנה במעריך.',
      check=lambda: zz(sp.diff(sp.Integer(5)**xr, xr) - 5**xr*sp.log(5)), mistake=True)
    H(S06, "(tan x)'?", r"\((\tan x)' = \;?\)", r'\(\dfrac{1}{\cos^2 x}\)',
      r'כלל המנה על \(\frac{\sin x}{\cos x}\), ואז \(\sin^2 + \cos^2 = 1\). אפשר לכתוב גם \(1 + \tan^2 x\).',
      check=lambda: zz(sp.diff(sp.tan(xr), xr) - 1/sp.cos(xr)**2) and zz(1/sp.cos(xr)**2 - (1 + sp.tan(xr)**2)))
    H(S06, "Derivative of arccot x?", r'\(\dfrac{d}{dx}\text{arccot}\,x\)?', r'\(-\dfrac{1}{1 + x^2}\)',
      r'\(\arctan x + \text{arccot}\,x = \frac\pi2\), ולכן הנגזרות נגדיות.',
      check=lambda: zz(sp.diff(sp.acot(xr), xr) + 1/(1 + xr**2)) and close(math.atan(1.7) + (math.pi/2 - math.atan(1.7)), math.pi/2))
    def chk_xsin():
        q = [h*math.sin(1/h)/h for h in (1/(2*math.pi*1000), 1/(2*math.pi*1000 + math.pi/2))]   # sin(1/h): 0 and 1
        return ok(abs(q[0]) < 1e-6 and abs(q[1] - 1) < 1e-6 and all(abs(h*math.sin(1/h)) <= abs(h) for h in (1e-3, -2e-5)))
    H(S06, "f(x) = x sin(1/x), f(0) = 0: continuous at 0? differentiable at 0?", r'\(f(x) = x\sin\frac1x\), \(f(0) = 0\): רציפה ב-0? גזירה ב-0?',
      'רציפה: כן<br>גזירה: לא',
      r'מנת ההפרשים היא \(\frac{h\sin(1/h)}{h} = \sin\frac1h\), ואין לה גבול. לעומת זאת \(x^2\sin\frac1x\) כן גזירה ב-0.', check=chk_xsin)

    # ================= 08 L'Hopital and Taylor =================
    H(S08, "L'Hopital: also when x -> infinity, and for infinity/infinity?", r'כלל לופיטל: האם הוא עובד גם כש-\(x \to \infty\), וגם במקרה \(\frac\infty\infty\)?',
      'כן, עם אותם תנאים',
      r'עבור \(x \to \infty\) מציבים \(t = \frac1x\) וחוזרים למקרה של נקודה. דוגמה: \(\frac{x^3 + 5}{3x^3 + 2x + 1} \to \frac13\).',
      check=lambda: ok(sp.limit((xr**3 + 5)/(3*xr**3 + 2*xr + 1), xr, sp.oo) == sp.Rational(1, 3)
                       and sp.limit(sp.diff(xr**3 + 5, xr, 2)/sp.diff(3*xr**3 + 2*xr + 1, xr, 2), xr, sp.oo) == sp.Rational(1, 3)))
    def chk_fprime():
        a = 0
        fx, gx = sp.sin(3*xr) + xr**2, sp.exp(2*xr) - 1
        return ok(sp.limit(fx/gx, xr, a) == sp.diff(fx, xr).subs(xr, a)/sp.diff(gx, xr).subs(xr, a))
    H(S08, "f(a) = g(a) = 0, both differentiable at a, g'(a) != 0: limit of f/g?",
      r"\(f(a) = g(a) = 0\), שתיהן גזירות ב-\(a\), ו-\(g'(a) \ne 0\): מהו \(\displaystyle\lim_{x\to a}\frac{f(x)}{g(x)}\)?",
      r"\(\dfrac{f'(a)}{g'(a)}\)",
      r'מחלקים את המונה ואת המכנה ב-\(x - a\), ומקבלים מנה של שתי מנות הפרשים. כאן לא צריך שהגבול של המנה של הנגזרות יהיה קיים.',
      check=chk_fprime)
    def chk_Pn():
        x0, n = sp.Rational(1, 2), 5
        P = sum(sp.diff(sp.exp(xr)*sp.cos(xr), xr, k).subs(xr, x0)/sp.factorial(k)*(xr - x0)**k for k in range(n + 1))
        S = sp.series(sp.exp(xr)*sp.cos(xr), xr, x0, n + 1).removeO()
        return zz(sp.expand(P - S))
    H(S08, "Taylor polynomial P_n of f around x0?", r'פולינום טיילור \(P_n\) של \(f\) סביב \(x_0\)?',
      r'\(P_n(x) = \displaystyle\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x - x_0)^k\)',
      r'הנגזרות שלו ב-\(x_0\), עד סדר \(n\), שוות לאלה של \(f\). סביב \(x_0 = 0\) קוראים לו פולינום מקלורן.', check=chk_Pn)
    def chk_lagrange():
        # sin around 0, n = 3, x = 0.7: R = sin^(4)(c)/4! x^4 = sin(c) x^4/24 for some c in (0, x)
        X, n = 0.7, 3
        P = X - X**3/6
        R = math.sin(X) - P
        s = R*24/X**4                                   # must equal sin(c) for c in (0, X)
        return ok(0 < s < math.sin(X) and 0 < math.asin(s) < X)
    H(S08, "Lagrange remainder R_n(x) = f(x) - P_n(x)?", r'שארית לגרנז׳ \(R_n(x) = f(x) - P_n(x)\)?',
      r'\(R_n(x) = \dfrac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}\)<br>עבור \(c\) כלשהו בין \(x_0\) ל-\(x\)',
      r'דורש ש-\(f\) תהיה גזירה \(n + 1\) פעמים. עבור \(n = 0\) זה בדיוק משפט לגרנז׳.', check=chk_lagrange)
    def chk_approx():
        bound = 0.1**4/math.factorial(4)
        return ok(bound < 1e-4 and abs(math.sin(0.1) - (0.1 - 0.1**3/6)) < 1e-4 and 0.1**3/math.factorial(3) > 1e-4)
    H(S08, "How do you approximate e.g. sin 0.1 with error below 10^-4?", r'איך מחשבים קירוב (למשל של \(\sin 0.1\)) עם שגיאה קטנה מ-\(10^{-4}\)?',
      r'חוסמים את שארית לגרנז׳, ובוחרים \(n\) שעבורו החסם קטן מ-\(10^{-4}\)',
      r'עבור \(\sin\) כל הנגזרות חסומות ב-\(1\), ולכן \(|R_3| \le \frac{0.1^4}{4!}\). מכאן \(\sin 0.1 \approx 0.1 - \frac{0.1^3}{6}\).', check=chk_approx)
    def chk_ser(fn, term, start=0):
        return ok(all(abs(sum(term(k, v) for k in range(start, 60)) - fn(v)) < 1e-12 for v in (-2.0, 0.3, 1.9)))
    H(S08, "Maclaurin series of sin x?", r'טור מקלורן של \(\sin x\)?', r'\(\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1}\), לכל \(x\)',
      r'כלומר \(x - \frac{x^3}{6} + \frac{x^5}{120} - \dots\): רק חזקות אי-זוגיות, כי \(\sin\) אי-זוגית.',
      check=lambda: chk_ser(math.sin, lambda k, v: (-1)**k*v**(2*k + 1)/math.factorial(2*k + 1)))
    H(S08, "Maclaurin series of cos x?", r'טור מקלורן של \(\cos x\)?', r'\(\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}\), לכל \(x\)',
      r'כלומר \(1 - \frac{x^2}{2} + \frac{x^4}{24} - \dots\): רק חזקות זוגיות, כי \(\cos\) זוגית.',
      check=lambda: chk_ser(math.cos, lambda k, v: (-1)**k*v**(2*k)/math.factorial(2*k)))
    def chk_ln():
        okk = all(abs(sum((-1)**(k + 1)*v**k/k for k in range(1, 4000)) - math.log(1 + v)) < 1e-3 for v in (-0.9, -0.3, 0.5, 1.0))
        return ok(okk and abs(1.1**4000/4000) > 1)       # |x| > 1: terms do not go to 0
    H(S08, "Maclaurin series of ln(1+x), and where does it equal the function?", r'טור מקלורן של \(\ln(1 + x)\), ומתי הוא שווה לפונקציה?',
      r'\(\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}x^n\), עבור \(-1 \lt x \le 1\)',
      r'עבור \(x = 1\) מקבלים \(\ln 2\). עבור \(|x| \gt 1\) האיברים לא שואפים לאפס.', check=chk_ln)
    H(S08, "Euler's formula?", 'נוסחת אוילר?', r'\(e^{ix} = \cos x + i\sin x\)',
      r'מציבים \(ix\) בטור של \(e^x\): החזקות הזוגיות נותנות את \(\cos x\), והאי-זוגיות את \(i\sin x\).',
      check=lambda: ok(all(abs(cmath.exp(1j*v) - (math.cos(v) + 1j*math.sin(v))) < 1e-12 for v in (-2.3, 0.4, 5.0))
                       and abs(sum((1j*0.4)**k/math.factorial(k) for k in range(40)) - cmath.exp(0.4j)) < 1e-14))

    # ================= 11 Powers =================
    H(S11, "Meaning of a^(m/n) (a > 0, n natural)?", r'מה פירוש \(a^{m/n}\), כאשר \(a \gt 0\) ו-\(n\) טבעי?', r'\(\left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}\)',
      r'כך חוקי החזקות ממשיכים לעבוד. עבור מעריך ממשי \(x\) מגדירים \(a^x\) כגבול של \(a^{r_n}\), כאשר \(r_n \to x\) רציונליים.',
      check=lambda: close((2.6**(1/3))**5, (2.6**5)**(1/3)) and close(2.6**(5/3), (2.6**(1/3))**5)
                    and close(2.6**math.sqrt(2), 2.6**(round(math.sqrt(2), 9)), 1e-8))

    # ================= 01 Functions =================
    H(S01, "Graph of f: X -> Y as a set?", r'הגרף של \(f: X \to Y\) כקבוצה?', r'\(\{(x, f(x)) : x \in X\}\), תת-קבוצה של \(X \times Y\)',
      r'\(X \times Y\) היא קבוצת כל הזוגות הסדורים \((x, y)\). גרף של פונקציה פוגש כל ישר אנכי לכל היותר פעם אחת.')
