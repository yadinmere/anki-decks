# Calculus 1: basic cards added in the Nov 12 audit, checked against the lecture notes (course 201-1-9671).
# Written directly in Hebrew. The first string after the subdeck is an English front, used ONLY for the note ID.
# H(sub, en_front, he_front, he_back, he_why, check=..., mistake=...)
import math
from fractions import Fraction
import sympy as sp
from helpers import ok, close

S01 = "01 Logic, induction and inequalities"
S02 = "02 Real numbers, sup and inf"
S03 = "03 Sequences"
S04 = "04 Limits of functions"
S05 = "05 Continuity"
S06 = "06 Derivatives"
S07 = "07 Mean value theorems"
S08 = "08 L'Hopital and Taylor"
S09 = "09 Investigating functions"
S10 = "10 Cauchy sequences, limsup, uniform continuity (check syllabus)"
S12 = "12 Series"
x = sp.Symbol('x', real=True)

def add(H):
    # ================= 01: functions, sums, proofs =================
    H(S01, "What makes a rule a function?", 'מה הופך התאמה לפונקציה?', r'לכל \(x\) בתחום מותאם \(y\) אחד ויחיד בטווח',
      'מותר ששני קלטים יקבלו אותו פלט; אסור שקלט אחד יקבל שני פלטים.')
    H(S01, "Domain, codomain and image of f: X -> Y?", r'תחום, טווח ותמונה של \(f: X \to Y\)?',
      r'תחום: \(X\). טווח: \(Y\). תמונה: \(\{f(x) : x \in X\}\), הערכים שבאמת מתקבלים',
      r'התמונה מוכלת בטווח; הן שוות בדיוק כאשר \(f\) על.')
    H(S01, "Composition g o f: definition and order?", r'הרכבה \(g\circ f\): ההגדרה והסדר?', r'\((g\circ f)(x) = g(f(x))\): קודם \(f\), אחר כך \(g\)',
      r'בדרך כלל \(g\circ f \ne f\circ g\). דוגמה: \(\sin(x^2)\) לעומת \(\sin^2 x\).',
      check=lambda: ok(abs(math.sin(1.3**2) - math.sin(1.3)**2) > 0.01))
    H(S01, "How do you prove a function is injective?", r'איך מוכיחים ש-\(f\) חח״ע?', r'מניחים \(f(x_1) = f(x_2)\) ומראים ש-\(x_1 = x_2\)',
      'כדי להפריך מספיקה דוגמה אחת: שני קלטים שונים עם אותו פלט.')
    H(S01, "How do you prove a function is surjective?", r'איך מוכיחים ש-\(f: X \to Y\) על?', r'לוקחים \(y \in Y\) כללי ומוצאים \(x \in X\) עם \(f(x) = y\)',
      r'בפועל פותרים את המשוואה \(f(x) = y\) עבור \(x\), ובודקים שהפתרון נמצא בתחום.')
    H(S01, "Inverse function: the two identities?", r'פונקציה הפוכה \(f^{-1}\): שתי הזהויות?', r'\(f^{-1}(f(x)) = x\) וגם \(f(f^{-1}(y)) = y\)',
      r'\(f^{-1}(y) = x\) בדיוק כאשר \(f(x) = y\). זו לא \(\frac{1}{f}\).', mistake=True)
    H(S01, "Graph of the inverse function?", r'הגרף של \(f^{-1}\) לעומת הגרף של \(f\)?', r'שיקוף סביב הישר \(y = x\)',
      r'הנקודה \((a, b)\) על הגרף של \(f\) הופכת ל-\((b, a)\).')
    H(S01, "Sigma notation: what does the sum from k=m to n mean?", r'מה פירוש \(\displaystyle\sum_{k=m}^{n} a_k\)?', r'\(a_m + a_{m+1} + \dots + a_n\)',
      r'האינדקס \(k\) הוא משתנה סרק: אפשר להחליף את שמו בלי לשנות את הסכום.')
    H(S01, "Sum 1 + 2 + ... + n?", r'\(1 + 2 + \dots + n = \;?\)', r'\(\dfrac{n(n+1)}{2}\)',
      r'מחברים את הסכום לעצמו בסדר הפוך: מקבלים \(n\) זוגות שכל אחד מהם \(n + 1\).',
      check=lambda: ok(all(sum(range(1, n + 1)) == n*(n + 1)//2 for n in range(1, 60))))
    H(S01, "Finite geometric sum?", r'סדרה הנדסית עם איבר ראשון \(a_1\) ומנה \(q \ne 1\): מהו סכום \(n\) האיברים הראשונים?', r'\(a_1\dfrac{1 - q^n}{1 - q}\)',
      r'כופלים את הסכום ב-\((1 - q)\): כל האיברים מצטמצמים חוץ מ-\(a_1\) ומ-\(a_1q^n\). כש-\(a_1 = 1\) זה \(1 + q + \dots + q^{n-1}\).',
      check=lambda: ok(all(sum(a1*Fraction(q)**k for k in range(n)) == a1*(1 - Fraction(q)**n)/(1 - Fraction(q)) for a1 in (1, Fraction(-3, 7), 5) for q in (Fraction(1, 3), Fraction(-5, 2), 4) for n in range(1, 9))))
    H(S01, "Binomial coefficient n choose k?", r'מקדם בינומי \(\binom{n}{k}\)?', r'\(\dfrac{n!}{k!\,(n-k)!}\)',
      r'מספר הדרכים לבחור \(k\) איברים מתוך \(n\), בלי חשיבות לסדר.',
      check=lambda: ok(all(math.comb(n, k) == math.factorial(n)//(math.factorial(k)*math.factorial(n - k)) for n in range(9) for k in range(n + 1))))
    H(S01, "Pascal's identity?", 'זהות פסקל?', r'\(\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}\)',
      r'או שהאיבר האחרון נבחר (ואז בוחרים עוד \(k - 1\)), או שלא (ואז בוחרים \(k\) מהשאר).',
      check=lambda: ok(all(math.comb(n, k) == math.comb(n - 1, k - 1) + math.comb(n - 1, k) for n in range(2, 12) for k in range(1, n))))
    H(S01, "Binomial theorem (Newton)?", 'הבינום של ניוטון?', r'\((x+y)^n = \displaystyle\sum_{k=0}^{n}\binom{n}{k}x^{n-k}y^k\)',
      r'בכל אחד מ-\(n\) הסוגריים בוחרים \(x\) או \(y\); יש \(\binom{n}{k}\) דרכים לבחור את \(y\) בדיוק \(k\) פעמים.',
      check=lambda: ok(all(abs((1.7 + (-0.6))**n - sum(math.comb(n, k)*1.7**(n - k)*(-0.6)**k for k in range(n + 1))) < 1e-9 for n in range(8))))
    H(S01, "Sum of all binomial coefficients of n?", r'\(\displaystyle\sum_{k=0}^{n}\binom{n}{k} = \;?\)', r'\(2^n\)',
      r'מציבים \(x = y = 1\) בבינום של ניוטון.',
      check=lambda: ok(all(sum(math.comb(n, k) for k in range(n + 1)) == 2**n for n in range(12))))
    H(S01, "Proof by contradiction: the structure?", 'הוכחה בשלילה: המבנה?', 'מניחים שהטענה לא נכונה, ומגיעים לסתירה',
      r'דוגמה קלאסית: \(\sqrt2\) אי-רציונלי. מניחים \(\sqrt2 = \frac mn\) שבר מצומצם, ומקבלים ש-\(m\) וגם \(n\) זוגיים.')
    H(S01, "How do you prove an 'if and only if' statement?", 'איך מוכיחים טענת "אם ורק אם"?', r'מוכיחים שני כיוונים: \(A \Rightarrow B\) וגם \(B \Rightarrow A\)',
      'כל כיוון הוא טענה נפרדת, ולפעמים אחד מהם קשה בהרבה מהשני.')
    H(S01, "Absolute value: |ab| and |a|^2?", r'ערך מוחלט: \(|ab| = \;?\) ו-\(|a|^2 = \;?\)', r'\(|ab| = |a||b|\) ו-\(|a|^2 = a^2\)',
      r'בגלל ש-\(|a|^2 = a^2\), אפשר להוכיח אי-שוויונות עם ערך מוחלט על ידי העלאה בריבוע.',
      check=lambda: ok(all(abs(abs(a*b) - abs(a)*abs(b)) < 1e-12 and abs(abs(a)**2 - a*a) < 1e-12 for a in (-2.5, 0.3, 4) for b in (-1.1, 7, 0))))
    H(S01, "What does |x| > a mean (a > 0)?", r'מה המשמעות של \(|x| \gt a\) עבור \(a \gt 0\)?', r'\(x \gt a\) או \(x \lt -a\)',
      r'המרחק של \(x\) מאפס גדול מ-\(a\), ולכן \(x\) נמצא מחוץ לקטע \([-a, a]\).')
    H(S01, "Multiplying an inequality by a negative number?", 'כפל של אי-שוויון במספר שלילי?', 'כיוון האי-שוויון מתהפך',
      r'דוגמה: \(2 \lt 3\) אבל \(-2 \gt -3\). לכן אסור לכפול בביטוי שהסימן שלו לא ידוע.', mistake=True)

    # ================= 02: real numbers =================
    H(S02, "Bounded set?", 'קבוצה חסומה?', r'חסומה מלעיל וגם מלרע: קיים \(M\) כך ש-\(|a| \le M\) לכל \(a \in A\)')
    H(S02, "Notation when a set is not bounded above?", 'מה מסמנים כשקבוצה אינה חסומה מלעיל?', r'\(\sup A = \infty\)',
      'זה רק סימון: אין מספר ממשי שהוא חסם מלעיל של הקבוצה.')
    H(S02, "If A is a subset of B: compare sup and inf?", r'אם \(A \subseteq B\): מה היחס בין הסופרמומים ובין האינפימומים?', r'\(\sup A \le \sup B\) וגם \(\inf A \ge \inf B\)',
      r'כל חסם מלעיל של \(B\) הוא גם חסם מלעיל של \(A\).')
    H(S02, "Floor function [x]?", r'הערך השלם \([x]\)?', r'המספר השלם הגדול ביותר שאינו גדול מ-\(x\): \([x] \le x \lt [x] + 1\)',
      r'משתמשים בו כדי לבחור \(N\) בהוכחות גבול, למשל \(N = [1/\varepsilon] + 1\).',
      check=lambda: ok(all(math.floor(v) <= v < math.floor(v) + 1 for v in (-2.5, -1, 0.2, 3, 7.99))))
    H(S02, "inf A in terms of a supremum?", r'\(\inf A\) בעזרת סופרמום?', r'\(\inf A = -\sup(-A)\), כאשר \(-A = \{-a : a \in A\}\)',
      'שיקוף סביב אפס הופך חסמים מלרע לחסמים מלעיל. לכן כל משפט על סופרמום נותן משפט על אינפימום.',
      check=lambda: ok(min([3, -1.5, 8]) == -max([-3, 1.5, -8])))

    # ================= 03: sequences =================
    H(S03, "Bounded sequence?", 'סדרה חסומה?', r'קיים \(M\) כך ש-\(|a_n| \le M\) לכל \(n\)')
    H(S03, "The limit definition in words ('almost all terms')?", 'הגדרת הגבול במילים ("כמעט כל האיברים")?',
      r'לכל \(\varepsilon \gt 0\), כל האיברים חוץ ממספר סופי נמצאים בקטע \((L - \varepsilon, L + \varepsilon)\)',
      'לכן שינוי של מספר סופי של איברים לא משנה את הגבול.')
    H(S03, "Proving a limit from the definition: the steps?", 'הוכחת גבול לפי ההגדרה: השלבים?',
      r'חוסמים את \(|a_n - L|\) מלמעלה בביטוי פשוט, ודורשים שהוא יהיה קטן מ-\(\varepsilon\) כדי למצוא \(N\)',
      r'מותר להגדיל את \(|a_n - L|\) בדרך: מספיק למצוא \(N\) כלשהו שעובד, לא את הקטן ביותר.')
    H(S03, "Limits and non-strict inequalities?", r'אם \(a_n \le b_n\) לכל \(n\) ושתי הסדרות מתכנסות?', r'\(\lim a_n \le \lim b_n\)')
    H(S03, "Does a strict inequality survive the limit?", r'אם \(a_n \lt b_n\) לכל \(n\): האם \(\lim a_n \lt \lim b_n\)?', r'לא בהכרח: רק \(\lim a_n \le \lim b_n\)',
      r'דוגמה: \(0 \lt \frac1n\) לכל \(n\), אבל שני הגבולות שווים ל-\(0\).', mistake=True)
    H(S03, "lim a_n = L > 0: what is known about the terms?", r'אם \(\lim a_n = L \gt 0\): מה ידוע על האיברים?', r'החל ממקום מסוים \(a_n \gt 0\), ואפילו \(a_n \gt L/2\)',
      r'בוחרים \(\varepsilon = L/2\) בהגדרת הגבול.')
    H(S03, "a_n -> L: does |a_n| -> |L|? And the converse?", r'אם \(a_n \to L\), האם \(|a_n| \to |L|\)? ולהפך?', r'כן; ההפך לא נכון (חוץ מהמקרה \(L = 0\))',
      r'דוגמה: \(|(-1)^n| \to 1\) אבל \((-1)^n\) לא מתכנסת. הכיוון הנכון נובע מאי-שוויון המשולש ההפוך.')
    H(S03, "Cantor's lemma (nested intervals)?", 'הלמה של קנטור?',
      r'אם \([a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]\) ו-\(b_n - a_n \to 0\), יש נקודה יחידה \(c\) ששייכת לכל הקטעים',
      r'\(a_n\) עולה וחסומה, \(b_n\) יורדת וחסומה, ושתיהן מתכנסות לאותו \(c\).')
    H(S03, "Cantor's lemma: does it hold for open intervals?", 'הלמה של קנטור: האם היא נכונה גם לקטעים פתוחים?', 'לא',
      r'דוגמה: הקטעים \((0, \frac1n)\) מקוננים ואורכם שואף לאפס, אבל אין נקודה ששייכת לכולם.', mistake=True)
    H(S03, "Root test for sequences?", r'מבחן השורש לסדרות עם \(a_n \ge 0\)?', r'אם \(\sqrt[n]{a_n} \to q \lt 1\) אז \(a_n \to 0\); אם \(q \gt 1\) אז \(a_n \to \infty\)',
      r'החל ממקום מסוים \(a_n \lt r^n\) עבור \(r \lt 1\) כלשהו. כאשר \(q = 1\) המבחן לא מכריע.')
    H(S03, "Limit of (1 + x/n)^n?", r'\(\left(1 + \frac{x}{n}\right)^n \to \;?\)', r'\(e^x\)',
      r'עבור \(x = 1\) זו ההגדרה של \(e\). כך מטפלים בגבולות מהצורה \(1^\infty\).',
      check=lambda: ok(all(abs((1 + v/1e7)**1e7 - math.exp(v)) < 1e-5*math.exp(v) + 1e-6 for v in (-2, 0.5, 3))))
    H(S03, "Arithmetic of infinite limits: which forms are defined?", 'אריתמטיקה של גבולות אינסופיים: אילו צורות מוגדרות?',
      r'\(\infty + \infty = \infty\) וגם \(\infty\cdot\infty = \infty\) וגם \(c\cdot\infty = \infty\) עבור \(c \gt 0\)',
      r'הצורות \(\infty - \infty\) ו-\(0\cdot\infty\) ו-\(\frac\infty\infty\) אינן מוגדרות: התוצאה תלויה בסדרות עצמן.')
    H(S03, "a_n >= b_n and b_n -> infinity?", r'אם \(a_n \ge b_n\) ו-\(b_n \to \infty\)?', r'\(a_n \to \infty\)',
      'זה "חצי סנדוויץ׳": לאינסוף מספיק חסם מצד אחד.')
    H(S03, "Bounded sequence plus a sequence tending to infinity?", r'סדרה חסומה ועוד סדרה ששואפת ל-\(\infty\)?', r'הסכום שואף ל-\(\infty\)',
      r'אם \(|a_n| \le M\) אז \(a_n + b_n \ge b_n - M\), וזה שואף לאינסוף.')
    H(S03, "Does every divergent sequence tend to infinity?", r'האם כל סדרה מתבדרת שואפת ל-\(\infty\) או ל-\(-\infty\)?', 'לא',
      r'דוגמה: \((-1)^n\) חסומה ומתבדרת. גם \(n(-1)^n\) לא שואפת לאף אחד מהם.', mistake=True)
    H(S03, "Unbounded vs tending to infinity?", r'לא חסומה מלעיל לעומת שואפת ל-\(\infty\)?', r'שואפת ל-\(\infty\) גוררת לא חסומה, אבל לא להפך',
      r'דוגמה: \(0, 1, 0, 2, 0, 3, \dots\) לא חסומה, אבל לא שואפת לאינסוף.', mistake=True)
    H(S03, "Subsequence: the definition?", 'תת-סדרה: ההגדרה?', r'\(a_{n_k}\) עם אינדקסים עולים ממש \(n_1 \lt n_2 \lt n_3 \lt \dots\)',
      r'בוחרים חלק מהאיברים ושומרים על הסדר שלהם. תמיד \(n_k \ge k\).')
    H(S03, "Even and odd subsequences converge to the same limit?", r'אם \(a_{2k} \to L\) וגם \(a_{2k-1} \to L\)?', r'\(a_n \to L\)',
      r'הזוגיים והאי-זוגיים יחד מכסים את כל האיברים. כך מטפלים בסדרות עם \((-1)^n\).')
    H(S03, "Bounded sequence with exactly one partial limit?", 'סדרה חסומה שיש לה גבול חלקי יחיד?', 'מתכנסת לגבול הזה',
      'אחרת אינסוף איברים נשארים רחוקים ממנו, ולפי בולצאנו-ויירשטראס יש להם גבול חלקי נוסף.')
    H(S03, "Increasing sequence that is not bounded above?", 'סדרה עולה שאינה חסומה מלעיל?', r'שואפת ל-\(\infty\)',
      'לכן לסדרה מונוטונית תמיד יש גבול: סופי או אינסופי.')

    # ================= 04: limits of functions =================
    H(S04, "Squeeze theorem for functions?", 'כלל הסנדוויץ׳ לפונקציות?', r'אם \(f(x) \le g(x) \le h(x)\) ליד \(x_0\) ו-\(f, h \to L\), אז \(g \to L\)',
      r'מספיק שהאי-שוויון יתקיים בסביבה של \(x_0\), ולא בכל התחום.')
    H(S04, "The basic inequality for 0 < x < pi/2?", r'האי-שוויון הבסיסי עבור \(0 \lt x \lt \frac\pi2\)?', r'\(\sin x \lt x \lt \tan x\)',
      r'השוואת שטחים במעגל היחידה: משולש, גזרה ומשולש גדול. ממנו מוכיחים ש-\(\frac{\sin x}{x} \to 1\).',
      check=lambda: ok(all(math.sin(v) < v < math.tan(v) for v in (0.01, 0.5, 1.0, 1.5))))
    H(S04, "A bound on |sin x| valid for every x?", r'חסם על \(|\sin x|\) שנכון לכל \(x\)?', r'\(|\sin x| \le |x|\)',
      r'ממנו נובע ש-\(\sin\) רציפה: \(|\sin x - \sin x_0| \le |x - x_0|\).',
      check=lambda: ok(all(abs(math.sin(v)) <= abs(v) for v in (-9, -1, -0.1, 0, 0.3, 2, 50))))
    H(S04, "Infinite limit of a function at a point: definition?", r'\(\displaystyle\lim_{x\to x_0} f(x) = \infty\): ההגדרה?',
      r'\(\forall M\ \exists\delta \gt 0:\)<br>\(0 \lt |x - x_0| \lt \delta \Rightarrow f(x) \gt M\)')
    H(S04, "Right-hand limit: what changes in the definition?", r'גבול מימין \(\displaystyle\lim_{x\to x_0^+} f(x) = L\): מה משתנה בהגדרה?', r'דורשים רק \(x_0 \lt x \lt x_0 + \delta\)',
      r'מסתכלים רק על נקודות מימין ל-\(x_0\). בגבול משמאל: \(x_0 - \delta \lt x \lt x_0\).')
    H(S04, "f has a finite limit at x0: what follows near x0?", r'אם ל-\(f\) יש גבול סופי ב-\(x_0\)?', r'\(f\) חסומה בסביבה מנוקבת של \(x_0\)',
      r'עם \(\varepsilon = 1\): קרוב ל-\(x_0\) מתקיים \(|f(x)| \lt |L| + 1\).')
    H(S04, "Dirichlet function?", 'פונקציית דיריכלה?', r'\(D(x) = 1\) עבור \(x\) רציונלי, ו-\(D(x) = 0\) עבור \(x\) אי-רציונלי',
      'אין לה גבול באף נקודה, כי ליד כל נקודה יש רציונליים וגם אי-רציונליים. זו דוגמה נגדית שימושית.')
    H(S04, "When may a limit be moved inside a function?", r'מתי \(\lim f(g(x)) = f(\lim g(x))\)?', r'כאשר \(\lim g(x) = b\) קיים ו-\(f\) רציפה ב-\(b\)',
      r'כך מכניסים גבול לתוך \(\ln\), לתוך שורש או לתוך אקספוננט.')
    H(S04, "Limit as x -> infinity: a useful substitution?", r'גבול כאשר \(x \to \infty\): הצבה שימושית?', r'\(t = \frac1x\), ואז \(t \to 0^+\)',
      'כך הופכים גבול באינסוף לגבול בנקודה, ואפשר להשתמש בטיילור סביב אפס.')
    H(S04, "Cauchy criterion for the limit of a function?", r'קריטריון קושי לגבול של \(f\) ב-\(x_0\)?',
      r'הגבול קיים אם ורק אם לכל \(\varepsilon \gt 0\) יש סביבה מנוקבת של \(x_0\) שבה \(|f(x) - f(y)| \lt \varepsilon\) לכל \(x, y\)',
      'כמו בסדרות: מאפשר להוכיח שגבול קיים בלי לדעת מהו.')

    # ================= 05: continuity =================
    H(S05, "Continuity at x0: epsilon-delta definition?", r'רציפות ב-\(x_0\): הגדרת אפסילון-דלתא?',
      r'\(\forall\varepsilon \gt 0\ \exists\delta \gt 0:\)<br>\(|x - x_0| \lt \delta\)<br>\(\Rightarrow |f(x) - f(x_0)| \lt \varepsilon\)',
      r'בניגוד להגדרת הגבול, כאן אין דרישה \(0 \lt |x - x_0|\): הנקודה \(x_0\) עצמה משתתפת.')
    H(S05, "f continuous at x0 with f(x0) > 0?", r'אם \(f\) רציפה ב-\(x_0\) ו-\(f(x_0) \gt 0\)?', r'יש סביבה של \(x_0\) שבה \(f(x) \gt 0\)',
      r'בוחרים \(\varepsilon = f(x_0)/2\) בהגדרת הרציפות. זה צעד נפוץ מאוד בהוכחות.')
    H(S05, "Continuity on a closed interval [a,b]: meaning?", r'\(f\) רציפה בקטע סגור \([a,b]\): מה הכוונה?', r'רציפה בכל נקודה פנימית, רציפה מימין ב-\(a\), ורציפה משמאל ב-\(b\)',
      'בקצוות אפשר להתקרב רק מצד אחד.')
    H(S05, "Which discontinuities can a monotone function have?", 'אילו נקודות אי-רציפות יכולות להיות לפונקציה מונוטונית?', 'רק קפיצות (אי-רציפות מסוג ראשון)',
      'לפונקציה מונוטונית הגבולות החד-צדדיים תמיד קיימים: הם הסופרמום והאינפימום של הערכים מכל צד.')
    H(S05, "Image of a closed interval under a continuous function?", r'התמונה של קטע סגור \([a,b]\) תחת \(f\) רציפה?', r'קטע סגור \([m, M]\), כאשר \(m\) המינימום ו-\(M\) המקסימום',
      r'ויירשטראס נותן את \(m\) ואת \(M\), ומשפט ערך הביניים נותן את כל הערכים שביניהם.')
    H(S05, "Monotone function on an interval whose image is an interval?", 'פונקציה מונוטונית בקטע, שהתמונה שלה היא קטע?', 'היא רציפה',
      'קפיצה הייתה משאירה "חור" בתמונה.')
    H(S05, "How do you show an equation f(x) = g(x) has a solution?", r'איך מראים שלמשוואה \(f(x) = g(x)\) יש פתרון?',
      r'מגדירים \(h = f - g\), מוצאים שתי נקודות שבהן ל-\(h\) סימנים הפוכים, ומשתמשים במשפט ערך הביניים',
      r'צריך לוודא ש-\(h\) רציפה בקטע שבין שתי הנקודות.')
    H(S05, "Which elementary functions are continuous?", 'אילו פונקציות אלמנטריות רציפות?',
      r'פולינומים, \(\sin\), \(\cos\), \(e^x\), \(\ln x\), שורשים, וכל סכום, מכפלה, מנה והרכבה שלהם, בכל תחום ההגדרה',
      'לכן בנקודה שבה פונקציה כזאת מוגדרת, מחשבים את הגבול פשוט על ידי הצבה.')
    H(S05, "Bisection method for finding a root?", 'שיטת החצייה למציאת שורש?', r'חוצים את הקטע שוב ושוב, וממשיכים תמיד בחצי שבקצותיו ל-\(f\) סימנים הפוכים',
      'אורך הקטעים שואף לאפס, ולפי הלמה של קנטור הם מתכנסים לנקודה אחת, שהיא שורש.')

    # ================= 06: derivatives =================
    H(S06, "Geometric meaning of the derivative?", r"המשמעות הגאומטרית של \(f'(x_0)\)?", r'שיפוע המשיק לגרף בנקודה \((x_0, f(x_0))\)',
      'הוא הגבול של שיפועי המיתרים דרך הנקודה, כשהנקודה השנייה מתקרבת אליה.')
    H(S06, "Differentiability as a linear approximation with an error term?", r'גזירות ב-\(x\) בצורת "קירוב ליניארי עם שגיאה"?',
      r"\(f(x + h) - f(x)\)<br>\(= f'(x)\,h + \alpha(h)\,h\)<br>כאשר \(\alpha(h) \to 0\)",
      r'השגיאה קטנה מהר יותר מ-\(h\). מכאן נובע מיד שגזירה גוררת רציפה.')
    H(S06, "Derivative of an even function? Of an odd function?", 'הנגזרת של פונקציה זוגית? ושל אי-זוגית?', 'של זוגית: אי-זוגית. של אי-זוגית: זוגית',
      r"גוזרים את \(f(-x) = f(x)\) בעזרת כלל השרשרת ומקבלים \(-f'(-x) = f'(x)\).",
      check=lambda: ok(all(sp.simplify(sp.diff(e, x).subs(x, -x) + sp.diff(e, x)) == 0 for e in (x**4 + sp.cos(x), x**2*sp.exp(x**2)))
                       and all(sp.simplify(sp.diff(o, x).subs(x, -x) - sp.diff(o, x)) == 0 for o in (x**3 + sp.sin(x), x*sp.cos(x)))))
    H(S06, "Darboux's theorem?", 'משפט דרבו?', r"אם \(f\) גזירה ב-\([a,b]\), אז \(f'\) מקבלת כל ערך שבין \(f'(a)\) ל-\(f'(b)\)",
      'לנגזרת יש תכונת ערך הביניים גם כשהיא לא רציפה. לכן לנגזרת אין אי-רציפות מסוג קפיצה.')
    H(S06, "f continuous at x0 and f'(x) has a limit L as x -> x0?", r"אם \(f\) רציפה ב-\(x_0\), גזירה בכל נקודה אחרת בסביבה שלו, ו-\(\displaystyle\lim_{x\to x_0} f'(x) = L\) (מספר סופי)?", r"\(f\) גזירה ב-\(x_0\) ו-\(f'(x_0) = L\)",
      r"לפי לגרנז׳ על הקטע שבין \(x_0\) ל-\(x\), מנת ההפרשים שווה ל-\(f'(c)\) עבור \(c\) שמתקרב ל-\(x_0\). זה שימושי לפונקציות מפוצלות.")
    H(S06, "If the limit of f' at x0 doesn't exist, is f not differentiable there?", r"אם \(\displaystyle\lim_{x\to x_0} f'(x)\) לא קיים, האם \(f\) לא גזירה ב-\(x_0\)?", 'לא בהכרח: צריך לבדוק לפי ההגדרה',
      r'דוגמה: \(x^2\sin\frac1x\) גזירה ב-\(0\), למרות שלנגזרת שלה אין שם גבול.', mistake=True)

    # ================= 07: mean value theorems =================
    H(S07, "f' = g' on an interval?", r"אם \(f' = g'\) בקטע?", r'\(f = g + C\) עבור קבוע \(C\)', r'להפרש \(f - g\) יש נגזרת אפס, ולכן הוא קבוע.')
    H(S07, "f' >= 0 on an interval is equivalent to?", r"\(f' \ge 0\) בקטע: למה זה שקול?", r'\(f\) עולה (במובן הרחב) בקטע',
      r"כאן יש אם ורק אם. לעלייה ממש יש רק כיוון אחד: \(f' \gt 0\) גורר עולה ממש.")
    H(S07, "Between two roots of a differentiable f, what about f'?", r"בין שני שורשים של \(f\) גזירה: מה ידוע על \(f'\)?", r"ל-\(f'\) יש שורש ביניהם",
      r"לפי רול. לכן אם ל-\(f'\) יש לכל היותר \(k\) שורשים, ל-\(f\) יש לכל היותר \(k + 1\).")
    H(S07, "How do you prove an equation has exactly one solution?", 'איך מוכיחים שלמשוואה יש פתרון יחיד?', 'קיום: משפט ערך הביניים. יחידות: מונוטוניות ממש, או רול',
      'אם היו שני פתרונות, לפי רול הנגזרת הייתה מתאפסת ביניהם. מראים שזה לא קורה.')

    # ================= 08: Taylor =================
    H(S08, "Arithmetic of little-o as x -> 0?", r'חשבון של \(o\) קטן כאשר \(x \to 0\)?', r'\(o(x^n) + o(x^n) = o(x^n)\) וגם \(x^m\cdot o(x^n) = o(x^{n+m})\)',
      r'זה סימון למשפחה של פונקציות ולא מספר: לכן \(o(x^n) - o(x^n)\) הוא \(o(x^n)\), ולא אפס.')
    H(S08, "When does the Taylor series of f converge to f(x)?", r'מתי טור טיילור של \(f\) מתכנס ל-\(f(x)\)?', r'בדיוק כאשר השארית \(R_n(x) \to 0\) כאשר \(n \to \infty\)',
      r'מספיק שיש \(M\) אחד שחוסם את כל הנגזרות בקטע: אז \(|R_n| \le \frac{M|x - x_0|^{n+1}}{(n+1)!} \to 0\).',
      check=lambda: ok(all(abs(M * d**(m + 1) / math.factorial(m + 1)) < 1e-6 for M in (1, 5) for d in (0.5, 2.0) for m in (60,)) and
                       all(M * d**(m + 1) / math.factorial(m + 1) > 1e3 for M in (5,) for d in (50.0,) for m in (3,))))
    H(S08, "Is an infinitely differentiable function always equal to its Taylor series?", 'האם פונקציה שגזירה אינסוף פעמים תמיד שווה לטור טיילור שלה?', 'לא',
      r'דוגמה: \(f(x) = e^{-1/x^2}\) עם \(f(0) = 0\). כל הנגזרות ב-\(0\) מתאפסות, ולכן הטור הוא אפס, אבל \(f\) אינה אפס.', mistake=True,
      check=lambda: ok(all(sp.limit(sp.diff(sp.exp(-1/x**2), x, k), x, 0) == 0 for k in range(4))))

    # ================= 09: investigating functions =================
    H(S09, "Local maximum: the definition?", 'נקודת מקסימום מקומי: ההגדרה?', r'יש סביבה של \(x_0\) שבה \(f(x) \le f(x_0)\) לכל \(x\)',
      'מקסימום מקומי משווה רק לנקודות קרובות. מקסימום מוחלט משווה לכל התחום.')
    H(S09, "Higher-order derivative test?", r"אם \(f'(x_0) = \dots = f^{(n-1)}(x_0) = 0\) ו-\(f^{(n)}(x_0) \ne 0\)?",
      r'\(n\) זוגי: קיצון (מינימום אם \(f^{(n)}(x_0) \gt 0\)). \(n\) אי-זוגי: אין קיצון',
      r'לפי טיילור, ליד \(x_0\) ההפרש \(f(x) - f(x_0)\) מתנהג כמו \(\frac{f^{(n)}(x_0)}{n!}(x - x_0)^n\).')
    H(S09, "Investigating a function: what do you check?", 'חקירת פונקציה: מה בודקים?', 'תחום הגדרה, נקודות חשודות לקיצון, תחומי עלייה וירידה, וסיווג כל נקודת קיצון',
      r"הסימן של \(f'\) נותן את העלייה והירידה ומסווג את הנקודות החשודות; אפשר גם להיעזר ב-\(f''\) או בנגזרות גבוהות יותר.")

    # ================= 10: Cauchy, limsup, uniform continuity =================
    H(S10, "limsup as a limit of suprema?", r'נוסחה ל-\(\limsup a_n\) בעזרת סופרמום (סדרה חסומה)?', r'\(\limsup a_n =\)<br>\(\displaystyle\lim_{n\to\infty}\sup\{a_n, a_{n+1}, \dots\}\)',
      r'הסופרמום של "הזנב" יורד עם \(n\) וחסום, ולכן הגבול קיים.')
    H(S10, "Is every Cauchy sequence bounded?", 'האם כל סדרת קושי חסומה?', 'כן',
      r'עם \(\varepsilon = 1\): החל מ-\(N\) כל האיברים במרחק קטן מ-\(1\) מ-\(a_N\), ולפניו יש רק מספר סופי של איברים.')
    H(S10, "Contraction condition on consecutive differences?", r'אם \(|a_{n+2} - a_{n+1}| \le r\,|a_{n+1} - a_n|\) עם \(0 \lt r \lt 1\)?', 'הסדרה היא סדרת קושי, ולכן מתכנסת',
      'ההפרשים קטנים לפחות כמו סדרה הנדסית, והסכום שלהם חסום על ידי טור הנדסי מתכנס.')
    H(S10, "How do you show f is NOT uniformly continuous?", r'איך מראים ש-\(f\) לא רציפה במידה שווה?', r'מוצאים סדרות עם \(x_n - y_n \to 0\) אבל \(|f(x_n) - f(y_n)| \ge \varepsilon_0\)',
      r'דוגמה: \(f(x) = \frac1x\) ב-\((0,1)\) עם \(x_n = \frac1n\) ו-\(y_n = \frac{1}{2n}\): ההפרש בין הערכים הוא \(n\).',
      check=lambda: ok(all(abs(1/(1/n) - 1/(1/(2*n))) == n for n in (2, 5, 40))))

    # ================= 12: series (new subdeck) =================
    H(S12, "Series: what does 'converges' mean?", r'טור \(\displaystyle\sum_{n=1}^{\infty} a_n\): מה פירוש "מתכנס"?',
      r'סדרת הסכומים החלקיים \(S_n = a_1 + \dots + a_n\) מתכנסת; הגבול שלה הוא סכום הטור',
      r'טור הוא בעצם סדרה: כל מה שידוע על סדרות חל על \(S_n\).')
    H(S12, "Necessary condition for a series to converge?", r'התנאי ההכרחי להתכנסות של \(\sum a_n\)?', r'\(a_n \to 0\)',
      r'כי \(a_n = S_n - S_{n-1}\), ושני המחוברים שואפים לאותו גבול.')
    H(S12, "a_n -> 0: does the series converge?", r'אם \(a_n \to 0\), האם \(\sum a_n\) מתכנס?', 'לא בהכרח',
      r'דוגמה: הטור ההרמוני \(\sum\frac1n\) מתבדר, למרות ש-\(\frac1n \to 0\).', mistake=True)
    H(S12, "Geometric series: when does it converge, and to what?", r'טור הנדסי \(\displaystyle\sum_{n=1}^{\infty} a_1q^{n-1}\) עם \(a_1 \ne 0\): מתי מתכנס ולמה?', r'מתכנס בדיוק כאשר \(|q| \lt 1\), והסכום הוא \(\dfrac{a_1}{1-q}\)',
      r'\(S_n = a_1\frac{1 - q^n}{1 - q}\), ו-\(q^n \to 0\) רק כאשר \(|q| \lt 1\). הסכום הוא האיבר הראשון חלקי \(1 - q\).',
      check=lambda: ok(all(abs(sum(a1*q**(n - 1) for n in range(1, 400)) - a1/(1 - q)) < 1e-9 for a1 in (1, -3, 0.5) for q in (0.5, -0.7, 0.9))))
    H(S12, "Harmonic series?", r'הטור ההרמוני \(\sum\frac1n\)?', r'מתבדר (ל-\(\infty\))',
      r'מקבצים: \(\frac{1}{n+1} + \dots + \frac{1}{2n} \ge \frac12\), ולכן הסכומים החלקיים אינם חסומים.',
      check=lambda: ok(all(sum(1/k for k in range(n + 1, 2*n + 1)) >= 0.5 for n in (1, 2, 7, 100, 3000))))
    H(S12, "p-series: when does it converge?", r'הטור \(\sum\frac{1}{n^p}\): מתי מתכנס?', r'בדיוק כאשר \(p \gt 1\)',
      'נובע ממבחן העיבוי. זה הטור שאליו משווים הכי הרבה.')
    H(S12, "Telescoping series: how do you sum it?", r'טור טלסקופי \(\sum (b_n - b_{n+1})\): איך מסכמים?', r'\(S_n = b_1 - b_{n+1}\), ולכן הסכום הוא \(b_1 - \lim b_n\)',
      r'דוגמה: \(\frac{1}{n(n+1)} = \frac1n - \frac{1}{n+1}\), ולכן \(\sum\frac{1}{n(n+1)} = 1\).',
      check=lambda: ok(abs(sum(1/(n*(n + 1)) for n in range(1, 200001)) - 1) < 1e-5))
    H(S12, "Cauchy criterion for series?", 'קריטריון קושי לטורים?',
      r'מתכנס אם ורק אם לכל \(\varepsilon \gt 0\) יש \(N\) כך ש-\(|a_{n+1} + \dots + a_{n+p}| \lt \varepsilon\) לכל \(n \gt N\) ולכל \(p\)',
      r'זה קריטריון קושי לסדרה \(S_n\), כי \(S_{n+p} - S_n = a_{n+1} + \dots + a_{n+p}\).')
    H(S12, "Sum and scalar multiple of convergent series?", r'אם \(\sum a_n = A\) ו-\(\sum b_n = B\) מתכנסים?', r'\(\sum(a_n + b_n) = A + B\) וגם \(\sum c\,a_n = cA\)',
      r'זו אריתמטיקה של גבולות על הסכומים החלקיים. למכפלה \(\sum a_nb_n\) אין כלל כזה.')
    H(S12, "Changing finitely many terms of a series?", 'שינוי או השמטה של מספר סופי של איברים בטור?', 'לא משנה אם הטור מתכנס (אבל משנה את הסכום)',
      'ההתכנסות נקבעת רק על ידי "הזנב" של הטור.')
    H(S12, "Tail of a convergent series?", r'הזנב \(r_m = \displaystyle\sum_{n=m+1}^{\infty} a_n\) של טור מתכנס?', r'\(r_m \to 0\) כאשר \(m \to \infty\)',
      r'כי \(r_m = S - S_m\), ו-\(S_m \to S\).')
    H(S12, "Series with non-negative terms: when does it converge?", r'טור חיובי (\(a_n \ge 0\)): מתי מתכנס?', 'בדיוק כאשר סדרת הסכומים החלקיים חסומה',
      r'\(S_n\) עולה, וסדרה עולה מתכנסת בדיוק כשהיא חסומה. אחרת הסכום הוא \(\infty\).')
    H(S12, "Comparison test?", r'מבחן ההשוואה עבור \(0 \le a_n \le b_n\)?', r'אם \(\sum b_n\) מתכנס אז \(\sum a_n\) מתכנס; אם \(\sum a_n\) מתבדר אז \(\sum b_n\) מתבדר',
      'מספיק שהאי-שוויון יתקיים החל ממקום מסוים.')
    H(S12, "Limit comparison test?", 'מבחן ההשוואה הגבולי לטורים חיוביים?', r'אם \(\frac{a_n}{b_n} \to L\) עם \(0 \lt L \lt \infty\), שני הטורים מתכנסים יחד או מתבדרים יחד',
      r'כך מחליפים טור מסובך בטור פשוט שמתנהג כמוהו, למשל \(\frac{n}{n^3+1}\) מול \(\frac{1}{n^2}\).')
    H(S12, "Root test (Cauchy)?", r'מבחן השורש של קושי עבור \(a_n \ge 0\)?', r'אם \(\limsup\sqrt[n]{a_n} = q\): מתכנס כאשר \(q \lt 1\), מתבדר כאשר \(q \gt 1\)',
      r'כאשר \(q \lt 1\) משווים לטור הנדסי. כאשר \(q = 1\) המבחן לא מכריע.')
    H(S12, "Ratio test (d'Alembert)?", r'מבחן המנה של דלמבר עבור \(a_n \gt 0\)?', r'אם \(\frac{a_{n+1}}{a_n} \to q\): מתכנס כאשר \(q \lt 1\), מתבדר כאשר \(q \gt 1\)',
      r'כאשר \(q = 1\) המבחן לא מכריע: גם ל-\(\sum\frac1n\) וגם ל-\(\sum\frac{1}{n^2}\) יש \(q = 1\).')
    H(S12, "Ratio below 1 for every n: does the series converge?", r'אם \(\frac{a_{n+1}}{a_n} \lt 1\) לכל \(n\), האם הטור מתכנס?', r'לא בהכרח: צריך \(\frac{a_{n+1}}{a_n} \le q\) עבור \(q \lt 1\) קבוע',
      r'בטור ההרמוני המנה \(\frac{n}{n+1}\) קטנה מ-\(1\) אבל שואפת ל-\(1\), והטור מתבדר.', mistake=True)
    H(S12, "Ratio test or root test: which one when?", 'מתי כדאי מבחן המנה ומתי מבחן השורש?', r'מנה: כשיש עצרת או מכפלות. שורש: כשיש חזקה \(n\)-ית',
      r'שניהם משווים לטור הנדסי, ולכן שניהם לא מכריעים בטורים כמו \(\sum\frac{1}{n^p}\).')
    H(S12, "Cauchy condensation test?", r'מבחן העיבוי של קושי (\(a_n\) חיובית ויורדת)?', r'\(\sum a_n\) מתכנס אם ורק אם \(\sum 2^n a_{2^n}\) מתכנס',
      r'עבור \(a_n = \frac{1}{n^p}\) מקבלים טור הנדסי עם מנה \(2^{1-p}\), שמתכנס בדיוק כאשר \(p \gt 1\).',
      check=lambda: ok(all(abs(2**n*(2**n)**(-p) - (2**(1 - p))**n) < 1e-12 for n in range(1, 8) for p in (0.5, 1, 2.5))))
    H(S12, "Leibniz test for alternating series?", r'מבחן לייבניץ לטור מתחלף \(\sum(-1)^{n+1}a_n\)?', r'אם \(a_n\) יורדת ו-\(a_n \to 0\), הטור מתכנס',
      r'הסכומים החלקיים הזוגיים עולים, האי-זוגיים יורדים, והמרחק ביניהם \(a_n\) שואף לאפס.')
    H(S12, "Leibniz series: error bound after m terms?", r'טור לייבניץ: חסם על השגיאה אחרי \(m\) איברים?', r'\(|S - S_m| \le a_{m+1}\)',
      'השגיאה קטנה מהאיבר הראשון שהושמט, והסימן שלה כסימנו.',
      check=lambda: ok(all(abs(math.log(2) - sum((-1)**(n + 1)/n for n in range(1, m + 1))) <= 1/(m + 1) for m in (1, 2, 3, 10, 57, 400))))
    H(S12, "Absolute vs conditional convergence?", 'התכנסות בהחלט לעומת התכנסות בתנאי?', r'בהחלט: \(\sum|a_n|\) מתכנס. בתנאי: \(\sum a_n\) מתכנס אבל \(\sum|a_n|\) מתבדר',
      r'דוגמה להתכנסות בתנאי: \(\sum\frac{(-1)^{n+1}}{n}\).')
    H(S12, "Does absolute convergence imply convergence?", 'האם התכנסות בהחלט גוררת התכנסות?', 'כן',
      r'לפי קריטריון קושי ואי-שוויון המשולש:<br>\(|a_{n+1} + \dots + a_{n+p}|\)<br>\(\le |a_{n+1}| + \dots + |a_{n+p}|\)')
    H(S12, "A general series: in what order do you test it?", r'טור כללי \(\sum a_n\): סדר הבדיקות?', r'קודם: האם \(a_n \to 0\)? אחר כך התכנסות בהחלט (מבחני טורים חיוביים), ואם לא, לייבניץ',
      r'מבחני ההשוואה, המנה והשורש מיועדים לטורים חיוביים, ולכן מפעילים אותם על \(\sum|a_n|\).')
    H(S12, "Rearranging the terms of an absolutely convergent series?", 'שינוי סדר האיברים בטור שמתכנס בהחלט?', 'לא משנה את הסכום',
      'בטור שמתכנס בתנאי זה לא נכון: לפי משפט רימן אפשר לסדר אותו מחדש כך שיתכנס לכל מספר.')
    H(S12, "Sum of the alternating harmonic series?", r'\(\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n} = \;?\)', r'\(\ln 2\)',
      r'זה טור טיילור של \(\ln(1+x)\) ב-\(x = 1\). הוא מתכנס בתנאי בלבד.',
      check=lambda: ok(abs(sum((-1)**(n + 1)/n for n in range(1, 200001)) - math.log(2)) < 1e-5))
    H(S12, "Why does the series of x^n/n! converge for every x?", r'למה \(\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}\) מתכנס לכל \(x\)?', r'לפי מבחן המנה: \(\frac{|x|}{n+1} \to 0 \lt 1\)',
      r'ההתכנסות היא בהחלט. הסכום הוא \(e^x\).',
      check=lambda: ok(all(abs(sum(v**n/math.factorial(n) for n in range(80)) - math.exp(v)) < 1e-9*max(1, math.exp(v)) for v in (-3, 0.5, 6))))
    # ================= Nov 17: interval notation (he met \((0,1)\) on a card without a card that explains it) =================
    H(S02, "Interval notation: open (a,b) vs closed [a,b]?", r'סימון קטעים: \((a,b)\) לעומת \([a,b]\)?',
      r'\((a,b)\): כל \(x\) עם \(a \lt x \lt b\)<br>\([a,b]\): כל \(x\) עם \(a \le x \le b\)',
      'סוגר עגול: הקצה לא שייך לקטע (קטע פתוח). סוגר מרובע: הקצה שייך לקטע (קטע סגור).')
    H(S02, "Half-open interval (a,b]?", r'מה פירוש \((a,b]\)?', r'כל \(x\) עם \(a \lt x \le b\): \(b\) שייך לקטע, \(a\) לא',
      r'כל קצה נקבע לפי הסוגר שלו. ליד \(\infty\) הסוגר תמיד עגול, למשל \([0,\infty)\), כי \(\infty\) אינו מספר.')
    H(S02, "In calculus, is (0,1) a point or an interval?", r'האם \((0,1)\) הוא נקודה או קטע?', 'בחדו״א על הישר: קטע. במישור אותו סימון הוא נקודה',
      'ההקשר קובע. כשכתוב קבוצה, סופרמום או "בקטע", הכוונה לקטע.', mistake=True)
    # ================= Nov 19: sum of squares (he needed it for a limit and the deck had no card) =================
    H(S01, "Sum of squares 1^2 + 2^2 + ... + n^2?", r'\(1^2 + 2^2 + \dots + n^2 = \;?\)', r'\(\dfrac{n(n+1)(2n+1)}{6}\)',
      r'מוכיחים באינדוקציה. בדיקה: עבור \(n = 2\) מתקבל \(1 + 4 = 5 = \frac{2\cdot3\cdot5}{6}\).',
      check=lambda: ok(all(sum(k*k for k in range(1, n + 1)) == n*(n + 1)*(2*n + 1)//6 for n in range(1, 80))
                       and 1 + 4 == 5 == 2*3*5//6))
    H(S01, "How to sum only the odd squares 1^2 + 3^2 + ... + (2n-1)^2?", r'איך מחשבים \(1^2 + 3^2 + \dots + (2n-1)^2\)?',
      r'כל הריבועים עד \((2n)^2\), פחות הזוגיים:<br>\(2^2 + 4^2 + \dots + (2n)^2\)<br>\(= 4\,(1^2 + 2^2 + \dots + n^2)\)',
      r'כל ריבוע זוגי הוא \((2k)^2 = 4k^2\), ולכן אפשר להוציא \(4\) כגורם משותף מכל האיברים.',
      check=lambda: ok(all(sum((2*k)**2 for k in range(1, n + 1)) == 4*sum(k*k for k in range(1, n + 1))
                           and sum((2*k - 1)**2 for k in range(1, n + 1)) == sum(k*k for k in range(1, 2*n + 1)) - sum((2*k)**2 for k in range(1, n + 1))
                           for n in range(1, 60))))
    H(S01, "Leading term of 1^2 + ... + n^2 (for limits)?", r'מה האיבר המוביל של \(1^2 + 2^2 + \dots + n^2\) (לחישוב גבולות)?', r'\(\dfrac{n^3}{3}\)',
      r'פותחים את \(\frac{n(n+1)(2n+1)}{6}\): האיבר עם \(n^3\) הוא \(\frac{2n^3}{6} = \frac{n^3}{3}\). בגבול מול \(n^3\) רק הוא נשאר.',
      check=lambda: ok(abs(sum(k*k for k in range(1, 100001))/100000**3 - 1/3) < 1e-4))
