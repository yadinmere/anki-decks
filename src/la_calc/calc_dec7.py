# Calculus 1, Dec 7: Yadin saw that the geometric formulas had no first term a_1 (only the q-version, i.e. a_1 = 1).
# The two old cards (finite sum, infinite series) are reworded with a_1 (same English key, same note ID); these cards add
# the general term, its off-by-one mistake, and a series that starts at any index. Native Hebrew, appended at the END.
from fractions import Fraction as F
from helpers import ok

S03 = "03 Sequences"
S12 = "12 Series"


def add(H):
    H(S03, "Geometric sequence: what is the general term a_n?",
      r'סדרה הנדסית עם איבר ראשון \(a_1\) ומנה \(q\): מהו האיבר הכללי \(a_n\)?',
      r'\(a_n = a_1q^{n-1}\)',
      r'כל איבר מתקבל מהקודם בכפל ב-\(q\), כלומר \(a_{n+1} = q\,a_n\). עד \(a_n\) מכפילים \(n - 1\) פעמים ולא \(n\).',
      check=lambda: ok(all(_rec(a1, q, 12) == [a1*q**(n - 1) for n in range(1, 13)] for a1 in (F(1), F(-3, 7), F(5)) for q in (F(1, 3), F(-5, 2), F(4)))))

    H(S03, "Geometric sequence: why is the exponent n - 1 and not n?",
      r'באיבר \(a_n = a_1q^{n-1}\) של סדרה הנדסית: האם החזקה יכולה להיות \(n\)?',
      r'לא: עבור \(n = 1\) צריך לקבל \(a_1\), ולכן החזקה היא \(n - 1\)',
      r'זה נכון כשהאיברים ממוספרים מ-1. אם הסדרה מתחילה מ-\(n = 0\), האיבר הראשון הוא \(a_0\) והנוסחה היא \(a_n = a_0q^n\).',
      mistake=True,
      check=lambda: ok(all(a1*q**(1 - 1) == a1 and a1*q**1 != a1 for a1 in (F(2), F(-3, 7)) for q in (F(1, 3), F(4)))))

    H(S12, "Geometric series that starts at index m: what is the sum?",
      r'\(\displaystyle\sum_{n=m}^{\infty} q^n\) עבור \(|q| \lt 1\): מה הסכום?',
      r'\(\dfrac{q^m}{1-q}\)',
      r'זה האיבר הראשון \(q^m\) חלקי \(1 - q\). כך מחשבים טור הנדסי שמתחיל מכל אינדקס.',
      check=lambda: ok(all(abs(sum(q**n for n in range(m, m + 3000)) - q**m/(1 - q)) < 1e-9 for q in (0.5, -0.7, 0.9) for m in (0, 1, 3, 7))))


def _rec(a1, q, n):
    out = [a1]
    for _ in range(n - 1): out.append(out[-1]*q)
    return out
