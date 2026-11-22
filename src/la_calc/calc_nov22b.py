# Calculus 1, Nov 22 (b): three cards from the "rainy day" physics homework, where Yadin compared two
# distances by proving that a function is positive. Native Hebrew, appended at the END of the deck
# (existing subdecks only, no ID moves).
# 01 already has "reciprocals flip an inequality between positive numbers" (calc_nov22.py) and
# "u < v iff u^2 < v^2 for u, v >= 0" (calc_nov21.py); the card here is the general rule behind both.
# 07 already has "f' > 0 on an interval => f strictly increasing"; the cards here use it.
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
import math, random
from helpers import ok

S01 = "01 Logic, induction and inequalities"
S07 = "07 Mean value theorems"
R = random.Random(2222)


def add(H):
    # ---- 01: a strictly decreasing function flips an inequality ----
    def chk_dec():
        fs = [lambda x: -3*x, lambda x: 1/x, lambda x: math.exp(-x), lambda x: x**-2]       # decreasing on x > 0
        for f in fs:
            for _ in range(2000):
                u = R.uniform(0.01, 50); v = u + R.uniform(1e-3, 50)
                if not f(u) > f(v): return False
        for f in (math.log, math.exp, math.sqrt):                                           # increasing: kept
            for _ in range(2000):
                u = R.uniform(0.01, 50); v = u + R.uniform(1e-3, 50)
                if not f(u) < f(v): return False
        return ok(True)
    H(S01, "Applying a strictly decreasing function to both sides of u < v?",
      r'מה קורה לכיוון של \(u \lt v\) כשמפעילים על שני הצדדים פונקציה יורדת ממש?',
      r'\(f(u) \gt f(v)\): הכיוון מתהפך',
      r'זו ההגדרה של יורדת ממש, למשל כפל במספר שלילי או מעבר להופכיים כששני הצדדים חיוביים. פונקציה עולה ממש (כמו \(e^x\) או \(\ln\) בתחום שלה) שומרת על הכיוון.',
      check=chk_dec)

    # ---- 07: e^x > 1 + x for x > 0 ----
    def chk_exp():
        okk = all(math.exp(x) > 1 + x for x in [k/100 for k in range(1, 3001)])
        okk = okk and math.exp(0) == 1 + 0 and all(math.exp(x) > 1 for x in [k/100 for k in range(1, 3001)])
        return ok(okk)
    H(S07, "For x > 0: which is bigger, e^x or 1 + x?",
      r'מה גדול יותר עבור \(x \gt 0\): \(e^x\) או \(1 + x\)?',
      r'\(e^x \gt 1 + x\)',
      r'ב-\(x = 0\) שתיהן שוות ל-\(1\) ומשם \(e^x\) עולה מהר יותר. הנגזרת של \(1 + x\) שווה ל-\(1\) בכל מקום ואילו הנגזרת של \(e^x\) גדולה מ-\(1\) כש-\(x\) חיובי.',
      check=chk_exp)

    # ---- 07: proving f(t) > 0 for t > 0 ----
    def chk_pos():
        # the rainy-day bracket: f(t) = ln(1 + t) + e^{-t} - 1, f(0) = 0, f'(t) = 1/(1+t) - e^{-t} > 0
        f = lambda t: math.log(1 + t) + math.exp(-t) - 1
        fp = lambda t: 1/(1 + t) - math.exp(-t)
        okk = abs(f(0)) < 1e-15 and all(fp(k/50) > 0 and f(k/50) > 0 for k in range(1, 2001))
        # counterexample to "f' > 0 near 0 is enough": g(t) = t - t^2 has g(0) = 0, g'(0) = 1 > 0, but g(2) < 0
        g = lambda t: t - t*t
        return ok(okk and g(0) == 0 and g(0.1) > 0 and g(2) < 0)
    H(S07, "How do you prove f(t) > 0 for every t > 0?",
      r'איך מוכיחים ש-\(f(t) \gt 0\) לכל \(t\) חיובי?',
      r"\(f(0) = 0\) ו-\(f\) רציפה שם, וגם \(f'(t) \gt 0\) לכל \(t\) חיובי",
      r"לפי מבחן הנגזרת \(f\) עולה ממש, ולכן \(f(t) \gt f(0) = 0\) לכל \(t\) חיובי. צריך \(f' \gt 0\) בכל הקטע ולא רק ליד \(0\) כי פונקציה יכולה לעלות ואחר כך לרדת.",
      check=chk_pos)
