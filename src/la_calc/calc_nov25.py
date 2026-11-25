# Calculus 1, Nov 25: three Series cards from Yadin's lecture on series (definitions, harmonic series via
# Cauchy, arithmetic of series, comparison). Everything else from that lecture was already in subdeck 12
# (cards 298-310); these fill the three gaps found. Native Hebrew, appended at the END of the deck.
# H(sub, en_front_for_id, he_front, he_back, he_why, check=..., mistake=...)
from fractions import Fraction as F
from helpers import ok

S12 = "12 Series"


def add(H):
    # ---- what "diverges" means for a series ----
    def chk_div():
        alt = [sum((-1)**k for k in range(1, n + 1)) for n in range(1, 41)]        # sum (-1)^n: -1, 0, -1, 0, ...
        okk = set(alt) == {-1, 0} and alt[0] == -1 and alt[1] == 0
        harm = [sum(F(1, k) for k in range(1, 2**m + 1)) for m in range(0, 9)]     # S_{2^m} >= 1 + m/2 -> infinity
        return ok(okk and all(h >= 1 + F(m, 2) for m, h in enumerate(harm)))
    H(S12, "When does a series diverge?",
      r'מתי טור \(\sum a_n\) מתבדר?',
      r'כשסדרת הסכומים החלקיים \(S_n\) לא מתכנסת לגבול סופי',
      r'זה כולל את המקרה \(S_n \to \infty\), שבו כותבים \(\sum a_n = \infty\), וגם \(S_n\) בלי גבול בכלל. דוגמה: בטור \(\sum (-1)^n\) הסכומים החלקיים הם \(-1, 0, -1, 0, \dots\)',
      check=chk_div)

    # ---- geometric series starting at n = 1 ----
    def chk_geo():
        okk = True
        for q in (F(1, 2), F(-1, 3), F(9, 10), F(-7, 8), F(1, 5)):
            for n in (5, 20, 60):
                Sn = sum(q**k for k in range(1, n + 1))
                okk &= Sn == q*(1 - q**n)/(1 - q)                                    # exact partial sum
            okk &= abs(float(sum(q**k for k in range(1, 400))) - float(q/(1 - q))) < 1e-12
            okk &= q/(1 - q) == 1/(1 - q) - 1                                         # the Why's step
        return ok(okk and F(1, 2)/(1 - F(1, 2)) == 1)
    H(S12, "Geometric series starting at n = 1: sum q^n = ?",
      r'טור הנדסי שמתחיל מ-\(n = 1\): כמה זה \(\sum_{n=1}^{\infty} q^n\)?',
      r'כאשר \(|q| \lt 1\) הסכום הוא \(\dfrac{q}{1-q}\); אחרת הטור מתבדר',
      r'זה \(\frac{1}{1-q}\) של הטור שמתחיל מ-\(n = 0\), פחות האיבר הראשון \(q^0 = 1\). דוגמה: \(\sum_{n=1}^{\infty}\frac{1}{2^n} = 1\).',
      check=chk_geo)

    # ---- harmonic series diverges: the proof by the Cauchy criterion ----
    def chk_harm():
        okk = True
        for n in range(1, 1500):
            blk = sum(F(1, k) for k in range(n + 1, 2*n + 1)) if n < 200 else None
            if blk is not None:
                okk &= blk >= F(1, 2) and blk >= n*F(1, 2*n)                         # n terms, smallest 1/(2n)
            else:
                okk &= sum(1/k for k in range(n + 1, 2*n + 1)) >= 0.5
        return ok(okk)
    H(S12, "How do you prove with the Cauchy criterion that the harmonic series diverges?",
      r'איך מוכיחים בעזרת קריטריון קושי שהטור ההרמוני \(\sum\frac1n\) מתבדר?',
      r'מראים שהקריטריון נכשל עבור \(\varepsilon = \frac12\):<br>לכל \(N\) לוקחים \(n = N + 1\) ו-\(p = n\)',
      r'אז \(\frac{1}{n+1} + \dots + \frac{1}{2n} \ge n \cdot \frac{1}{2n} = \frac12\), כי יש \(n\) איברים והקטן שבהם הוא \(\frac{1}{2n}\). זו בדיוק השלילה של הקריטריון: קיים \(\varepsilon\) שעבורו לכל \(N\) יש \(n \gt N\) ו-\(p\) עם סכום שאינו קטן מ-\(\varepsilon\).',
      check=chk_harm)
