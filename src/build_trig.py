import math, cmath, random, re, sys
import genanki

S = math.sin; C = math.cos; T = math.tan
sq = math.sqrt; pi = math.pi

cards = []  # (subdeck, front, back, why, check) ; check(t,a,b) -> list of (lhs, rhs)
def card(sub, front, back, why="", check=None):
    cards.append((sub, front, back, why, check))

# ---------- 01 Definitions ----------
D = "01 Definitions"
card(D, r"In a right triangle, \(\sin\theta = \;?\)", r"\(\dfrac{\text{opposite}}{\text{hypotenuse}}\)")
card(D, r"In a right triangle, \(\cos\theta = \;?\)", r"\(\dfrac{\text{adjacent}}{\text{hypotenuse}}\)")
card(D, r"In a right triangle, \(\tan\theta = \;?\)", r"\(\dfrac{\text{opposite}}{\text{adjacent}}\)")
card(D, r"\(\tan\theta\) in terms of sin and cos?", r"\(\tan\theta = \dfrac{\sin\theta}{\cos\theta}\)",
     r"(opposite/hyp) ÷ (adjacent/hyp) = opposite/adjacent. The hypotenuse cancels.",
     lambda t,a,b: [(T(t), S(t)/C(t))])
card(D, r"\(\cot\theta = \;?\)", r"\(\dfrac{1}{\tan\theta} = \dfrac{\cos\theta}{\sin\theta}\)", "",
     lambda t,a,b: [(1/T(t), C(t)/S(t))])
card(D, r"\(\sec\theta = \;?\)", r"\(\dfrac{1}{\cos\theta}\)", "Pairing trick: each 'co' function goes with a non-'co' one: sec ↔ cos, csc ↔ sin.")
card(D, r"\(\csc\theta = \;?\)", r"\(\dfrac{1}{\sin\theta}\)")
card(D, r"The point at angle \(\theta\) on the unit circle has coordinates?", r"\((\cos\theta,\ \sin\theta)\)",
     r"This is the definition that works for every angle, not just angles inside a right triangle. x is cos, y is sin.")
card(D, r"Sign of sin, cos, tan in each quadrant?", r"Q1: all +<br>Q2: sin +<br>Q3: tan +<br>Q4: cos +",
     r"From the unit circle: sin is the y coordinate, cos is the x coordinate, tan = y/x. Q3 has x and y both negative, so tan is positive there.")
card(D, r"Convert \(180^\circ\) to radians?", r"\(\pi\)", r"A full circle is \(2\pi\) radians (circumference of a unit circle) = 360°.")
card(D, r"Convert degrees to radians: multiply by?", r"\(\dfrac{\pi}{180}\)", "",
     lambda t,a,b: [(math.radians(57.0), 57.0*pi/180)])

# ---------- 02 Special values ----------
V = "02 Special values"
specials = [
    (0,  "0",            "0",  "0",             "1",             0,        1),
    (30, r"\frac{\pi}{6}", "30", r"\frac{1}{2}", r"\frac{\sqrt3}{2}", 0.5, sq(3)/2),
    (45, r"\frac{\pi}{4}", "45", r"\frac{\sqrt2}{2}", r"\frac{\sqrt2}{2}", sq(2)/2, sq(2)/2),
    (60, r"\frac{\pi}{3}", "60", r"\frac{\sqrt3}{2}", r"\frac{1}{2}", sq(3)/2, 0.5),
    (90, r"\frac{\pi}{2}", "90", "1", "0", 1, 0),
]
SHOWN = {"0": 0, "1": 1, r"\frac{1}{2}": 0.5, r"\frac{\sqrt2}{2}": sq(2)/2, r"\frac{\sqrt3}{2}": sq(3)/2}
for deg, rad, dstr, sv, cv, snum, cnum in specials:
    snum, cnum = SHOWN[sv], SHOWN[cv]
    r = math.radians(deg)
    card(V, rf"\(\sin {dstr}^\circ\) \(\left(\sin {rad}\right)\) = ?", rf"\({sv}\)", "",
         (lambda r=r, snum=snum: (lambda t,a,b: [(S(r), snum)]))())
    card(V, rf"\(\cos {dstr}^\circ\) \(\left(\cos {rad}\right)\) = ?", rf"\({cv}\)", "",
         (lambda r=r, cnum=cnum: (lambda t,a,b: [(C(r), cnum)]))())
card(V, r"\(\tan 30^\circ\) = ?", r"\(\dfrac{1}{\sqrt3} = \dfrac{\sqrt3}{3}\)", "", lambda t,a,b: [(T(pi/6), 1/sq(3)), (1/sq(3), sq(3)/3)])
card(V, r"\(\tan 45^\circ\) = ?", r"\(1\)", r"Isosceles right triangle: opposite = adjacent.", lambda t,a,b: [(T(pi/4), 1)])
card(V, r"\(\tan 60^\circ\) = ?", r"\(\sqrt3\)", "", lambda t,a,b: [(T(pi/3), sq(3))])
card(V, r"\(\tan 90^\circ\) = ?", r"Undefined", r"\(\tan = \sin/\cos\) and \(\cos 90^\circ = 0\), so you'd divide by 0.")
card(V, r"Memory pattern for \(\sin\) of \(0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ\)?",
     r"\(\dfrac{\sqrt0}{2},\ \dfrac{\sqrt1}{2},\ \dfrac{\sqrt2}{2},\)<br>\(\dfrac{\sqrt3}{2},\ \dfrac{\sqrt4}{2}\)",
     r"cos is the same list backwards, because \(\cos\theta = \sin(90^\circ-\theta)\).",
     lambda t,a,b: [(S(math.radians(d)), sq(k)/2) for k,d in enumerate([0,30,45,60,90])])

# ---------- 03 Pythagorean ----------
P = "03 Pythagorean identities"
card(P, r"\(\sin^2\theta + \cos^2\theta = \;?\)", r"\(1\)",
     r"The point \((\cos\theta, \sin\theta)\) is on the unit circle, and every point on it satisfies \(x^2+y^2=1\).",
     lambda t,a,b: [(S(t)**2 + C(t)**2, 1)])
card(P, r"\(1 + \tan^2\theta = \;?\)", r"\(\sec^2\theta\)",
     r"Divide \(\sin^2\theta+\cos^2\theta=1\) by \(\cos^2\theta\).",
     lambda t,a,b: [(1 + T(t)**2, 1/C(t)**2)])
card(P, r"\(1 + \cot^2\theta = \;?\)", r"\(\csc^2\theta\)",
     r"Divide \(\sin^2\theta+\cos^2\theta=1\) by \(\sin^2\theta\).",
     lambda t,a,b: [(1 + 1/T(t)**2, 1/S(t)**2)])
card(P, r"\(1 - \sin^2\theta = \;?\)", r"\(\cos^2\theta\)", r"Rearranged \(\sin^2\theta+\cos^2\theta=1\).",
     lambda t,a,b: [(1 - S(t)**2, C(t)**2)])
card(P, r"\(1 - \cos^2\theta = \;?\)", r"\(\sin^2\theta\)", r"Rearranged \(\sin^2\theta+\cos^2\theta=1\).",
     lambda t,a,b: [(1 - C(t)**2, S(t)**2)])

# ---------- 04 Symmetry and shifts ----------
Y = "04 Symmetry and shifts"
card(Y, r"\(\sin(-\theta) = \;?\)", r"\(-\sin\theta\)", r"Flipping the angle reflects the point across the x axis: y changes sign, x doesn't. sin is odd.",
     lambda t,a,b: [(S(-t), -S(t))])
card(Y, r"\(\cos(-\theta) = \;?\)", r"\(\cos\theta\)", r"Reflection across the x axis keeps x the same. cos is even.",
     lambda t,a,b: [(C(-t), C(t))])
card(Y, r"\(\tan(-\theta) = \;?\)", r"\(-\tan\theta\)", r"odd ÷ even = odd.",
     lambda t,a,b: [(T(-t), -T(t))])
card(Y, r"\(\sin\!\left(\frac{\pi}{2}-\theta\right) = \;?\)", r"\(\cos\theta\)",
     r"In a right triangle the two acute angles add to 90°. The side opposite one is adjacent to the other, so sin and cos swap.",
     lambda t,a,b: [(S(pi/2 - t), C(t))])
card(Y, r"\(\cos\!\left(\frac{\pi}{2}-\theta\right) = \;?\)", r"\(\sin\theta\)", r"Same reason: complementary angles swap opposite and adjacent.",
     lambda t,a,b: [(C(pi/2 - t), S(t))])
card(Y, r"\(\sin(\pi-\theta) = \;?\)", r"\(\sin\theta\)", r"Reflection across the y axis: y stays, x flips.",
     lambda t,a,b: [(S(pi - t), S(t))])
card(Y, r"\(\cos(\pi-\theta) = \;?\)", r"\(-\cos\theta\)", r"Reflection across the y axis: x flips sign.",
     lambda t,a,b: [(C(pi - t), -C(t))])
card(Y, r"\(\sin(\theta+\pi) = \;?\)", r"\(-\sin\theta\)", r"Half a turn sends \((x,y)\) to \((-x,-y)\).",
     lambda t,a,b: [(S(t + pi), -S(t))])
card(Y, r"\(\cos(\theta+\pi) = \;?\)", r"\(-\cos\theta\)", r"Half a turn sends \((x,y)\) to \((-x,-y)\).",
     lambda t,a,b: [(C(t + pi), -C(t))])
card(Y, r"\(\sin\!\left(\theta+\frac{\pi}{2}\right) = \;?\)", r"\(\cos\theta\)", r"A quarter turn sends \((x,y)\) to \((-y,x)\). The new y is the old x.",
     lambda t,a,b: [(S(t + pi/2), C(t))])
card(Y, r"\(\cos\!\left(\theta+\frac{\pi}{2}\right) = \;?\)", r"\(-\sin\theta\)", r"A quarter turn sends \((x,y)\) to \((-y,x)\). The new x is minus the old y.",
     lambda t,a,b: [(C(t + pi/2), -S(t))])
card(Y, r"Period of \(\sin\) and \(\cos\)?", r"\(2\pi\)", r"One full turn brings you back to the same point.",
     lambda t,a,b: [(S(t + 2*pi), S(t)), (C(t + 2*pi), C(t))])
card(Y, r"Period of \(\tan\)?", r"\(\pi\)", r"Half a turn flips both x and y, so y/x doesn't change.",
     lambda t,a,b: [(T(t + pi), T(t))])

# ---------- 05 Sum and difference ----------
A = "05 Sum and difference"
card(A, r"\(\sin(a+b) = \;?\)", r"\(\sin a\cos b + \cos a\sin b\)", r"sin formulas mix: sin·cos and cos·sin. The sign matches the sign in the angle.",
     lambda t,a,b: [(S(a+b), S(a)*C(b) + C(a)*S(b))])
card(A, r"\(\sin(a-b) = \;?\)", r"\(\sin a\cos b - \cos a\sin b\)", r"Plug \(-b\) into the \(a+b\) formula: \(\cos(-b)=\cos b\), \(\sin(-b)=-\sin b\).",
     lambda t,a,b: [(S(a-b), S(a)*C(b) - C(a)*S(b))])
card(A, r"\(\cos(a+b) = \;?\)", r"\(\cos a\cos b - \sin a\sin b\)", r"cos formulas don't mix: cos·cos and sin·sin, and the sign is opposite to the one in the angle.",
     lambda t,a,b: [(C(a+b), C(a)*C(b) - S(a)*S(b))])
card(A, r"\(\cos(a-b) = \;?\)", r"\(\cos a\cos b + \sin a\sin b\)", r"Check: with \(a=b\) you get \(\cos 0 = \cos^2 a+\sin^2 a = 1\). ✓",
     lambda t,a,b: [(C(a-b), C(a)*C(b) + S(a)*S(b))])
card(A, r"\(\tan(a+b) = \;?\)", r"\(\dfrac{\tan a + \tan b}{1 - \tan a\tan b}\)", r"Divide the sin(a+b) formula by the cos(a+b) formula, then divide top and bottom by \(\cos a\cos b\).",
     lambda t,a,b: [(T(a+b), (T(a)+T(b))/(1 - T(a)*T(b)))])
card(A, r"\(\tan(a-b) = \;?\)", r"\(\dfrac{\tan a - \tan b}{1 + \tan a\tan b}\)", r"Plug \(-b\) into the \(a+b\) formula; \(\tan\) is odd.",
     lambda t,a,b: [(T(a-b), (T(a)-T(b))/(1 + T(a)*T(b)))])

# ---------- 06 Double angle ----------
DA = "06 Double angle"
card(DA, r"\(\sin 2\theta = \;?\)", r"\(2\sin\theta\cos\theta\)", r"Set \(a=b=\theta\) in \(\sin(a+b)=\sin a\cos b+\cos a\sin b\).",
     lambda t,a,b: [(S(2*t), 2*S(t)*C(t))])
card(DA, r"\(\cos 2\theta\) in terms of sin and cos?", r"\(\cos^2\theta - \sin^2\theta\)", r"Set \(a=b=\theta\) in the cos(a+b) formula.",
     lambda t,a,b: [(C(2*t), C(t)**2 - S(t)**2)])
card(DA, r"\(\cos 2\theta\) in terms of cos only?", r"\(2\cos^2\theta - 1\)", r"Replace \(\sin^2\theta\) with \(1-\cos^2\theta\) in \(\cos^2\theta-\sin^2\theta\).",
     lambda t,a,b: [(C(2*t), 2*C(t)**2 - 1)])
card(DA, r"\(\cos 2\theta\) in terms of sin only?", r"\(1 - 2\sin^2\theta\)", r"Replace \(\cos^2\theta\) with \(1-\sin^2\theta\) in \(\cos^2\theta-\sin^2\theta\).",
     lambda t,a,b: [(C(2*t), 1 - 2*S(t)**2)])
card(DA, r"\(\tan 2\theta = \;?\)", r"\(\dfrac{2\tan\theta}{1-\tan^2\theta}\)", r"Set \(a=b=\theta\) in the tan(a+b) formula.",
     lambda t,a,b: [(T(2*t), 2*T(t)/(1 - T(t)**2))])
card(DA, r"\(2\sin\theta\cos\theta = \;?\)", r"\(\sin 2\theta\)", r"Recognizing it backwards is how you simplify.",
     lambda t,a,b: [(2*S(t)*C(t), S(2*t))])
card(DA, r"\(\cos^2\theta - \sin^2\theta = \;?\)", r"\(\cos 2\theta\)", "",
     lambda t,a,b: [(C(t)**2 - S(t)**2, C(2*t))])

# ---------- 07 Power reduction and half angle ----------
H = "07 Power reduction and half angle"
card(H, r"\(\cos^2\theta = \;?\) (no squares on the right)", r"\(\dfrac{1+\cos 2\theta}{2}\)", r"Solve \(\cos 2\theta = 2\cos^2\theta - 1\) for \(\cos^2\theta\). Used all the time in integrals.",
     lambda t,a,b: [(C(t)**2, (1 + C(2*t))/2)])
card(H, r"\(\sin^2\theta = \;?\) (no squares on the right)", r"\(\dfrac{1-\cos 2\theta}{2}\)", r"Solve \(\cos 2\theta = 1 - 2\sin^2\theta\) for \(\sin^2\theta\).",
     lambda t,a,b: [(S(t)**2, (1 - C(2*t))/2)])
card(H, r"\(\sin\dfrac{\theta}{2} = \;?\)", r"\(\pm\sqrt{\dfrac{1-\cos\theta}{2}}\)", r"The sin² formula with \(\theta/2\) in place of \(\theta\), then a square root. The sign depends on which quadrant \(\theta/2\) is in.",
     lambda t,a,b: [(abs(S(t/2)), sq((1 - C(t))/2))])
card(H, r"\(\cos\dfrac{\theta}{2} = \;?\)", r"\(\pm\sqrt{\dfrac{1+\cos\theta}{2}}\)", r"The cos² formula with \(\theta/2\) in place of \(\theta\). Sign from the quadrant of \(\theta/2\).",
     lambda t,a,b: [(abs(C(t/2)), sq((1 + C(t))/2))])
card(H, r"In the half-angle formulas, how do you pick the \(\pm\) sign?", r"By the quadrant of \(\theta/2\) (not of \(\theta\))",
     r"The square root only gives the size. The sign is the sign of sin or cos of the half angle itself.")

# ---------- 08 Product and sum ----------
PS = "08 Product-to-sum and sum-to-product"
card(PS, r"\(\sin a\cos b = \;?\)", r"\(\tfrac12\left[\sin(a+b) + \sin(a-b)\right]\)", r"Add the sin(a+b) and sin(a−b) formulas: the cos·sin terms cancel.",
     lambda t,a,b: [(S(a)*C(b), 0.5*(S(a+b) + S(a-b)))])
card(PS, r"\(\cos a\cos b = \;?\)", r"\(\tfrac12\left[\cos(a-b) + \cos(a+b)\right]\)", r"Add the cos(a−b) and cos(a+b) formulas: the sin·sin terms cancel.",
     lambda t,a,b: [(C(a)*C(b), 0.5*(C(a-b) + C(a+b)))])
card(PS, r"\(\sin a\sin b = \;?\)", r"\(\tfrac12\left[\cos(a-b) - \cos(a+b)\right]\)", r"Subtract cos(a+b) from cos(a−b): the cos·cos terms cancel.",
     lambda t,a,b: [(S(a)*S(b), 0.5*(C(a-b) - C(a+b)))])
card(PS, r"\(\sin a + \sin b = \;?\)", r"\(2\sin\dfrac{a+b}{2}\cos\dfrac{a-b}{2}\)", r"The sin·cos product formula read backwards. In physics this is how two close frequencies give beats.",
     lambda t,a,b: [(S(a) + S(b), 2*S((a+b)/2)*C((a-b)/2))])
card(PS, r"\(\cos a + \cos b = \;?\)", r"\(2\cos\dfrac{a+b}{2}\cos\dfrac{a-b}{2}\)", r"The cos·cos product formula read backwards.",
     lambda t,a,b: [(C(a) + C(b), 2*C((a+b)/2)*C((a-b)/2))])
card(PS, r"\(\sin a - \sin b = \;?\)", r"\(2\cos\dfrac{a+b}{2}\sin\dfrac{a-b}{2}\)", r"Same as \(\sin a + \sin b\) with \(b \to -b\): sin and cos swap places. Handy for derivatives from the definition.",
     lambda t,a,b: [(S(a) - S(b), 2*C((a+b)/2)*S((a-b)/2))])
card(PS, r"\(\cos a - \cos b = \;?\)", r"\(-2\sin\dfrac{a+b}{2}\sin\dfrac{a-b}{2}\)", r"Note the minus in front. Check: if \(a \gt b\) a little (both in \((0, \pi)\)), \(\cos a \lt \cos b\), so the result must be negative.",
     lambda t,a,b: [(C(a) - C(b), -2*S((a+b)/2)*S((a-b)/2))])

# ---------- 09 Combining sin and cos ----------
R = "09 Combining sin and cos"
card(R, r"\(A\sin\theta + B\cos\theta\) as a single sine?", r"\(R\sin(\theta+\varphi)\), with \(R=\sqrt{A^2+B^2}\)",
     r"Expand \(R\sin(\theta+\varphi)\)<br>\(= R\cos\varphi\,\sin\theta + R\sin\varphi\,\cos\theta\) and match: \(A=R\cos\varphi\), \(B=R\sin\varphi\).",
     lambda t,a,b: [(a*S(t) + b*C(t), sq(a*a+b*b)*S(t + math.atan2(b, a)))])
card(R, r"In \(A\sin\theta + B\cos\theta\)<br>\(= R\sin(\theta+\varphi)\), how is \(\varphi\) found?", r"\(\cos\varphi = \dfrac{A}{R},\ \sin\varphi = \dfrac{B}{R}\)",
     r"\(\tan\varphi = B/A\) alone isn't enough: it can't tell \(\varphi\) from \(\varphi+\pi\). Use the signs of A and B to choose the quadrant.",
     lambda t,a,b: [(C(math.atan2(b,a)), a/sq(a*a+b*b)), (S(math.atan2(b,a)), b/sq(a*a+b*b))])

# ---------- 10 Inverse trig ----------
I = "10 Inverse trig"
card(I, r"Range (output) of \(\arcsin x\)?", r"\(\left[-\frac{\pi}{2},\ \frac{\pi}{2}\right]\)",
     r"sin isn't one-to-one, so we keep one piece where it is: the right half of the circle.",
     lambda t,a,b: [(min(-pi/2 <= math.asin(x) <= pi/2 for x in [-1,-0.3,0.7,1]), True)])
card(I, r"Range (output) of \(\arccos x\)?", r"\(\left[0,\ \pi\right]\)", r"cos is one-to-one on the top half of the circle.",
     lambda t,a,b: [(min(0 <= math.acos(x) <= pi for x in [-1,-0.3,0.7,1]), True)])
card(I, r"Range (output) of \(\arctan x\)?", r"\(\left(-\frac{\pi}{2},\ \frac{\pi}{2}\right)\)", r"Open interval: tan never reaches \(\pm\frac{\pi}{2}\), it's undefined there.")
card(I, r"Domain (allowed input) of \(\arcsin\) and \(\arccos\)?", r"\(\left[-1,\ 1\right]\)", r"Their inputs are values of sin or cos, which are always between −1 and 1. (This is why \(\cos\beta = \frac{m_2}{m_1\sin\alpha}\) needs the fraction ≤ 1.)")
card(I, r"\(\cos(\arcsin x) = \;?\)", r"\(\sqrt{1-x^2}\)",
     r"Let \(\theta=\arcsin x\), so \(\sin\theta=x\) and \(\cos\theta=\pm\sqrt{1-x^2}\). It's +, because \(\theta\in[-\frac{\pi}{2},\frac{\pi}{2}]\) where cos ≥ 0.",
     lambda t,a,b: [(C(math.asin(x)), sq(1-x*x)) for x in [-0.9,-0.2,0.5,0.99]])
card(I, r"If \(\tan\theta = \dfrac{p}{q}\), then \(\theta = \;?\) (careful with the order)", r"\(\arctan\dfrac{p}{q}\): the same fraction, not flipped",
     r"Flipping the fraction gives \(\cot\theta\), which is a different angle (\(\frac{\pi}{2}-\theta\) for positive angles).",
     lambda t,a,b: [(math.atan(T(0.4)), 0.4)])

# ---------- 11 Triangles ----------
L = "11 Any triangle"
card(L, r"Law of cosines: \(c^2 = \;?\)", r"\(a^2 + b^2 - 2ab\cos C\)",
     r"Pythagoras plus a correction. When \(C = 90^\circ\), \(\cos C = 0\) and you get \(a^2+b^2\) back.",
     lambda t,a,b: law_cos_check())
card(L, r"Law of sines?", r"\(\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C}\)", r"Each side over the sine of the angle across from it.",
     lambda t,a,b: law_sin_check())

# ---------- 12 Approximations ----------
X = "12 Small-angle approximations"
card(X, r"For small \(\theta\) (in radians), \(\sin\theta \approx \;?\)", r"\(\theta\)",
     r"Near 0 the sine curve is almost a straight line with slope 1 (because \(\cos 0 = 1\)). Only true in radians.",
     lambda t,a,b: [(round(S(0.01),5), round(0.01,5))])
card(X, r"For small \(\theta\), \(\cos\theta \approx \;?\)", r"\(1 - \dfrac{\theta^2}{2}\)", r"First terms of the Taylor series. (To lowest order, just 1.)",
     lambda t,a,b: [(round(C(0.01),7), round(1 - 0.01**2/2,7))])
card(X, r"For small \(\theta\), \(\tan\theta \approx \;?\)", r"\(\theta\)", r"\(\sin\theta/\cos\theta \approx \theta/1\).",
     lambda t,a,b: [(round(T(0.01),5), round(0.01,5))])
card(X, r"Why must the small-angle approximations use radians?", r"Because \(\sin\theta \approx \theta\) needs slope 1 at 0, and that's only true in radians",
     r"In degrees, \(\sin 1^\circ \approx 0.01745\), not 1.")

# ---------- 13 Complex form ----------
E = "13 Euler (bonus, for EE)"
card(E, r"Euler's formula: \(e^{i\theta} = \;?\)", r"\(\cos\theta + i\sin\theta\)", r"The point \(e^{i\theta}\) in the complex plane is the unit-circle point at angle \(\theta\).",
     lambda t,a,b: [(complex(math.e)**(1j*t), complex(C(t), S(t)))])
card(E, r"\(\cos\theta\) using \(e^{i\theta}\)?", r"\(\dfrac{e^{i\theta}+e^{-i\theta}}{2}\)", r"Add \(e^{i\theta}\) and \(e^{-i\theta}\): the \(i\sin\) parts cancel.",
     lambda t,a,b: [((complex(math.e)**(1j*t) + complex(math.e)**(-1j*t))/2, C(t))])
card(E, r"\(\sin\theta\) using \(e^{i\theta}\)?", r"\(\dfrac{e^{i\theta}-e^{-i\theta}}{2i}\)", r"Subtract: the cos parts cancel, leaving \(2i\sin\theta\).",
     lambda t,a,b: [((complex(math.e)**(1j*t) - complex(math.e)**(-1j*t))/(2j), S(t))])

# ---------- 14 Hyperbolic ----------
Y = "14 Hyperbolic functions"
SH = math.sinh; CH = math.cosh; TH = math.tanh; ex = math.exp
def dnum(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2*h)
card(Y, r"\(\sinh x = \;?\)", r"\(\dfrac{e^x - e^{-x}}{2}\)",
     r"Same shape as \(\sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}\), just without the \(i\)'s.",
     lambda t,a,b: [(SH(t), (ex(t) - ex(-t))/2)])
card(Y, r"\(\cosh x = \;?\)", r"\(\dfrac{e^x + e^{-x}}{2}\)",
     r"Same shape as \(\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}\), just without the \(i\)'s.",
     lambda t,a,b: [(CH(t), (ex(t) + ex(-t))/2)])
card(Y, r"\(\tanh x = \;?\)", r"\(\dfrac{\sinh x}{\cosh x} = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}\)", r"Built exactly like \(\tan = \frac{\sin}{\cos}\).",
     lambda t,a,b: [(TH(t), SH(t)/CH(t)), (TH(t), (ex(t) - ex(-t))/(ex(t) + ex(-t)))])
card(Y, r"\(\coth x,\ \operatorname{sech} x,\ \operatorname{csch} x = \;?\)", r"\(\dfrac{1}{\tanh x},\ \dfrac{1}{\cosh x},\ \dfrac{1}{\sinh x}\)",
     r"Same pairing as trig: sech ↔ cosh, csch ↔ sinh.")
card(Y, r'Why are they called "hyperbolic"?', r"The point \((\cosh t,\ \sinh t)\) lies on the hyperbola \(x^2 - y^2 = 1\)",
     r"Just like \((\cos t,\ \sin t)\) lies on the circle \(x^2 + y^2 = 1\).",
     lambda t,a,b: [(CH(t)**2 - SH(t)**2, 1)])
card(Y, r"\(\cosh^2 x - \sinh^2 x = \;?\)", r"\(1\) (a minus sign, unlike \(\sin^2 + \cos^2 = 1\))",
     r"Square both definitions: \(\frac{e^{2x} + 2 + e^{-2x}}{4} - \frac{e^{2x} - 2 + e^{-2x}}{4} = \frac44\).",
     lambda t,a,b: [(CH(t)**2 - SH(t)**2, 1)])
card(Y, r"\(1 - \tanh^2 x = \;?\)", r"\(\operatorname{sech}^2 x\)", r"Divide \(\cosh^2 x - \sinh^2 x = 1\) by \(\cosh^2 x\).",
     lambda t,a,b: [(1 - TH(t)**2, 1/CH(t)**2)])
card(Y, r"\(\sinh 0\) and \(\cosh 0\)?", r"\(0\) and \(1\)", r"\(e^0 = 1\): \(\frac{1 - 1}{2} = 0\) and \(\frac{1 + 1}{2} = 1\).",
     lambda t,a,b: [(SH(0), 0), (CH(0), 1)])
card(Y, r"Even or odd: \(\cosh\), \(\sinh\), \(\tanh\)?", r"\(\cosh\) is even; \(\sinh\) and \(\tanh\) are odd",
     r"Swapping \(x \to -x\) swaps \(e^x\) and \(e^{-x}\): the sum stays the same, the difference flips sign.",
     lambda t,a,b: [(CH(-t), CH(t)), (SH(-t), -SH(t)), (TH(-t), -TH(t))])
card(Y, r"Smallest value of \(\cosh x\)?", r"\(1\), at \(x = 0\)", r"It's the average of \(e^x\) and \(e^{-x}\), whose product is 1, so the average is at least 1.",
     lambda t,a,b: [(CH(t) >= 1, True)])
card(Y, r"Range of \(\tanh x\)?", r"\(-1 \lt \tanh x \lt 1\)", r"For large \(x\) the \(e^{-x}\) terms vanish and \(\tanh x \to 1\); for very negative \(x\) it tends to \(-1\).",
     lambda t,a,b: [(abs(TH(t)) < 1, True), (round(TH(30), 12), 1.0)])
card(Y, r"Are \(\sinh\) and \(\cosh\) periodic?", r"No", r"They're built from \(e^x\) and \(e^{-x}\), which never repeat their values; the \(i\) in \(e^{i\theta}\) is what makes sin and cos go around.")
card(Y, r"\(e^x\) in terms of \(\cosh\) and \(\sinh\)?", r"\(e^x = \cosh x + \sinh x\)", r"Add the two definitions: the \(e^{-x}\) parts cancel. (Like \(e^{i\theta} = \cos\theta + i\sin\theta\).)",
     lambda t,a,b: [(ex(t), CH(t) + SH(t))])
card(Y, r"\(\sinh(a + b) = \;?\)", r"\(\sinh a\cosh b + \cosh a\sinh b\)", r"Same as \(\sin(a + b)\) with every function made hyperbolic.",
     lambda t,a,b: [(SH(a + b), SH(a)*CH(b) + CH(a)*SH(b))])
card(Y, r"\(\cosh(a + b) = \;?\)", r"\(\cosh a\cosh b + \sinh a\sinh b\) (plus, not minus)", r"In \(\cos(a + b)\) the \(\sin a\sin b\) term has a minus; here the sign flips.",
     lambda t,a,b: [(CH(a + b), CH(a)*CH(b) + SH(a)*SH(b))])
card(Y, r"\(\sinh 2x = \;?\)", r"\(2\sinh x\cosh x\)", r"Put \(a = b = x\) in \(\sinh(a + b)\).",
     lambda t,a,b: [(SH(2*t), 2*SH(t)*CH(t))])
card(Y, r"\(\cosh 2x = \;?\)", r"\(\cosh^2 x + \sinh^2 x\)", r"Put \(a = b = x\) in \(\cosh(a + b)\). Using \(\cosh^2 - \sinh^2 = 1\), also \(2\cosh^2 x - 1 = 1 + 2\sinh^2 x\).",
     lambda t,a,b: [(CH(2*t), CH(t)**2 + SH(t)**2), (CH(2*t), 2*CH(t)**2 - 1), (CH(2*t), 1 + 2*SH(t)**2)])
card(Y, r"\(\cos(ix)\) and \(\sin(ix)\)?", r"\(\cos(ix) = \cosh x\) and \(\sin(ix) = i\sinh x\)", r"Put \(\theta = ix\) into \(\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}\): you get \(\frac{e^{-x} + e^{x}}{2}\).",
     lambda t,a,b: [(cmath.cos(1j*t), CH(t)), (cmath.sin(1j*t), 1j*SH(t))])
card(Y, r"Turning a trig identity into a hyperbolic one (Osborn's rule)?", r"Replace \(\cos \to \cosh\), \(\sin \to \sinh\), and flip the sign of every product of two sines",
     r"Because \(\sin(ix) = i\sinh x\), a product of two sines brings in \(i^2 = -1\). Example: \(\cos^2 + \sin^2 = 1\) becomes \(\cosh^2 - \sinh^2 = 1\).",
     lambda t,a,b: [(CH(t)**2 - SH(t)**2, 1), (CH(a - b), CH(a)*CH(b) - SH(a)*SH(b))])
card(Y, r"\(\dfrac{d}{dx}\tanh x = \;?\)", r"\(\operatorname{sech}^2 x = \dfrac{1}{\cosh^2 x}\)", r"Quotient rule on \(\frac{\sinh}{\cosh}\), then \(\cosh^2 - \sinh^2 = 1\). (Compare \(\tan' = \frac{1}{\cos^2}\).)",
     lambda t,a,b: [(dnum(TH, t), 1/CH(t)**2)])
card(Y, r"\(\operatorname{arsinh} x = \;?\)", r"\(\ln\!\left(x + \sqrt{x^2 + 1}\right)\)", r"Solve \(x = \frac{e^y - e^{-y}}{2}\): it's a quadratic in \(e^y\); keep the positive root because \(e^y \gt 0\).",
     lambda t,a,b: [(math.asinh(t), math.log(t + sq(t*t + 1))), (SH(math.log(t + sq(t*t + 1))), t)])
card(Y, r"\(\operatorname{arcosh} x = \;?\) (for \(x \ge 1\))", r"\(\ln\!\left(x + \sqrt{x^2 - 1}\right)\)", r"cosh is even, so we keep only the \(y \ge 0\) half; that's the \(+\) root.",
     lambda t,a,b: [(math.acosh(1 + abs(t)), math.log(1 + abs(t) + sq((1 + abs(t))**2 - 1)))])
card(Y, r"\(\operatorname{artanh} x = \;?\) (for \(|x| \lt 1\))", r"\(\dfrac12\ln\dfrac{1 + x}{1 - x}\)", r"Solve \(x = \frac{e^{2y} - 1}{e^{2y} + 1}\) for \(e^{2y}\).",
     lambda t,a,b: [(math.atanh(TH(t/4)), 0.5*math.log((1 + TH(t/4))/(1 - TH(t/4)))), (TH(0.5*math.log((1 + 0.3)/(1 - 0.3))), 0.3)])

def law_cos_check():
    out = []
    for _ in range(5):
        A_ = random.uniform(0.2, 2.5); B_ = random.uniform(0.1, pi - A_ - 0.1); C_ = pi - A_ - B_
        k = random.uniform(0.5, 3)
        a_, b_, c_ = k*S(A_), k*S(B_), k*S(C_)
        out.append((c_**2, a_**2 + b_**2 - 2*a_*b_*C(C_)))
    return out
def law_sin_check():
    # triangle from coordinates
    out = []
    for _ in range(5):
        P1=(0,0); P2=(random.uniform(1,3),0); P3=(random.uniform(-1,3), random.uniform(0.5,3))
        d=lambda p,q: math.dist(p,q)
        a_=d(P2,P3); b_=d(P1,P3); c_=d(P1,P2)
        ang=lambda p,q,r: math.acos(((q[0]-p[0])*(r[0]-p[0])+(q[1]-p[1])*(r[1]-p[1]))/(d(p,q)*d(p,r)))
        A_=ang(P1,P2,P3); B_=ang(P2,P1,P3); C_=ang(P3,P1,P2)
        out += [(a_/S(A_), b_/S(B_)), (b_/S(B_), c_/S(C_))]
    return out

# ---------- Nov 12 audit: missing basic cards, written directly in Hebrew ----------
# hcard(sub, en_front (note ID only), he_front, he_back, he_why, check)
native = []
def hcard(sub, en_front, f, b, w="", check=None): native.append([sub, en_front, f, b, w, check])
E = "15 Equations and graphs"
hcard(E, "General solution of sin x = sin alpha?", r'הפתרון הכללי של \(\sin x = \sin\alpha\)?', r'\(x = \alpha + 2\pi k\) או \(x = \pi - \alpha + 2\pi k\)',
      r'לשתי זוויות שמשלימות ל-\(\pi\) יש אותו גובה במעגל היחידה. \(k\) מספר שלם.',
      lambda t,a,b: [(S(a + 2*pi*3), S(a)), (S(pi - a - 2*pi*2), S(a))])
hcard(E, "General solution of cos x = cos alpha?", r'הפתרון הכללי של \(\cos x = \cos\alpha\)?', r'\(x = \pm\alpha + 2\pi k\)',
      r'לזוויות נגדיות יש אותו שיעור \(x\) במעגל היחידה.',
      lambda t,a,b: [(C(a + 2*pi*3), C(a)), (C(-a - 2*pi*2), C(a))])
hcard(E, "General solution of tan x = tan alpha?", r'הפתרון הכללי של \(\tan x = \tan\alpha\)?', r'\(x = \alpha + \pi k\)',
      r'המחזור של \(\tan\) הוא \(\pi\), ולכן מספיקה משפחה אחת של פתרונות.',
      lambda t,a,b: [(T(a + pi*3), T(a)), (T(a - pi*5), T(a))])
hcard(E, "Is arcsin(sin x) = x always?", r'האם \(\arcsin(\sin x) = x\) תמיד?', r'לא: רק עבור \(x \in [-\frac\pi2, \frac\pi2]\)',
      r'דוגמה: \(\arcsin(\sin\pi) = \arcsin 0 = 0\). בכיוון ההפוך, \(\sin(\arcsin x) = x\) תמיד נכון.',
      lambda t,a,b: [(math.asin(S(pi)), 0), (math.asin(S(0.4*math.atan(t))), 0.4*math.atan(t)), (S(math.asin(S(t))), S(t))])
hcard(E, "Zeros of sin and of cos?", r'איפה \(\sin x = 0\)? ואיפה \(\cos x = 0\)?', r'\(\sin x = 0\) ב-\(x = \pi k\); \(\cos x = 0\) ב-\(x = \frac\pi2 + \pi k\)', "",
      lambda t,a,b: [(S(pi*k), 0) for k in (-3, 0, 4)] + [(C(pi/2 + pi*k), 0) for k in (-2, 0, 5)])
hcard(E, "Where is tan x undefined?", r'איפה \(\tan x\) לא מוגדרת?', r'ב-\(x = \frac\pi2 + \pi k\)', r'שם \(\cos x = 0\), ואי אפשר לחלק בו.')
hcard(E, "Range of sin x and cos x?", r'הטווח של \(\sin x\) ושל \(\cos x\)?', r'\([-1, 1]\)',
      r'אלה שיעורים של נקודה על מעגל היחידה. לכן למשוואה כמו \(\sin x = 2\) אין פתרון ממשי.',
      lambda t,a,b: [(min(1, abs(S(t))), abs(S(t))), (min(1, abs(C(t))), abs(C(t)))])
hcard(E, "Period of sin(omega x)?", r'המחזור של \(\sin(\omega x)\)?', r'\(\dfrac{2\pi}{\omega}\)',
      r'הארגומנט \(\omega x\) צריך לגדול ב-\(2\pi\). בפיזיקה: \(T = \frac{2\pi}{\omega}\).',
      lambda t,a,b: [(S(abs(a)*(t + 2*pi/abs(a))), S(abs(a)*t))])
hcard(E, "In A sin(omega x + phi): the roles of A and phi?", r'ב-\(A\sin(\omega x + \varphi)\): מה התפקיד של \(A\) ושל \(\varphi\)?',
      r'\(A\) היא המשרעת (הערך המקסימלי); \(\varphi\) היא הפאזה, שמזיזה את הגרף שמאלה ב-\(\varphi/\omega\)', r'הערכים נעים בין \(-A\) ל-\(A\).',
      lambda t,a,b: [(S(2.0*(t + b/2.0)), S(2.0*t + b))])
hcard(E, "Arc length on a circle of radius r?", r'אורך קשת במעגל ברדיוס \(r\), מול זווית \(\theta\) ברדיאנים?', r'\(s = r\theta\)',
      'זו בעצם ההגדרה של רדיאן: היחס בין אורך הקשת לרדיוס.')
hcard(E, "Convert radians to degrees: multiply by?", 'המרה מרדיאנים למעלות: כופלים ב?', r'\(\dfrac{180}{\pi}\)', r'כי \(\pi\) רדיאנים הם \(180^\circ\).',
      lambda t,a,b: [(math.degrees(1.3), 1.3*180/pi)])
hcard(E, "An equation like sin x cos x = sin x: may you divide by sin x?", r'משוואה כמו \(\sin x\cos x = \sin x\): מותר לחלק ב-\(\sin x\)?', r'לא: מאבדים את הפתרונות שבהם \(\sin x = 0\)',
      r'מעבירים אגף ומוציאים גורם משותף: \(\sin x(\cos x - 1) = 0\).',
      lambda t,a,b: [(S(pi)*C(pi), S(pi)), (S(t)*C(t) - S(t), S(t)*(C(t) - 1))])

# ---------- verification ----------
def verify():
    bad = 0; checked = 0
    random.seed(1)
    allc = list(cards) + [(n[0], n[2], n[3], n[4], n[5]) for n in native]
    for sub, f, bk, why, chk in allc:
        if chk is None: continue
        checked += 1
        for _ in range(200):
            t = random.uniform(-6, 6); a = random.uniform(-3, 3); b = random.uniform(-3, 3)
            # avoid singular points (tan / cot / sec near poles)
            if min(abs(C(t)), abs(S(t)), abs(C(a)), abs(C(b)), abs(C(a+b)), abs(C(a-b)), abs(C(2*t)), abs(1-T(t)**2)) < 1e-2: continue
            if abs(a) < 1e-2: continue
            try: pairs = chk(t, a, b)
            except ZeroDivisionError: continue
            for l, r in pairs:
                if abs(complex(l) - complex(r)) > 1e-7 * max(1, abs(complex(r))):
                    print("FAIL:", sub, "|", f, "|", l, r); bad += 1; break
            else: continue
            break
    # MathJax delimiter / brace balance
    for sub, f, bk, why, chk in allc:
        for field in (f, bk, why):
            if field.count(r"\(") != field.count(r"\)"): print("DELIM:", field); bad += 1
            for seg in re.findall(r"\\\((.*?)\\\)", field):
                if seg.count("{") != seg.count("}"): print("BRACE:", seg); bad += 1
    print(f"{len(allc)} cards, {checked} numerically checked, {bad} problems")
    return bad

if verify(): sys.exit(1)

# ---------- Hebrew version (Nov 12): all text in Hebrew, math taken from the verified English cards ----------
import he_tools, he_trig
cards = [list(c) for c in cards]
def _get(c): return (c[0], c[1], c[2], c[3])
def _W(x): return f'<div dir="rtl">{x}</div>' if x else x   # RTL inside the card text itself (works with any template)
def _S(x): return f'<span dir="rtl">{x}</span>' if x else x   # Why: inline, same line as "למה:"
def _put(c, f, b, w, en_front): c[1], c[2], c[3] = _W(f), _W(b), _W(w); c.append(en_front)
_rep = he_tools.apply(cards, he_trig.HE, he_trig.NEW_MATH, _get, _put, he_trig.DROP, he_trig.SPLITS, he_trig.SAFE)
for _sub, _en, _f, _b, _w, _chk in native:     # cards written directly in Hebrew
    _f, _b, _w = (he_tools.lt(x) for x in (_f, _b, _w))
    _rep += he_tools.native_check(_en, (_f, _b, _w))
    cards.append([_sub, _W(_f), _W(_b), _W(_w), _chk, _en])
import trig_why          # final clarity audit (Nov 12): Why texts for cards that had none (key = card index)
for _i, _w in trig_why.WHY.items():
    if cards[_i][3]: _rep.append((_i, "why file: card already has a Why")); continue
    _w = he_tools.lt(_w); _rep += he_tools.native_check(f"why[{_i}]", (_w,)); cards[_i][3] = _W(_w)
if _rep:
    print("Hebrew translation problems:"); [print(f"  #{i}: {m}") for i, m in _rep]; sys.exit(1)

# ---------- build ----------
CSS = """
.card { font-family: -apple-system, 'Segoe UI', Roboto, 'Arial Hebrew', sans-serif; font-size: 24px; text-align: center;
        color: #1d1d1f; background: #ffffff; line-height: 1.5; padding: 12px; direction: rtl; }
.nightMode.card, .night_mode .card { color: #f2f2f2; background: #1e1e1e; }
.deck { font-size: 13px; color: #8a8a8a; margin-bottom: 18px; letter-spacing: .02em; direction: ltr; }
.answer { font-size: 26px; margin-top: 6px; }
.why { font-size: 17px; color: #5a5a5a; margin: 22px auto 0; max-width: 620px; text-align: right;
       border-right: 3px solid #4a90d9; padding: 4px 12px 4px 0; }
.nightMode .why, .night_mode .why { color: #b8b8b8; }
.why-label { font-weight: 600; color: #4a90d9; }
hr#answer { border: none; border-top: 1px solid #ccc; margin: 18px 0; }
mjx-container { max-width: 100%; overflow-x: auto; overflow-y: hidden; }
mjx-container { position: relative; }
.q, .answer, .why { direction: rtl; unicode-bidi: isolate; }
mjx-assistive-mml { left: 0 !important; right: 0 !important; max-width: 100% !important; }
@media (max-width: 480px) {
  .card { font-size: 18px; padding: 8px; }
  .answer { font-size: 18px; }
  .why { font-size: 15px; }
}
"""
model = genanki.Model(
    1607392319, "Trig (Q / A / Why)",
    fields=[{"name": "Front"}, {"name": "Back"}, {"name": "Why"}],
    templates=[{
        "name": "Card 1",
        "qfmt": '<div class="deck">{{Deck}}</div><div class="q" dir="rtl">{{Front}}</div>',
        "afmt": '{{FrontSide}}<hr id="answer"><div class="answer" dir="rtl">{{Back}}</div>'
                '{{#Why}}<div class="why" dir="rtl"><span class="why-label">למה:</span> {{Why}}</div>{{/Why}}',
    }],
    css=CSS,
)

GUID_FRONT = {'In \\(A\\sin\\theta + B\\cos\\theta\\)<br>\\(= R\\sin(\\theta+\\varphi)\\), how is \\(\\varphi\\) found?': 'In \\(A\\sin\\theta + B\\cos\\theta = R\\sin(\\theta+\\varphi)\\), how is \\(\\varphi\\) found?'}
decks = {}
base_id = 2059400110
for sub, f, bk, why, chk, en_front in cards:
    name = f"Trig Identities::{sub}"
    if name not in decks:
        decks[name] = genanki.Deck(base_id + len(decks), name)
    tag = re.sub(r"[^A-Za-z0-9]+", "_", sub).strip("_")
    decks[name].add_note(genanki.Note(model=model, fields=[f, bk, why],
                                      guid=genanki.guid_for("trig", sub, GUID_FRONT.get(en_front, en_front)), tags=["trig", tag]))

out = "/home/claude/Trig_Identities.apkg"
genanki.Package(list(decks.values())).write_to_file(out)
print("written", out, {k.split("::")[1]: len(v.notes) for k, v in decks.items()})

# preview page for the render checks (same template + CSS, MathJax like Anki) and the expression list for the node check
import html, json, os
rows = []
QF = model.templates[0]["qfmt"]; AF = model.templates[0]["afmt"]
for i, (sub, f, bk, why, chk, en_front) in enumerate(cards):
    q = QF.replace('{{Deck}}', html.escape("Trig Identities::" + sub)).replace('{{Front}}', f)
    a = AF.replace('{{FrontSide}}', q).replace('{{Back}}', bk)
    a = re.sub(r'\{\{#Why\}\}(.*?)\{\{/Why\}\}', (lambda m, why=why: m.group(1).replace('{{Why}}', why)) if why else '', a, flags=re.S)
    rows.append(f'<div class="card card1" id="c{i}" style="width:360px;border:1px solid #ddd;margin:8px;display:inline-block;vertical-align:top">'
                f'<div class="qa" dir="auto">{a}</div></div>')
page = f"""<!doctype html><html dir="ltr"><head><meta charset="utf-8"><style>{CSS}</style>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],packages:['base','ams']}},startup:{{typeset:true}}}};</script>
<script src="../mj/node_modules/mathjax-full/es5/tex-chtml.js"></script></head>
<body style="margin:0;background:#f4f4f4">{''.join(rows)}</body></html>"""
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, 'trigchk'), exist_ok=True)
open(os.path.join(here, 'trigchk', 'preview_trig.html'), 'w').write(page)
json.dump([re.findall(r"\\\((.*?)\\\)", x) for c in cards for x in c[1:4]], open(os.path.join(here, 'mj', 'trig_exprs.json'), 'w'))
