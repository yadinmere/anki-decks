# Mathematical Methods in Physics, English: all cards (text copy)

337 cards. Read-only copy of `decks/Mathematical_Methods_in_Physics.apkg`, made by `src/tools/export_cards.py`. Edit the source in `src/`, never this file. Math is in LaTeX; " / " marks a line break on the card.

## L01 Vectors

1. **Q:** Scalar (סקלר)?
   **A:** A quantity given by one number that doesn't depend on the orientation of the axes
   **Why:** Examples: mass, temperature at a point, distance between two points.

2. **Q:** Vector (וקטור)?
   **A:** An object with a size and a direction (3 components in given axes)
   **Why:** Examples: displacement, velocity, force.

3. **Q:** Scalar, vector, and the inertia tensor: tensors of which rank?
   **A:** 0, 1 and 2
   **Why:** The rank is the number of indices: \(s\), \(v_i\), \(I_{ij}\).

4. **Q:** Unit vector in the direction of \(\vec A\)?
   **A:** \(\hat A = \dfrac{\vec A}{|\vec A|}\)
   **Why:** Dividing by the length leaves length 1 and keeps the direction.

5. **Q:** Does moving (translating) a vector change it?
   **A:** No
   **Why:** Two vectors with the same length and direction are equal, wherever they're drawn.

6. **Q:** Dot product (מכפלה סקלרית): definition?
   **A:** \(\vec A\cdot\vec B = |\vec A||\vec B|\cos\theta\)
   **Why:** \(\theta\) = angle between them. The result is a scalar.

7. **Q:** Dot product in components?
   **A:** \(\vec A\cdot\vec B = A_1B_1 + A_2B_2 + A_3B_3\)
   **Why:** Expand and use \(\hat x\cdot\hat x = 1\), \(\hat x\cdot\hat y = 0\), etc.

8. **Q:** \(\vec A\cdot\vec B = 0\) means?
   **A:** They're perpendicular (or one of them is \(\vec 0\))
   **Why:** \(\cos 90^\circ = 0\).

9. **Q:** \(\vec A\cdot\vec A = \;?\)
   **A:** \(|\vec A|^2\)
   **Why:** \(\theta = 0\), so \(\cos\theta = 1\).

10. **Q:** If \(\hat A\) is a unit vector, what is \(\hat A\cdot\vec B\)?
   **A:** The projection of \(\vec B\) on the direction of \(\hat A\)
   **Why:** For a general \(\vec A\) it's that projection times \(|\vec A|\).

11. **Q:** Cross product (מכפלה וקטורית): size?
   **A:** \(|\vec A\times\vec B| = |\vec A||\vec B|\sin\theta\)
   **Why:** \(\theta\) = angle between them, less than \(180^\circ\).

12. **Q:** Cross product: direction?
   **A:** Perpendicular to both, by the right-hand rule turning from \(\vec A\) to \(\vec B\)
   **Why:** Swapping \(\vec A\) and \(\vec B\) reverses the turning direction, which is why the sign flips.

13. **Q:** Geometric meaning of \(|\vec A\times\vec B|\)?
   **A:** The area of the parallelogram spanned by \(\vec A\) and \(\vec B\)
   **Why:** Base \(|\vec A|\) times height \(|\vec B|\sin\theta\).

14. **Q:** \(\vec B\times\vec A\) in terms of \(\vec A\times\vec B\)?
   **A:** \(-\vec A\times\vec B\) (anti-commutative)
   **Why:** Order matters: swapping the factors flips the sign.

15. **Q:** \(\vec A\times\vec B = \vec 0\) means?
   **A:** They're parallel (or one of them is \(\vec 0\))
   **Why:** \(\sin 0 = 0\).

16. **Q:** Cross product in components?
   **A:** \(x\): \(A_2B_3 - A_3B_2\) / \(y\): \(A_3B_1 - A_1B_3\) / \(z\): \(A_1B_2 - A_2B_1\)
   **Why:** Cyclic pattern of the indices: \(x\) gets \(23 - 32\), \(y\) gets \(31 - 13\), \(z\) gets \(12 - 21\).

17. **Q:** \(\hat x\times\hat y,\ \hat y\times\hat z,\ \hat z\times\hat x\)?
   **A:** \(\hat z,\ \hat x,\ \hat y\)
   **Why:** Cyclic order \(x\to y\to z\to x\) gives a plus sign.

18. **Q:** \(\hat y\times\hat x = \;?\)
   **A:** \(-\hat z\)
   **Why:** Reversed (anti-cyclic) order gives a minus sign.

19. **Q:** \(\hat x\times\hat x = \;?\)
   **A:** \(\vec 0\)
   **Why:** A vector is parallel to itself.

20. **Q:** Right-handed axes means?
   **A:** \(\hat z = \hat x\times\hat y\)
   **Why:** Left-handed axes would have \(\hat x\times\hat y = -\hat z\). The cross-product formulas assume right-handed axes.

21. **Q:** Cross product as a determinant?
   **A:** \(\vec A\times\vec B = \begin{vmatrix}\hat x & \hat y & \hat z\\ A_1 & A_2 & A_3\\ B_1 & B_2 & B_3\end{vmatrix}\)
   **Why:** Expanding along the first row gives the component formula.

22. **Q:** 3×3 determinant (expanding along the first row)?
   **A:** \(\begin{vmatrix}A&B&C\\D&E&F\\G&H&I\end{vmatrix} =\) / \(A(EI-FH) + B(FG-DI)\) / \(+\,C(DH-EG)\)
   **Why:** Each first-row entry times the \(2\times2\) determinant left after deleting its row and column, with signs \(+, -, +\).

23. **Q:** Triple product (מכפלה משולשת): cyclic property?
   **A:** \(\vec A\cdot(\vec B\times\vec C)\) / \(= \vec B\cdot(\vec C\times\vec A)\) / \(= \vec C\cdot(\vec A\times\vec B)\)
   **Why:** All three compute the same volume.

24. **Q:** Geometric meaning of \(|\vec A\cdot(\vec B\times\vec C)|\)?
   **A:** The volume of the parallelepiped (מקבילון) spanned by the three vectors
   **Why:** \(|\vec B\times\vec C|\) is the base area; dotting with \(\vec A\) multiplies by the height.

25. **Q:** Triple product as a determinant?
   **A:** \(\vec A\cdot(\vec B\times\vec C) = \det\begin{pmatrix}A_1&A_2&A_3\\B_1&B_2&B_3\\C_1&C_2&C_3\end{pmatrix}\)
   **Why:** It is the cross-product determinant with \(\hat x, \hat y, \hat z\) replaced by \(A_1, A_2, A_3\).

26. **Q:** Component \(A_1\) as a dot product?
   **A:** \(A_1 = \vec A\cdot\hat x\)
   **Why:** A component is the projection on that axis.

27. **Q:** Length of \(\vec A\) from components?
   **A:** \(|\vec A| = \sqrt{A_1^2 + A_2^2 + A_3^2}\)
   **Why:** \(|\vec A|^2 = \vec A\cdot\vec A\): Pythagoras in 3D.

28. **Q:** Is \(\vec A\times(\vec B\times\vec C) = (\vec A\times\vec B)\times\vec C\)?
   **A:** No, the cross product is not associative
   **Why:** The parentheses matter.

29. **Q:** \(\vec A\times(\vec B\times\vec C) = \;?\) ("BAC − CAB")
   **A:** \(\vec B(\vec A\cdot\vec C) - \vec C(\vec A\cdot\vec B)\)
   **Why:** Follows from the \(\epsilon\epsilon\) identity.

30. **Q:** Free index (אינדקס חופשי)?
   **A:** Appears once in each term; the equation holds for every value 1, 2, 3
   **Why:** \(A_i = B_i\) is three equations.

31. **Q:** Bound (dummy) index (אינדקס קשור)?
   **A:** Appears twice in a term and is summed over 1, 2, 3
   **Why:** Its name doesn't matter: \(A_iB_i = A_jB_j\).

32. **Q:** Einstein summation convention (הסכם הסכימה של אינשטיין)?
   **A:** An index repeated in a term is summed over, without writing \(\sum\)
   **Why:** Example: \(A_iB_i\) means \(A_1B_1 + A_2B_2 + A_3B_3\).

33. **Q:** \(\vec A\cdot\vec B\) in index notation?
   **A:** \(A_iB_i\)
   **Why:** The repeated \(i\) is summed. No free index is left, so the result is a scalar.

34. **Q:** Kronecker delta (הדלתא של קרונקר) \(\delta_{ij}\)?
   **A:** 1 if \(i = j\), 0 if \(i \ne j\)
   **Why:** It's the identity matrix in index form.

35. **Q:** \(\delta_{ij}A_j = \;?\)
   **A:** \(A_i\)
   **Why:** In the sum over \(j\), only the term \(j = i\) survives.

36. **Q:** \(\delta_{ii} = \;?\)
   **A:** 3
   **Why:** Summed over \(i\): \(\delta_{11} + \delta_{22} + \delta_{33}\). A common slip is writing 1.

37. **Q:** Is \(\delta_{ij}\) symmetric?
   **A:** Yes: \(\delta_{ij} = \delta_{ji}\)
   **Why:** \(i = j\) is the same condition as \(j = i\).

38. **Q:** Levi-Civita symbol (סימן לוי-צ׳יוויטה): which components are \(+1\)?
   **A:** \(\epsilon_{123} = \epsilon_{231} = \epsilon_{312} = +1\)
   **Why:** The cyclic orders of 1, 2, 3.

39. **Q:** Levi-Civita: which components are \(-1\)?
   **A:** \(\epsilon_{132} = \epsilon_{213} = \epsilon_{321} = -1\)
   **Why:** The anti-cyclic orders.

40. **Q:** \(\epsilon_{ijk}\) when two indices are equal?
   **A:** 0
   **Why:** Antisymmetry: for example \(\epsilon_{112} = -\epsilon_{112}\), so it must be 0.

41. **Q:** \(\epsilon_{ijk}\) under a cyclic permutation of the indices?
   **A:** Unchanged: \(\epsilon_{ijk} = \epsilon_{kij} = \epsilon_{jki}\)
   **Why:** A cyclic shift equals two swaps, and each swap flips the sign.

42. **Q:** \(\epsilon_{ijk}\) when you swap two indices?
   **A:** It flips sign (antisymmetric)
   **Why:** Example: \(\epsilon_{213} = -\epsilon_{123} = -1\).

43. **Q:** \((\vec A\times\vec B)_i\) in index notation?
   **A:** \(\epsilon_{ijk}A_jB_k\)
   **Why:** Check \(i = 1\): only \(\epsilon_{123}A_2B_3 + \epsilon_{132}A_3B_2\) / \(= A_2B_3 - A_3B_2\) survives.

44. **Q:** \(\vec A\cdot(\vec B\times\vec C)\) in index notation?
   **A:** \(\epsilon_{ijk}A_iB_jC_k\)
   **Why:** \(A_i\) times \((\vec B\times\vec C)_i = \epsilon_{ijk}B_jC_k\). No free index: a scalar.

45. **Q:** \(\epsilon_{ijk}\epsilon_{i\ell m} = \;?\)
   **A:** \(\delta_{j\ell}\delta_{km} - \delta_{jm}\delta_{k\ell}\)
   **Why:** Same first index on both; pair "same positions" minus "crossed positions".

46. **Q:** In \(\epsilon_{ijk}\epsilon_{i\ell m} = \delta_{j\ell}\delta_{km} - \delta_{jm}\delta_{k\ell}\), which indices are free?
   **A:** \(j, k, \ell, m\) (\(i\) is summed)
   **Why:** So it stands for \(3^4 = 81\) equations. (The notes list the free indices as \(i, j, \ell, m\); that's a slip.)

47. **Q:** \((\vec A\times\vec B)\cdot(\vec C\times\vec D) = \;?\)
   **A:** \((\vec A\cdot\vec C)(\vec B\cdot\vec D) - (\vec A\cdot\vec D)(\vec B\cdot\vec C)\)
   **Why:** Write it with two \(\epsilon\)'s and use the \(\epsilon\epsilon\) identity.

48. **Q:** Two cross products in one expression: why give their dummy indices different names?
   **A:** Otherwise one index appears 4 times and the sums can't be separated
   **Why:** \(\epsilon_{ijk}A_jB_k\,\epsilon_{i\ell m}C_\ell D_m\), not \(\epsilon_{ijk}A_jB_k\,\epsilon_{ijk}C_jD_k\).

49. **Q:** In index notation, does the order of the factors matter?
   **A:** No
   **Why:** Each factor is just a number (a component), so they commute. Only the vector notation needs the order.

50. **Q:** Adding two vectors in components?
   **A:** \(\vec A + \vec B =\) / \((A_x + B_x,\ A_y + B_y,\ A_z + B_z)\)
   **Why:** Geometrically: put the tail of \(\vec B\) at the head of \(\vec A\) (the triangle rule).

51. **Q:** When are two vectors equal?
   **A:** When all their components are equal: \(A_i = B_i\) for every \(i\)
   **Why:** One vector equation is three scalar equations.

52. **Q:** Angle \(\theta\) between two vectors?
   **A:** \(\cos\theta = \dfrac{\vec A\cdot\vec B}{|\vec A|\,|\vec B|}\)
   **Why:** Compare the two forms of the dot product: \(|\vec A||\vec B|\cos\theta\) and \(A_iB_i\).

53. **Q:** Vector projection of \(\vec B\) onto \(\vec A\)?
   **A:** \((\hat A\cdot\vec B)\,\hat A = \dfrac{\vec A\cdot\vec B}{|\vec A|^2}\,\vec A\)
   **Why:** It is the part of \(\vec B\) parallel to \(\vec A\). Subtracting it from \(\vec B\) leaves the perpendicular part.

54. **Q:** Orthonormal basis vectors: \(\hat e_i\cdot\hat e_j = \;?\)
   **A:** \(\delta_{ij}\)
   **Why:** Each has length 1 and they are mutually perpendicular. That's why \(A_i = \hat e_i\cdot\vec A\).

## L02 Functions and derivatives

55. **Q:** Domain (תחום הגדרה) and range (טווח) of a function?
   **A:** Domain: all inputs where it's defined. Range: all outputs it can give.

56. **Q:** Domain and range of \(e^x\)?
   **A:** Domain: all real \(x\). Range: \(e^x \gt  0\).

57. **Q:** Inverse function (פונקציה הופכית)?
   **A:** \(f^{-1}\) with \(f^{-1}(f(x)) = x\)
   **Why:** It undoes \(f\). It is not \(1/f\).

58. **Q:** Inverse of \(e^x\), with its domain?
   **A:** \(\ln x\), defined for \(x \gt  0\)
   **Why:** The domain of the inverse is the range of the original.

59. **Q:** Why does \(x^2\) have an inverse only on part of its domain?
   **A:** It isn't one-to-one: \(x\) and \(-x\) give the same value
   **Why:** Restrict to \(x \ge 0\); then the inverse is \(\sqrt x\).

60. **Q:** A limit gives \(0/0\) because of a common factor like \((x - x_0)\): first thing to try?
   **A:** Factor it out and cancel it
   **Why:** During the limit \(x \ne x_0\), so dividing by \((x - x_0)\) is allowed.

61. **Q:** Derivative (definition)?
   **A:** \(f'(x_0) = \displaystyle\lim_{x\to x_0}\frac{f(x)-f(x_0)}{x-x_0}\)
   **Why:** The rate of change of \(f\) at \(x_0\).

62. **Q:** \(\dfrac{d}{dx}x^n = \;?\)
   **A:** \(nx^{n-1}\)
   **Why:** Example: \((x^3)' = 3x^2\). It works for any real \(n\): \((\sqrt x)' = \tfrac12x^{-1/2}\).

63. **Q:** \(\dfrac{d}{dx}\tan x = \;?\)
   **A:** \(\dfrac{1}{\cos^2 x}\)
   **Why:** Quotient rule on \(\sin x/\cos x\), then \(\sin^2 + \cos^2 = 1\).

64. **Q:** \(\dfrac{d}{dx}\ln x = \;?\)
   **A:** \(\dfrac1x\)
   **Why:** \(y = \ln x\) means \(x = e^y\). Differentiate: \(1 = e^y\,\frac{dy}{dx}\), so \(\frac{dy}{dx} = \frac{1}{e^y} = \frac1x\).

65. **Q:** \(\dfrac{d}{dx}\sinh x\) and \(\dfrac{d}{dx}\cosh x\)?
   **A:** \(\cosh x\) and \(\sinh x\) (no minus sign)
   **Why:** Unlike \(\cos\), whose derivative is \(-\sin\).

66. **Q:** Product rule?
   **A:** \((fg)' = f'g + fg'\)
   **Why:** Both factors change: \(\Delta(fg) \approx \Delta f\cdot g + f\cdot\Delta g\).

67. **Q:** Quotient rule?
   **A:** \(\left(\dfrac fg\right)' = \dfrac{f'g - fg'}{g^2}\)
   **Why:** Numerator: derivative of the TOP first, then minus.

68. **Q:** Chain rule?
   **A:** \(\dfrac{d}{dx}f(g(x)) = f'(g(x))\,g'(x)\)
   **Why:** Also written \(\frac{df}{dx} = \frac{df}{dg}\frac{dg}{dx}\).

69. **Q:** \(\dfrac{d}{dx}a^x = \;?\)
   **A:** \(a^x\ln a\)
   **Why:** Write \(a^x = e^{x\ln a}\) and use the chain rule.

70. **Q:** Derivative of an inverse function?
   **A:** \(\dfrac{d}{dx}f^{-1}(x) = \dfrac{1}{f'\!\left(f^{-1}(x)\right)}\)
   **Why:** With \(y = f^{-1}(x)\): \(x = f(y)\), so \(1 = f'(y)\,\frac{dy}{dx}\).

71. **Q:** Linear approximation (הקירוב הליניארי) near \(x_0\)?
   **A:** \(f(x) \approx f(x_0) + f'(x_0)(x - x_0)\)
   **Why:** It's the tangent line to the graph at \(x_0\).

72. **Q:** Linear approximation of \(e^x\) near 0?
   **A:** \(1 + x\)
   **Why:** \(f(0) = 1\) and \(f'(0) = 1\).

73. **Q:** L'Hôpital's rule: the formula?
   **A:** \(\displaystyle\lim\frac{f}{g} = \lim\frac{f'}{g'}\)
   **Why:** From the linear approximations of \(f\) and \(g\) near \(x_0\).

74. **Q:** L'Hôpital's rule: when may you use it?
   **A:** When \(f, g \to 0\) (or both \(\to\infty\)) and \(\lim f'/g'\) exists
   **Why:** It also works for \(x\to\infty\).

75. **Q:** L'Hôpital: do you differentiate the quotient \(f/g\)?
   **A:** No: differentiate \(f\) and \(g\) separately
   **Why:** \(\lim f'/g'\), not \(\lim (f/g)'\).

76. **Q:** Using L'Hôpital on a limit that isn't \(0/0\) or \(\infty/\infty\)?
   **A:** Wrong: the rule doesn't apply
   **Why:** Example: \(\lim_{x\to0}\frac{x+1}{x+2} = \frac12\), but \(\frac{1}{1} = 1\).

77. **Q:** \(\displaystyle\lim_{x\to0}\frac{\sin x}{x} = \;?\)
   **A:** 1
   **Why:** L'Hôpital: \(\cos 0/1\).

78. **Q:** \(\displaystyle\lim_{x\to\infty}x^n e^{-x} = \;?\)
   **A:** 0
   **Why:** Apply L'Hôpital \(n\) times: the exponential beats any power.

## L03 Taylor series

79. **Q:** Taylor series (טור טיילור) of \(f\) around \(x_0\)?
   **A:** \(f(x) = \displaystyle\sum_{n=0}^{\infty}\frac{f^{(n)}(x_0)}{n!}(x - x_0)^n\)
   **Why:** A polynomial built to have the same value and the same derivatives as \(f\) at \(x_0\).

80. **Q:** Taylor coefficient \(c_n\)?
   **A:** \(c_n = \dfrac{f^{(n)}(x_0)}{n!}\)
   **Why:** Differentiate the series \(n\) times and set \(x = x_0\): only the \(n\)-th term survives, as \(n!\,c_n\).

81. **Q:** Taylor series of \(e^x\) around 0?
   **A:** \(1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots\)
   **Why:** Every derivative of \(e^x\) is \(e^x\), which is 1 at \(x = 0\), so \(c_n = \frac{1}{n!}\).

82. **Q:** Taylor series of \(\sin x\) around 0?
   **A:** \(x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \dots\)
   **Why:** Only odd powers: \(\sin\) is odd.

83. **Q:** Taylor series of \(\cos x\) around 0?
   **A:** \(1 - \dfrac{x^2}{2!} + \dfrac{x^4}{4!} - \dots\)
   **Why:** Only even powers. You can also get it by differentiating the \(\sin\) series.

84. **Q:** Taylor series of \((1+x)^p\) around 0?
   **A:** \(1 + px + \dfrac{p(p-1)}{2}x^2 + \dots\)
   **Why:** Works for any real \(p\) (for \(|x| \lt  1\)).

85. **Q:** \(\sqrt{1+x}\) to second order?
   **A:** \(1 + \dfrac x2 - \dfrac{x^2}{8}\)
   **Why:** \((1+x)^p\) with \(p = \tfrac12\).

86. **Q:** \(\dfrac{1}{1-x}\) around 0?
   **A:** \(1 + x + x^2 + x^3 + \dots\) (for \(|x| \lt  1\))
   **Why:** \((1+y)^p\) with \(p = -1\), \(y = -x\).

87. **Q:** \(\ln(1+x)\) around 0?
   **A:** \(x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \dots\)
   **Why:** Integrate the series of \(\frac{1}{1+x}\) term by term.

88. **Q:** Why are a few terms enough when \(|x| \ll 1\)?
   **A:** Each term is much smaller than the one before it
   **Why:** Example: \(x = 0.1\) gives \(x^2 = 0.01\) and \(x^3 = 0.001\).

89. **Q:** What does \(\mathcal O(x^n)\) mean?
   **A:** Terms of order \(x^n\) and higher
   **Why:** Example: \(e^x = 1 + x + \mathcal O(x^2)\).

90. **Q:** How does the linear approximation relate to the Taylor series?
   **A:** It's the Taylor series cut after the \(n = 1\) term
   **Why:** \(n = 0\) gives \(f(x_0)\), and \(n = 1\) gives \(f'(x_0)(x - x_0)\).

91. **Q:** What does the \(n = 2\) term add to the linear approximation?
   **A:** It accounts for \(f'\) changing near \(x_0\) (at rate \(f''(x_0)\))
   **Why:** Similarly, the \(n = 3\) term accounts for \(f''\) changing.

92. **Q:** Expanding around \(x_0 \ne 0\): a shortcut?
   **A:** Write it in terms of \(y = x - x_0\) and use a known series in \(y\)
   **Why:** Example: \(\sin x = \cos(x - \frac\pi2) = \cos y\), then the \(\cos\) series.

93. **Q:** Taylor series around \(x_0\): powers of what?
   **A:** Of \((x - x_0)\), not of \(x\)
   **Why:** The small quantity is the distance from the expansion point.

94. **Q:** Commonly forgotten factor in the Taylor coefficients?
   **A:** The \(\dfrac{1}{n!}\)
   **Why:** It comes from differentiating \(x^n\) \(n\) times, which gives \(n!\).

95. **Q:** Faster way to expand a product like \(\dfrac{\sin x\,\sqrt{1+2x^2}}{x}\)?
   **A:** Multiply the known series of each factor, keeping terms up to the order you need
   **Why:** No need to differentiate the whole product.

96. **Q:** Taylor remainder after the \((\Delta x)^n\) term (Lagrange form)?
   **A:** \(R_n = \dfrac{f^{(n+1)}(\bar x)}{(n+1)!}(\Delta x)^{n+1}\), \(\bar x\) between \(x_0\) and \(x\)
   **Why:** The theorem doesn't say where exactly \(\bar x\) is.

97. **Q:** Bounding the error of a truncated \(\sin\) or \(\cos\) series around 0?
   **A:** \(|R_n| \le \dfrac{|x|^{n+1}}{(n+1)!}\)
   **Why:** Every derivative of \(\sin\) or \(\cos\) is at most 1 in size, so \(|f^{(n+1)}(\bar x)| \le 1\).

98. **Q:** In physics, what kind of quantity should the small parameter of a Taylor expansion be?
   **A:** A dimensionless ratio, like \(x/L \ll 1\)
   **Why:** "Small" means nothing for a quantity with units: small compared to what?

## L04 Integrals

99. **Q:** Definite integral (definition)?
   **A:** \(\displaystyle\int_a^b f(x)\,dx = \lim_{\Delta x\to0}\sum f(x_i)\,\Delta x\)
   **Why:** Split \([a,b]\) into small pieces, add value × width.

100. **Q:** Geometric meaning of \(\int_a^b f\,dx\)?
   **A:** The area between the graph and the \(x\)-axis
   **Why:** Parts where \(f \lt  0\) count as negative area.

101. **Q:** \(\displaystyle\int_a^b dx = \;?\)
   **A:** \(b - a\)
   **Why:** The lengths of the pieces add up to the length of the interval.

102. **Q:** Upper and lower Riemann sums (סכום רימן)?
   **A:** Use the largest / smallest value of \(f\) in each piece
   **Why:** The integral is between them; both tend to it as the pieces shrink.

103. **Q:** Antiderivative (פונקציה קדומה)?
   **A:** \(F\) with \(F'(x) = f(x)\); defined up to an added constant
   **Why:** Differentiation erases the constant, so integration can't recover it.

104. **Q:** \(\displaystyle\int\frac{dx}{x} = \;?\)
   **A:** \(\ln|x| + C\)
   **Why:** For \(x \lt  0\): \(\frac{d}{dx}\ln(-x) = \frac{1}{x}\) too.

105. **Q:** Fundamental theorem of calculus (המשפט היסודי)?
   **A:** \(\displaystyle\int_a^b f(x)\,dx = F(b) - F(a)\)
   **Why:** \(F\) is any antiderivative of \(f\).

106. **Q:** Why is \(G(x) = \int_a^x f(t)\,dt\) an antiderivative of \(f\)?
   **A:** Moving \(x\) to \(x + \Delta x\) adds a sliver of area ≈ \(f(x)\Delta x\)
   **Why:** So \(\Delta G/\Delta x \to f(x)\).

107. **Q:** Integration by parts (אינטגרציה בחלקים)?
   **A:** \(\displaystyle\int f g'\,dx = fg - \int f' g\,dx\)
   **Why:** Integrate the product rule \((fg)' = f'g + fg'\) and rearrange.

108. **Q:** Integration by parts: how to choose \(f\) and \(g'\)?
   **A:** \(f\): the factor that gets simpler when differentiated (like \(x^n\)). \(g'\): one you can integrate.
   **Why:** The goal: the new integral \(\int f'g\,dx\) should be easier than the original.

109. **Q:** Integration by parts with limits?
   **A:** \(\displaystyle\int_a^b fg'\,dx = \Big[fg\Big]_a^b - \int_a^b f'g\,dx\)
   **Why:** The same formula; the boundary term \(fg\) is taken at \(b\) minus at \(a\).

110. **Q:** Substitution (הצבה): the rule?
   **A:** \(\displaystyle\int_a^b f(g(x))\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du\)
   **Why:** With \(u = g(x)\), \(du = g'(x)\,dx\).

111. **Q:** Substitution in a definite integral: what happens to the limits?
   **A:** Change them to the new variable; then no need to go back to \(x\)
   **Why:** When \(x\) goes from \(a\) to \(b\), \(u\) goes from \(g(a)\) to \(g(b)\).

112. **Q:** Substitution: the commonly forgotten step?
   **A:** Replacing \(dx\) using \(du = g'(x)\,dx\)
   **Why:** Writing \(f(u)\,dx\) mixes two variables. The \(g'(x)\) factor is part of the change of variable.

113. **Q:** Integrand with an odd power of \(\cos x\) (times any power of \(\sin x\)): which substitution?
   **A:** \(u = \sin x\): keep one \(\cos x\) for \(du\), turn the rest into \(1 - u^2\)
   **Why:** \(du = \cos x\,dx\) and \(\cos^2x = 1 - \sin^2x\).

114. **Q:** \(\displaystyle\int\sqrt{1-x^2}\,dx\): which substitution?
   **A:** \(x = \sin\theta\), \(dx = \cos\theta\,d\theta\)
   **Why:** Then \(\sqrt{1 - \sin^2\theta} = \cos\theta\) (taking \(-\frac\pi2 \le \theta \le \frac\pi2\)).

115. **Q:** Universal trig substitution: when to use it?
   **A:** For rational functions of \(\sin x\) and \(\cos x\)
   **Why:** It turns the integrand into a rational function of \(t\).

116. **Q:** Universal substitution \(t = \tan\frac x2\): \(\sin x = \;?\)
   **A:** \(\dfrac{2t}{1+t^2}\)
   **Why:** \(\sin x = 2\sin\frac x2\cos\frac x2\). Divide by \(\cos^2\frac x2 + \sin^2\frac x2 = 1\), then top and bottom by \(\cos^2\frac x2\).

117. **Q:** Universal substitution \(t = \tan\frac x2\): \(\cos x = \;?\)
   **A:** \(\dfrac{1-t^2}{1+t^2}\)
   **Why:** \(\cos x = \cos^2\frac x2 - \sin^2\frac x2\). Divide by \(\cos^2\frac x2 + \sin^2\frac x2 = 1\), then top and bottom by \(\cos^2\frac x2\).

118. **Q:** Universal substitution \(t = \tan\frac x2\): \(dx = \;?\)
   **A:** \(\dfrac{2\,dt}{1+t^2}\)
   **Why:** Differentiate \(x = 2\arctan t\).

119. **Q:** Partial fractions (פירוק לשברים חלקיים): the idea?
   **A:** Split a rational function into a sum of simple fractions you can integrate
   **Why:** Example: \(\frac{1}{x(x+1)} = \frac1x - \frac{1}{x+1}\), and each piece integrates to a logarithm.

120. **Q:** \(\displaystyle\int\frac{dx}{x^2 - a^2} = \;?\)
   **A:** \(\dfrac{1}{2a}\ln\left|\dfrac{x-a}{x+a}\right| + C\)
   **Why:** \(\frac{1}{x^2-a^2} = \frac{1}{2a}\left(\frac{1}{x-a} - \frac{1}{x+a}\right)\).

121. **Q:** Rational function where the top's degree ≥ the bottom's: first step?
   **A:** Polynomial division
   **Why:** Partial fractions only work when the top's degree is lower than the bottom's.

122. **Q:** Completing the square: \(x^2 + bx = \;?\)
   **A:** \(\left(x + \frac b2\right)^2 - \frac{b^2}{4}\)
   **Why:** Useful before integrals like \(\int\frac{dx}{x^2 + bx + c}\).

123. **Q:** Integral up to \(\infty\): how is it computed?
   **A:** Integrate up to \(b\), then take \(b \to \infty\)
   **Why:** If the limit exists, the integral converges. Example: \(\int_1^\infty\frac{dx}{x^2} = 1\).

124. **Q:** \(\displaystyle\int_b^a f\,dx\) in terms of \(\int_a^b f\,dx\)?
   **A:** \(-\displaystyle\int_a^b f\,dx\)
   **Why:** From \(F(a) - F(b) = -\big(F(b) - F(a)\big)\).

125. **Q:** Indefinite integral: the classic thing to forget?
   **A:** The \(+C\)
   **Why:** Every \(F + C\) has the same derivative, so all of them are antiderivatives.

126. **Q:** \(\displaystyle\int_{-a}^{a} f(x)\,dx\) for an odd \(f\)? For an even \(f\)?
   **A:** Odd: \(0\). Even: \(2\displaystyle\int_0^a f(x)\,dx\)
   **Why:** The areas on the two sides of zero cancel (odd) or are equal (even).

127. **Q:** Average value of \(f\) on \([a, b]\)?
   **A:** \(\dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,dx\)
   **Why:** The height of the rectangle on \([a, b]\) that has the same area.

128. **Q:** Linearity of the integral?
   **A:** \(\displaystyle\int(af + bg)\,dx\) / \(= a\displaystyle\int f\,dx + b\displaystyle\int g\,dx\)
   **Why:** Sums and constants pass through. There is no such rule for a product \(fg\).

129. **Q:** Units of \(\displaystyle\int f\,dx\)?
   **A:** The units of \(f\) times the units of \(x\)
   **Why:** It is a sum of products \(f\,\Delta x\). Example: \(\int v\,dt\) is a length.

## L05 Curves and curvilinear coordinates

130. **Q:** Path (מסילה) describing a curve?
   **A:** \(\vec r(t) = (x(t), y(t), z(t))\), \(t_i \le t \le t_f\)
   **Why:** \(t\) increases monotonically along the curve.

131. **Q:** Is the parametrization of a curve unique?
   **A:** No: any monotonic function \(T(t)\) can replace \(t\)
   **Why:** Paths describing the same curve are called equivalent paths (מסילות שקולות).

132. **Q:** Is the path parameter \(t\) a time?
   **A:** Not necessarily; it's just a label for the points
   **Why:** "Velocity" along the path is only an analogy.

133. **Q:** "Velocity" along a path?
   **A:** \(\vec v(t) = \dot{\vec r}(t) = (\dot x, \dot y, \dot z)\); speed \(v = |\vec v|\)

134. **Q:** Right-handed helix (radius \(a\), pitch parameter \(h\))?
   **A:** \(\vec r(t) = (a\cos t,\ a\sin t,\ ht)\)
   **Why:** The left-handed one has \(-a\sin t\) in \(y\).

135. **Q:** Arc length between \(A\) and \(B\) (general form)?
   **A:** \(s_{AB} = \displaystyle\int_A^B |d\vec r|\) / \(= \displaystyle\int_A^B\sqrt{dx^2 + dy^2 + dz^2}\)
   **Why:** Add up the lengths \(|d\vec r|\) of tiny straight pieces (Pythagoras on each one).

136. **Q:** Is \(\int\sqrt{dx^2+dy^2+dz^2}\) a triple integral?
   **A:** No, it's one-dimensional
   **Why:** \(dx, dy, dz\) aren't independent: the curve ties them together.

137. **Q:** Arc length when the curve is given as \(y(x), z(x)\)?
   **A:** \(s = \displaystyle\int\sqrt{1 + y'(x)^2 + z'(x)^2}\,dx\)
   **Why:** Factor \(dx\) out of the square root.

138. **Q:** Arc length with a parameter \(t\)?
   **A:** \(s = \displaystyle\int_{t_A}^{t_B}\left|\frac{d\vec r}{dt}\right|dt = \int v(t)\,dt\)
   **Why:** The "time" is fictional; the result is a real length.

139. **Q:** Does the arc length depend on the parametrization?
   **A:** No
   **Why:** Example: \((t, t^2, 0)\) on \([1,4]\) and \((t^2, t^4, 0)\) on \([1,2]\) give the same length.

140. **Q:** Natural (arc-length) parameter \(s\)?
   **A:** \(s(t) = \displaystyle\int_{t_i}^t v(t')\,dt'\), the distance along the curve
   **Why:** With \(s\) as the parameter, \(|d\vec r/ds| = 1\).

141. **Q:** Circle of radius \(R\) with the arc-length parameter?
   **A:** \(\vec r(s) = R\left(\cos\frac sR,\ \sin\frac sR,\ 0\right)\)
   **Why:** The angle is arc length ÷ radius.

142. **Q:** Orthogonal curvilinear coordinates (קואורדינטות עקומות אורתוגונליות)?
   **A:** Three families of coordinate lines that meet at right angles

143. **Q:** Curvilinear unit vectors \(\hat e_i\): how do they differ from \(\hat x, \hat y, \hat z\)?
   **A:** Their directions depend on the position
   **Why:** Example: \(\hat r\) points away from the origin, which is a different direction at each point.

144. **Q:** Scale factor (מקדם קנה מידה) \(h_i\)?
   **A:** \(dl_i = h_i\,dx_i\): converts a coordinate change into a length
   **Why:** Example: changing \(\varphi\) by \(d\varphi\) at radius \(r_\perp\) moves you \(r_\perp\,d\varphi\).

145. **Q:** \(d\vec r\) in orthogonal curvilinear coordinates?
   **A:** \(d\vec r = \sum_i h_i\,dx_i\,\hat e_i\)

146. **Q:** Volume element in orthogonal curvilinear coordinates?
   **A:** \(dV = h_1h_2h_3\,dx_1\,dx_2\,dx_3\)
   **Why:** A small box with sides \(h_i\,dx_i\).

147. **Q:** Surface element \(d\vec S_{ij}\) in curvilinear coordinates?
   **A:** \(h_i\,dx_i\,h_j\,dx_j\,\hat e_k\) (\(i,j,k\) cyclic)
   **Why:** Area of the face times its normal.

148. **Q:** Cylindrical scale factors \((r_\perp, \varphi, z)\)?
   **A:** \(h_{r_\perp} = 1,\ h_\varphi = r_\perp,\ h_z = 1\)
   **Why:** Only \(\varphi\) is an angle: a change \(d\varphi\) at distance \(r_\perp\) from the axis covers a length \(r_\perp\,d\varphi\).

149. **Q:** Cylindrical \(d\vec r\)?
   **A:** \(d\vec r = dr_\perp\,\hat r_\perp + r_\perp\,d\varphi\,\hat\varphi + dz\,\hat z\)

150. **Q:** Spherical scale factors \((r, \theta, \varphi)\)?
   **A:** \(h_r = 1,\ h_\theta = r,\ h_\varphi = r\sin\theta\)
   **Why:** \(r\) is a length. \(d\theta\) moves on a circle of radius \(r\); \(d\varphi\) on a circle of radius \(r\sin\theta\).

151. **Q:** Why is \(h_\varphi = r\sin\theta\) in spherical coordinates?
   **A:** Changing \(\varphi\) moves on a circle of radius \(r\sin\theta\) (the distance from the \(z\)-axis)

152. **Q:** Spherical \(d\vec r\)?
   **A:** \(d\vec r = dr\,\hat r + r\,d\theta\,\hat\theta + r\sin\theta\,d\varphi\,\hat\varphi\)

153. **Q:** Spherical: area element on a sphere of radius \(r\)?
   **A:** \(d\vec S_{\theta\varphi} = r^2\sin\theta\,d\theta\,d\varphi\,\hat r\)
   **Why:** \(h_\theta h_\varphi = r\cdot r\sin\theta\), pointing along \(\hat r\).

154. **Q:** Cylindrical \(r_\perp\) vs spherical \(r\)?
   **A:** \(r_\perp = \sqrt{x^2+y^2}\) (distance from the \(z\)-axis), \(r = \sqrt{x^2+y^2+z^2}\) (from the origin)
   **Why:** The notes for lecture 9 write cylindrical \(r\) without the \(\perp\); same meaning.

## L06 First-order ODEs

155. **Q:** Differential equation (משוואה דיפרנציאלית): what is the unknown?
   **A:** A function (like \(x(t)\))
   **Why:** An ordinary equation is solved by a number; this one is solved by a whole function.

156. **Q:** Order of a differential equation?
   **A:** The highest derivative that appears

157. **Q:** General first-order equation?
   **A:** \(\dfrac{dx}{dt} = p(t, x)\)

158. **Q:** Separable equation (הפרדת משתנים): its form?
   **A:** \(\dfrac{dx}{dt} = \dfrac{m(t)}{n(x)}\)
   **Why:** The right side splits into a part with only \(t\) and a part with only \(x\).

159. **Q:** Separable equation, step 1?
   **A:** Move everything with \(x\) to the \(dx\) side and everything with \(t\) to the \(dt\) side: \(n(x)\,dx = m(t)\,dt\)

160. **Q:** Separable equation, step 2?
   **A:** Integrate both sides: \(\int n(x)\,dx = \int m(t)\,dt + C\)

161. **Q:** Separable equation, step 3?
   **A:** Solve for \(x(t)\), then fix \(C\) from the initial condition

162. **Q:** Why is "moving \(dx\) and \(dt\) around" legitimate?
   **A:** It's really a substitution: \(\int n(x(t))\,\dot x\,dt = \int n(x)\,dx\)

163. **Q:** What does the initial condition (תנאי התחלה) do?
   **A:** Fixes the integration constant \(C\)
   **Why:** Without it there's a whole family of solutions.

164. **Q:** Using the initial condition without a \(C\)?
   **A:** Definite integrals: \(\displaystyle\int_{x_0}^{X}n(x)\,dx = \int_{t_0}^{T}m(t)\,dt\)
   **Why:** The lower limits are the initial values.

165. **Q:** How many constants are in the general solution of a first-order equation?
   **A:** One
   **Why:** One integration, one constant. An equation of order \(n\) has \(n\) of them.

166. **Q:** Linear first-order equation (משוואה ליניארית)?
   **A:** \(\dot x = f(t)\,x + g(t)\)
   **Why:** Only the first powers of \(x\) and \(\dot x\) appear.

167. **Q:** Homogeneous (הומוגנית) linear equation?
   **A:** \(g(t) = 0\): \(\dot x = f(t)\,x\)
   **Why:** Then \(x = 0\) is a solution, and any multiple of a solution is again a solution.

168. **Q:** Solution of \(\dot x = f(t)\,x\)?
   **A:** \(x = C\,e^{F(t)}\), with \(F(t) = \int f(t)\,dt\)
   **Why:** Separable: \(\frac{dx}{x} = f\,dt\), so \(\ln x = F + \text{const}\).

169. **Q:** Linear non-homogeneous equation: the ansatz (variation of constants)?
   **A:** \(x(t) = c(t)\,e^{F(t)}\)
   **Why:** Like the homogeneous solution, but the constant becomes a function.

170. **Q:** Variation of constants: what equation does \(c(t)\) satisfy?
   **A:** \(\dot c = g(t)\,e^{-F(t)}\)
   **Why:** Substituting the ansatz, the \(f\,c\,e^F\) terms cancel.

171. **Q:** Variation of constants: then \(c(t) = \;?\)
   **A:** \(c(t) = \displaystyle\int g(t)\,e^{-F(t)}\,dt\) (+ constant)
   **Why:** This constant stays in the final answer.

172. **Q:** Why don't you need a constant when computing \(F = \int f\,dt\)?
   **A:** It cancels: it appears as \(e^{C}\) in \(x\) and \(e^{-C}\) in \(c(t)\)

173. **Q:** After solving a differential equation, how do you check the answer?
   **A:** Substitute it back into the equation, and check the initial condition
   **Why:** Quick, and it catches algebra and sign errors.

174. **Q:** Solving \(\ln x = F(t) + C\): the common slip?
   **A:** Forgetting that \(e^{F+C} = A\,e^{F}\): the constant multiplies, not adds

## L07 Second-order ODEs

175. **Q:** Linear second-order equation?
   **A:** \(\ddot x + p(t)\,\dot x + q(t)\,x = g(t)\)
   **Why:** Nonlinear if terms like \(x^2\), \(\dot x^2\) or \(x\dot x\) appear.

176. **Q:** Initial value problem for a second-order equation: which data?
   **A:** \(x(t_0)\) and \(\dot x(t_0)\)
   **Why:** Two integration constants need two conditions.

177. **Q:** Existence and uniqueness (משפט הקיום והיחידות) for linear 2nd order?
   **A:** If \(p, q, g\) are continuous on an open interval, the IVP has exactly one solution there

178. **Q:** Why does knowing \(x(t_0)\) and \(\dot x(t_0)\) determine the solution?
   **A:** The equation gives \(\ddot x(t_0)\), so you can step forward to \(t_0 + \Delta t\) and repeat

179. **Q:** Superposition principle (עקרון הסופרפוזיציה)?
   **A:** For a linear homogeneous equation, \(a_1x_1 + a_2x_2\) is a solution if \(x_1, x_2\) are
   **Why:** Substituting, the equation splits into one for \(x_1\) and one for \(x_2\), each zero.

180. **Q:** \(\ddot x + p\dot x + qx = 0\) (constant \(p, q\)): the guess?
   **A:** \(x = e^{rt}\)
   **Why:** Differentiating \(e^{rt}\) only multiplies it by \(r\), so every term keeps the same factor \(e^{rt}\).

181. **Q:** Characteristic equation (המשוואה האופיינית)?
   **A:** \(r^2 + pr + q = 0\)
   **Why:** Substituting \(e^{rt}\) gives \(e^{rt}(r^2 + pr + q) = 0\).

182. **Q:** Which number decides the type of solution?
   **A:** The discriminant \(D = p^2 - 4q\)
   **Why:** It is the discriminant of the characteristic equation: it tells whether the roots are real, equal or complex.

183. **Q:** \(D \gt  0\): general solution?
   **A:** \(x = a_1e^{r_1t} + a_2e^{r_2t}\)
   **Why:** Two different real roots.

184. **Q:** \(D = 0\): general solution?
   **A:** \(x = (a_1 + a_2t)\,e^{rt}\), with \(r = -\frac p2\)
   **Why:** One root only, so the second solution is \(te^{rt}\).

185. **Q:** \(D = 0\) and you write only \(x = ae^{rt}\): what's wrong?
   **A:** Only one constant, so you can't match both \(x(t_0)\) and \(\dot x(t_0)\)
   **Why:** The missing solution is \(te^{rt}\).

186. **Q:** \(D \lt  0\), roots \(r = -\lambda \pm i\mu\): general real solution?
   **A:** \(x = e^{-\lambda t}(a_1\cos\mu t + a_2\sin\mu t)\)
   **Why:** By Euler's formula, \(e^{(-\lambda \pm i\mu)t} = e^{-\lambda t}(\cos\mu t \pm i\sin\mu t)\).

187. **Q:** Complex roots but \(x\) is a real position: why are complex solutions still useful?
   **A:** Their combinations \(\frac12(x_+ + x_-)\) and \(\frac{1}{2i}(x_+ - x_-)\) are real solutions
   **Why:** Superposition allows any linear combination.

188. **Q:** Difference of two solutions of the NON-homogeneous equation?
   **A:** A solution of the homogeneous equation
   **Why:** The \(g(t)\) cancels in the difference.

189. **Q:** General solution of the non-homogeneous equation?
   **A:** Homogeneous solution (2 constants) + one particular solution \(\tilde X\)
   **Why:** Any two solutions differ by a homogeneous solution, so one particular solution is enough.

190. **Q:** Particular solution guess for \(g = g_0e^{\lambda t}\)?
   **A:** \(\tilde X = c\,e^{\lambda t}\), \(c = \dfrac{g_0}{\lambda^2 + p\lambda + q}\)
   **Why:** Substituting gives \(c\,(\lambda^2 + p\lambda + q) = g_0\). It fails if \(\lambda\) is a root of the characteristic equation.

191. **Q:** Particular solution guess for \(g = g_0\cos\omega t\) (or \(\sin\))?
   **A:** \(\tilde X = A\cos\omega t + B\sin\omega t\)
   **Why:** Both terms are needed: the \(\dot x\) term turns cos into sin.

192. **Q:** Guess for \(g = g_0\cos\omega t\) with only \(A\cos\omega t\)?
   **A:** Fails when \(p \ne 0\): you need \(+B\sin\omega t\) too

193. **Q:** Particular solution guess for a polynomial \(g\) of degree \(N\)?
   **A:** A polynomial of degree \(N\)
   **Why:** Derivatives of a polynomial are polynomials of lower degree, so the left side is again a polynomial of degree \(N\) (when \(q \ne 0\)).

194. **Q:** Standard guess coincides with a homogeneous solution: fix?
   **A:** Multiply the guess by \(t\) (by \(t^2\) if it's a double root)
   **Why:** Example: \(\ddot x - 2\dot x + x = e^t\) has particular solution \(\frac12t^2e^t\).

195. **Q:** \(g\) is a sum or product of functions from the guess table?
   **A:** Use the sum or product of the matching guesses

196. **Q:** \(\ddot x + p\dot x + qx = g_0\cos\omega t\): amplitude \(G\) of the forced oscillation?
   **A:** \(G = \dfrac{g_0}{\sqrt{(q - \omega^2)^2 + p^2\omega^2}}\)

197. **Q:** Same equation: phase lag \(\delta\) in \(G\cos(\omega t - \delta)\)?
   **A:** \(\tan\delta = \dfrac{p\,\omega}{q - \omega^2}\)
   **Why:** Exactly: \(\sin\delta = p\omega/\sqrt{\cdots}\), \(\cos\delta = (q - \omega^2)/\sqrt{\cdots}\), which fixes the quadrant.

198. **Q:** \(A\cos\omega t + B\sin\omega t\) as one cosine?
   **A:** \(G\cos(\omega t - \delta)\), \(G = \sqrt{A^2 + B^2}\), \(\cos\delta = \frac AG,\ \sin\delta = \frac BG\)
   **Why:** Expand \(G\cos(\omega t - \delta)\) / \(= G\cos\delta\cos\omega t + G\sin\delta\sin\omega t\) / and compare the coefficients.

199. **Q:** Spring + linear drag \(m\ddot x = -kx - b\dot x\): \(p\) and \(q\)?
   **A:** \(p = b/m,\ q = k/m\)
   **Why:** Divide the equation by \(m\): \(\ddot x + \frac bm\dot x + \frac km x = 0\).

200. **Q:** Natural frequency of the spring?
   **A:** \(\omega_0 = \sqrt{k/m}\)

201. **Q:** Small drag (\(D \lt  0\)): oscillation frequency \(\mu\)?
   **A:** \(\mu = \sqrt{\omega_0^2 - \dfrac{b^2}{4m^2}} \lt \omega_0\)
   **Why:** Drag slows the oscillation a little.

202. **Q:** Small drag: decay time of the free oscillation?
   **A:** \(1/\lambda = 2m/b\)
   **Why:** \(\lambda = p/2 = b/(2m)\) is minus the real part of the roots.

203. **Q:** Driven damped spring after a long time: what's left?
   **A:** Only the forced oscillation at the driving frequency \(\omega\)
   **Why:** The homogeneous part decays; the forced part doesn't depend on the initial conditions.

204. **Q:** Resonance (תהודה)?
   **A:** The forced amplitude is largest when \(\omega \approx \omega_0\), especially with small drag
   **Why:** In \(G\), the term \((q - \omega^2)^2\) vanishes at \(\omega^2 = q = \omega_0^2\), leaving only the small drag term.

205. **Q:** Large drag (\(D \gt  0\)): sign of the roots?
   **A:** Both real and negative
   **Why:** \(\sqrt{p^2 - 4q} \lt p\) because \(q \gt 0\).

206. **Q:** When can the \(2\times2\) system for \(A, B\) have no solution?
   **A:** Only if \(p = 0\) and \(q = \omega^2\)
   **Why:** No drag and driving exactly at the natural frequency.

## L08 Multivariable functions

207. **Q:** Partial derivative (נגזרת חלקית) \(\partial f/\partial x\)?
   **A:** The derivative with respect to \(x\), holding the other variables constant
   **Why:** Example: \(f = x^2y\) gives \(\partial f/\partial x = 2xy\) and \(\partial f/\partial y = x^2\).

208. **Q:** Mixed partials: is \(f_{xy} = f_{yx}\)?
   **A:** Yes, when \(f\) and these derivatives are continuous
   **Why:** The notes call this Euler's theorem; it's also known as Schwarz's or Clairaut's theorem.

209. **Q:** Short notations for \(\dfrac{\partial^2 f}{\partial x\,\partial y}\)?
   **A:** \(\partial_x\partial_y f = f_{xy}\)

210. **Q:** Total differential (הדיפרנציאל) of \(f(x,y)\)?
   **A:** \(df = \dfrac{\partial f}{\partial x}dx + \dfrac{\partial f}{\partial y}dy\)
   **Why:** The change of \(f\) in a small step: the change caused by \(dx\) plus the change caused by \(dy\).

211. **Q:** \(\dfrac{d}{dt}f(x(t), y(t)) = \;?\)
   **A:** \(\dfrac{\partial f}{\partial x}\dfrac{dx}{dt} + \dfrac{\partial f}{\partial y}\dfrac{dy}{dt}\)
   **Why:** Example: \(f = x^2 + y^2\), \(x = t^2\), \(y = t\) gives \(4t^3 + 2t\).

212. **Q:** \(\dfrac{d}{dt}f(t, x(t)) = \;?\)
   **A:** \(\dfrac{\partial f}{\partial t} + \dfrac{\partial f}{\partial x}\dfrac{dx}{dt}\)
   **Why:** \(t\) appears both directly and through \(x\).

213. **Q:** \(f(x,y)\) with \(x(u,v), y(u,v)\): \(\dfrac{\partial f}{\partial u} = \;?\)
   **A:** \(\dfrac{\partial f}{\partial x}\dfrac{\partial x}{\partial u} + \dfrac{\partial f}{\partial y}\dfrac{\partial y}{\partial u}\)

214. **Q:** Nabla operator (נבלה)?
   **A:** \(\vec\nabla = (\partial_x, \partial_y, \partial_z)\)
   **Why:** A vector of derivative operators.

215. **Q:** Gradient (גרדיאנט)?
   **A:** \(\vec\nabla f = \left(\dfrac{\partial f}{\partial x}, \dfrac{\partial f}{\partial y}, \dfrac{\partial f}{\partial z}\right)\)

216. **Q:** \(df\) using the gradient?
   **A:** \(df = \vec\nabla f\cdot d\vec r\)
   **Why:** The total differential written as a dot product, with \(d\vec r = (dx, dy, dz)\).

217. **Q:** Directional derivative (נגזרת כיוונית)?
   **A:** \(D_{\hat a}f = \vec\nabla f\cdot\hat a\), with \(\hat a\) a unit vector
   **Why:** Take \(d\vec r = \hat a\,ds\) in \(df = \vec\nabla f\cdot d\vec r\).

218. **Q:** Directional derivative with a non-unit direction vector?
   **A:** Normalize it first
   **Why:** Otherwise the rate is multiplied by the vector's length.

219. **Q:** Direction of fastest increase of \(f\), and the rate?
   **A:** Along \(\vec\nabla f\), at rate \(|\vec\nabla f|\)
   **Why:** \(D_{\hat a}f = |\vec\nabla f|\cos\theta\) is largest at \(\theta = 0\).

220. **Q:** Level curve (קו גובה)?
   **A:** The set of points where \(f(x,y)\) has a constant value
   **Why:** Like a height line on a map: walking along it, \(f\) doesn't change.

221. **Q:** Gradient vs the level curve through a point?
   **A:** Perpendicular
   **Why:** Along the level curve \(df = 0 = \vec\nabla f\cdot d\vec r\).

222. **Q:** Level surface (משטח רמה) of \(f(x,y,z)\)?
   **A:** \(f(x,y,z) = w_0\), a constant; \(\vec\nabla f\) is normal to it

223. **Q:** Tangent plane to the graph \(z = f(x,y)\) at \((x_0,y_0)\)?
   **A:** \(z - z_0 = f_x(x - x_0) + f_y(y - y_0)\)
   **Why:** The 2-variable linear approximation.

224. **Q:** Tangent plane to a level surface at \(\vec r_0\)?
   **A:** \(\vec\nabla f(\vec r_0)\cdot(\vec r - \vec r_0) = 0\)
   **Why:** The plane perpendicular to the gradient.

225. **Q:** Implicit surface \(f(x,y,z) = w_0\): \(\dfrac{\partial z}{\partial x} = \;?\)
   **A:** \(-\dfrac{\partial f/\partial x}{\partial f/\partial z}\)
   **Why:** On the surface \(df = 0\). With \(y\) held fixed: \(f_x\,dx + f_z\,dz = 0\).

226. **Q:** 2-variable Taylor series to second order?
   **A:** \(f + f_x\Delta x + f_y\Delta y\) / \(+\,\tfrac12(f_{xx}\Delta x^2 + 2f_{xy}\Delta x\Delta y\) / \(+\,f_{yy}\Delta y^2)\)
   **Why:** All derivatives at \((x_0, y_0)\). Note the factor 2 on the mixed term.

227. **Q:** 2-variable Taylor series, compact form?
   **A:** \(f(\vec r_0 + \Delta\vec r) =\) / \(\displaystyle\sum_n \frac{1}{n!}(\Delta\vec r\cdot\vec\nabla)^n f(\vec r_0)\)

228. **Q:** Taylor series of a function of a combination like \(xy\): shortcut?
   **A:** Substitute \(t = xy\) into the known one-variable series
   **Why:** Example: \(e^{xy} = 1 + xy + \frac{(xy)^2}{2} + \dots\), no partial derivatives needed.

229. **Q:** Critical (suspicious) point of \(f(x,y)\)?
   **A:** \(\vec\nabla f = 0\): \(f_x = f_y = 0\)
   **Why:** Then the derivative in every direction is 0.

230. **Q:** Second-derivative test: the quantity \(D\)?
   **A:** \(D = f_{xx}f_{yy} - f_{xy}^2\)
   **Why:** The determinant of the matrix of second derivatives.

231. **Q:** \(D \gt 0\) at a critical point?
   **A:** Minimum if \(f_{xx} \gt 0\), maximum if \(f_{xx} \lt 0\)
   **Why:** \(f_{xx}\) and \(f_{yy}\) then have the same sign, so either one works.

232. **Q:** \(D \lt 0\) at a critical point?
   **A:** Saddle point (נקודת אוכף): min in one direction, max in another
   **Why:** Example: \(x^2 - y^2\) rises along \(x\) and falls along \(y\).

233. **Q:** \(D = 0\) at a critical point?
   **A:** The test can't decide; you need higher-order terms
   **Why:** Example: \(x^4 + y^4\) (minimum) and \(x^4 - y^4\) (saddle) both have \(D = 0\) at the origin.

234. **Q:** \(f = \tfrac12(x^2 - y^2)\) at the origin?
   **A:** Saddle point
   **Why:** \(f_{xx} = 1\), \(f_{yy} = -1\), so \(D = -1\).

235. **Q:** After finding all critical points, what else must you check?
   **A:** The boundary of the domain
   **Why:** The largest or smallest value may be on the edge.

## L09 Multiple integrals

236. **Q:** \(\iint_S dS\) (integrand 1)?
   **A:** The area of the region \(S\)
   **Why:** Each small piece contributes its own area.

237. **Q:** \(\iint_S f\,dS\) when \(f\) is a mass per unit area?
   **A:** The total mass
   **Why:** Geometrically: the volume under the graph of \(f\).

238. **Q:** Iterated integral: may the inner limits depend on the outer variable?
   **A:** Yes, e.g. \(\int dx\int_{y_1(x)}^{y_2(x)}dy\,f\)
   **Why:** The outermost limits must be constants; only inner limits may depend on outer variables.

239. **Q:** Rectangle and \(f(x)g(y)\): the double integral?
   **A:** \(\left(\int f\,dx\right)\left(\int g\,dy\right)\)
   **Why:** Only when the limits of each variable don't depend on the other.

240. **Q:** Changing the order of integration over a non-rectangular region?
   **A:** Re-describe the limits for the new order
   **Why:** The region stays the same; its description changes.

241. **Q:** Polar coordinates: area element?
   **A:** \(dS = r\,dr\,d\varphi\)
   **Why:** A small piece has sides \(dr\) and \(r\,d\varphi\).

242. **Q:** Circle area with \(\int_0^{2\pi}\!d\varphi\int_0^R dr\) (no \(r\))?
   **A:** Gives \(2\pi R\), wrong: the area element needs the factor \(r\)
   **Why:** The right one: \(\int_0^{2\pi}d\varphi\int_0^R r\,dr = \pi R^2\).

243. **Q:** Jacobian (יעקוביאן) for \(x, y \to u, v\)?
   **A:** \(dx\,dy = \left|\det\dfrac{\partial(x,y)}{\partial(u,v)}\right|du\,dv\)
   **Why:** The absolute value keeps the area positive.

244. **Q:** Why does the Jacobian determinant appear?
   **A:** A small \(du\,dv\) becomes a parallelogram whose area is a cross product
   **Why:** Its sides are \(\frac{\partial\vec r}{\partial u}du\) and \(\frac{\partial\vec r}{\partial v}dv\).

245. **Q:** Jacobian for polar coordinates?
   **A:** \(r\)
   **Why:** \(\det\begin{pmatrix}\cos\varphi & -r\sin\varphi\\ \sin\varphi & r\cos\varphi\end{pmatrix} = r\).

246. **Q:** 3D Jacobian?
   **A:** \(dV = \left|\det\dfrac{\partial(x,y,z)}{\partial(u,v,w)}\right|du\,dv\,dw\)
   **Why:** From the triple product (volume of a parallelepiped).

247. **Q:** Spherical coordinates: \(x, y, z\)?
   **A:** \(x = r\sin\theta\cos\varphi\) / \(y = r\sin\theta\sin\varphi\) / \(z = r\cos\theta\)
   **Why:** \(\theta\) is measured from the \(z\)-axis.

248. **Q:** Spherical coordinates: ranges?
   **A:** \(r \ge 0,\ 0 \le \theta \le \pi,\ 0 \le \varphi \lt 2\pi\)
   **Why:** \(\theta\) only goes to \(\pi\), not \(2\pi\).

249. **Q:** Spherical volume element?
   **A:** \(dV = r^2\sin\theta\,dr\,d\theta\,d\varphi\)
   **Why:** A small box with sides \(dr\), \(r\,d\theta\) and \(r\sin\theta\,d\varphi\).

250. **Q:** Volume of a ball of radius \(R\)?
   **A:** \(\frac43\pi R^3\)
   **Why:** \(\int_0^R r^2dr\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\varphi = \frac{R^3}{3}\cdot2\cdot2\pi\).

251. **Q:** Cylindrical volume element?
   **A:** \(dV = r\,dr\,d\varphi\,dz\)
   **Why:** The polar area element \(r\,dr\,d\varphi\) times the height \(dz\).

252. **Q:** Solid angle element (זווית מרחבית) \(d\Omega\)?
   **A:** \(d\Omega = \sin\theta\,d\theta\,d\varphi\)
   **Why:** On a sphere of radius \(r\): \(dS = r^2d\Omega\).

253. **Q:** Total solid angle around a point?
   **A:** \(4\pi\)
   **Why:** \(\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\varphi = 2\cdot2\pi\). So a sphere's area is \(4\pi R^2\).

254. **Q:** Area of a piece of a sphere of radius \(R\) seen at solid angle \(\Omega\)?
   **A:** \(S = R^2\Omega\)
   **Why:** Like arc length \(\ell = R\theta\) in 2D.

255. **Q:** Gaussian integral \(\displaystyle\int_{-\infty}^{\infty}e^{-x^2}dx\)?
   **A:** \(\sqrt\pi\)
   **Why:** Square it, write as a double integral, switch to polar coordinates.

256. **Q:** Center of mass of a continuous body?
   **A:** \(\vec R_{cm} = \dfrac{1}{M}\displaystyle\int\vec r\,dm\), with \(dm = \rho\,dV\)
   **Why:** It is the sum \(\frac1M\sum m_i\vec r_i\) with the pieces made infinitely small.

## L10 Vector fields

257. **Q:** Scalar field vs vector field (שדה סקלרי / שדה וקטורי)?
   **A:** A function of position returning a number / a vector
   **Why:** Examples: temperature is a scalar field; wind velocity is a vector field.

258. **Q:** Gradient: what kind of field does it give?
   **A:** A vector field (from a scalar field)
   **Why:** Not every vector field is a gradient.

259. **Q:** Divergence (דיברגנץ)?
   **A:** \(\vec\nabla\cdot\vec F = \partial_xF_x + \partial_yF_y + \partial_zF_z\) / \(= \partial_iF_i\)
   **Why:** Vector field in, scalar field out.

260. **Q:** Curl (רוטור) in components?
   **A:** \(x\): \(\partial_yF_z - \partial_zF_y\) / \(y\): \(\partial_zF_x - \partial_xF_z\) / \(z\): \(\partial_xF_y - \partial_yF_x\)
   **Why:** The same cyclic pattern as the cross product, with \(\partial\) in place of the first vector.

261. **Q:** Curl in index notation?
   **A:** \(\vec\nabla\times\vec F = \epsilon_{ijk}\,\partial_jF_k\,\hat e_i\)
   **Why:** The cross-product formula \(\epsilon_{ijk}A_jB_k\) with \(A_j\) replaced by \(\partial_j\).

262. **Q:** Divergence: intuitive meaning?
   **A:** Net outflow per unit volume: a source (\(\gt 0\)) or a sink (\(\lt 0\))

263. **Q:** Curl: intuitive meaning?
   **A:** Swirl: a small paddle wheel would spin, with its axis along the curl (right-hand rule)

264. **Q:** Source-free (חסר-מקורות) field?
   **A:** \(\vec\nabla\cdot\vec F = 0\) everywhere

265. **Q:** Irrotational (לא-סיבובי) field?
   **A:** \(\vec\nabla\times\vec F = \vec 0\) everywhere

266. **Q:** A field pointing straight away from the origin, like \(\vec r\): divergence or curl?
   **A:** Divergence, no curl
   **Why:** It spreads out from a source but doesn't swirl: \(\vec\nabla\cdot\vec r = 3\), \(\vec\nabla\times\vec r = \vec 0\).

267. **Q:** A field circling the \(z\)-axis, like \((-y, x, 0)\): divergence or curl?
   **A:** Curl, no divergence
   **Why:** It swirls but nothing spreads out: curl \(= 2\hat z\), divergence 0.

268. **Q:** Conservative field (שדה משמר), the notes' sign convention?
   **A:** \(\vec F = -\vec\nabla\phi\)
   **Why:** \(\phi\) is the scalar potential (פוטנציאל סקלרי). Note the minus.

269. **Q:** Is every conservative field irrotational?
   **A:** Yes: \(\vec\nabla\times\vec\nabla\phi = 0\)
   **Why:** \(\partial_j\partial_k\phi\) is symmetric in \(j,k\) and \(\epsilon_{ijk}\) is antisymmetric, so the sum is 0.

270. **Q:** Vector potential (פוטנציאל וקטורי)?
   **A:** A field \(\vec A\) with \(\vec F = \vec\nabla\times\vec A\)

271. **Q:** If \(\vec F = \vec\nabla\times\vec A\), then?
   **A:** \(\vec F\) is source-free: \(\vec\nabla\cdot(\vec\nabla\times\vec A) = 0\)
   **Why:** Same symmetric × antisymmetric argument.

272. **Q:** Line integral (אינטגרל מסלולי) of \(\vec F\) along \(C\)?
   **A:** \(\displaystyle\int_C\vec F\cdot d\vec r\)
   **Why:** For a force: the work done along the path.

273. **Q:** Computing a line integral with a parameter \(t\)?
   **A:** \(\displaystyle\int_{t_i}^{t_f}\vec F(\vec r(t))\cdot\frac{d\vec r}{dt}\,dt\)
   **Why:** Substitute \(d\vec r = \frac{d\vec r}{dt}\,dt\): it becomes an ordinary integral over \(t\).

274. **Q:** Does the line integral depend on the parametrization?
   **A:** No (as long as the direction along the curve is the same)
   **Why:** \(\frac{d\vec r}{dT}dT = \frac{d\vec r}{dt}dt\).

275. **Q:** Line integral of a conservative field \(\vec F = -\vec\nabla\phi\) from \(\vec r_i\) to \(\vec r_f\)?
   **A:** \(-\left(\phi(\vec r_f) - \phi(\vec r_i)\right)\)
   **Why:** Depends only on the end points, not the path.

276. **Q:** Closed-loop integral of a conservative field?
   **A:** 0
   **Why:** The start and end points are the same, so \(\phi(\vec r_f) - \phi(\vec r_i) = 0\).

277. **Q:** Finding \(\phi\) from \(\vec\nabla\phi\), step 1?
   **A:** Integrate \(\partial_x\phi\) over \(x\); the "constant" is a function \(C(y,z)\)

278. **Q:** Finding \(\phi\) from \(\vec\nabla\phi\), step 2?
   **A:** Differentiate with respect to \(y\), match \(\partial_y\phi\), and solve for \(C(y,z)\) up to \(C(z)\)

279. **Q:** Finding \(\phi\) from \(\vec\nabla\phi\), step 3?
   **A:** Match \(\partial_z\phi\) to find \(C(z)\), then check by taking the gradient

280. **Q:** Area element on a surface \(z = f(x,y)\)?
   **A:** \(dS = \sqrt{1 + f_x^2 + f_y^2}\;dx\,dy\)
   **Why:** \(dx\,dy\) is the projection: \(dS\cos\alpha\), with \(\cos\alpha = \hat n\cdot\hat z\).

281. **Q:** Unit normal to the surface \(z = f(x,y)\) (pointing up)?
   **A:** \(\hat n = \dfrac{(-f_x,\ -f_y,\ 1)}{\sqrt{1 + f_x^2 + f_y^2}}\)
   **Why:** It is the gradient of \(z - f(x,y)\), which is perpendicular to the level surface \(z - f = 0\), divided by its length.

282. **Q:** Flux (שטף) of \(\vec F\) through \(S\)?
   **A:** \(\displaystyle\iint_S\vec F\cdot\hat n\,dS\)
   **Why:** You must choose which way \(\hat n\) points (for a closed surface: usually outward).

283. **Q:** Flux through a sphere of radius \(R\) when \(\vec F\cdot\hat n\) is the same everywhere on it?
   **A:** \((\vec F\cdot\hat n)\times4\pi R^2\)
   **Why:** A constant integrand: multiply by the area.

284. **Q:** Circulation (סירקולציה) of \(\vec F\) around a closed curve \(C\)?
   **A:** \(\Gamma_C = \displaystyle\oint_C\vec F\cdot d\vec r\)

285. **Q:** Curl as a limit?
   **A:** \((\vec\nabla\times\vec F)\cdot\hat n = \displaystyle\lim_{A\to0}\frac{\Gamma_C}{A}\)
   **Why:** Circulation per unit area of a tiny loop perpendicular to \(\hat n\).

286. **Q:** Stokes' theorem (משפט סטוקס)?
   **A:** \(\displaystyle\oint_C\vec F\cdot d\vec r = \iint_S(\vec\nabla\times\vec F)\cdot\hat n\,dS\)
   **Why:** \(S\) is any surface whose boundary is \(C\).

287. **Q:** Stokes: how are the direction of \(C\) and \(\hat n\) related?
   **A:** By the right-hand rule
   **Why:** Fingers along \(C\), thumb along \(\hat n\).

288. **Q:** Stokes: does it matter which surface you pick?
   **A:** No, any surface bounded by \(C\) gives the same flux of the curl
   **Why:** Example in the notes: a disk and a dome both give \(-2\pi a^2\) for \(\vec F = (y, -x, z)\).

289. **Q:** Green's theorem (משפט גרין)?
   **A:** \(\displaystyle\oint_C\vec F\cdot d\vec r = \iint_S\left(\partial_xF_y - \partial_yF_x\right)dS\), \(C\) counterclockwise
   **Why:** Stokes' theorem in the plane.

290. **Q:** For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on the curl?
   **A:** \(\vec\nabla\times\vec F = \vec 0\)
   **Why:** Curl-free implies conservative via Stokes' theorem.

291. **Q:** For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on closed loops?
   **A:** \(\oint_C\vec F\cdot d\vec r = 0\) for every closed loop \(C\)

292. **Q:** For a smooth field, \(\vec F = -\vec\nabla\phi\) is equivalent to which condition on paths?
   **A:** \(\int\vec F\cdot d\vec r\) depends only on the end points, not the path
   **Why:** Two paths with the same ends form a closed loop, whose integral is 0.

293. **Q:** When can "curl = 0" fail to make the field conservative?
   **A:** When \(\vec F\) isn't smooth somewhere inside the region a loop surrounds
   **Why:** Stokes needs continuous derivatives on the whole surface.

294. **Q:** \(\vec F = \dfrac{(-y, x, 0)}{x^2+y^2}\): curl, and \(\oint\) around the \(z\)-axis?
   **A:** Curl 0 (off the axis), but \(\oint = 2\pi\)
   **Why:** The field blows up on the \(z\)-axis, so Stokes doesn't apply there.

295. **Q:** Gauss's (divergence) theorem (משפט גאוס)?
   **A:** \(\displaystyle\oint_S\vec F\cdot\hat n\,dS = \iiint_V\vec\nabla\cdot\vec F\,dV\)
   **Why:** \(S\) is the closed surface of \(V\); \(\hat n\) points outward.

296. **Q:** Gauss's theorem: intuitive meaning?
   **A:** Sources inside a volume produce the flux that leaves it

297. **Q:** Gravity field and mass density: the divergence equation?
   **A:** \(\vec\nabla\cdot\vec g = -4\pi G\rho\)
   **Why:** The minus: gravity points toward the mass, not away.

298. **Q:** Gauss's theorem for a point mass \(M\): \(\vec g = \;?\)
   **A:** \(\vec g = -\dfrac{GM}{r^2}\hat r\)
   **Why:** Sphere of radius \(r\): \(4\pi r^2g(r) = -4\pi GM\).

299. **Q:** Maxwell: which equation says there are no magnetic charges?
   **A:** \(\vec\nabla\cdot\vec B = 0\)
   **Why:** No sources of \(\vec B\).

## L11 Rotations and tensors

300. **Q:** Matrix element \(M_{ij}\)?
   **A:** Row \(i\), column \(j\)

301. **Q:** Transpose (שיחלוף)?
   **A:** \((M^T)_{ij} = M_{ji}\)
   **Why:** Rows become columns.

302. **Q:** Matrix product in index notation?
   **A:** \(C_{ik} = A_{ij}B_{jk}\)
   **Why:** An \(m\times n\) times an \(n\times\ell\) gives \(m\times\ell\).

303. **Q:** Is \(AB = BA\) for matrices?
   **A:** Not in general
   **Why:** Example: rotating about \(x\) and then about \(y\) is not the same as \(y\) and then \(x\).

304. **Q:** \((AB)^T = \;?\)
   **A:** \(B^TA^T\)
   **Why:** The order reverses.

305. **Q:** Identity matrix in index notation?
   **A:** \(\delta_{ij}\)
   **Why:** \(\delta_{ij}v_j = v_i\): it leaves every vector unchanged.

306. **Q:** When does \(M^{-1}\) exist?
   **A:** If and only if \(\det M \ne 0\)
   **Why:** The formula for the inverse divides by \(\det M\).

307. **Q:** \(2\times2\) determinant?
   **A:** \(M_{11}M_{22} - M_{12}M_{21}\)
   **Why:** The product of the main diagonal minus the product of the other diagonal.

308. **Q:** Inverse of a \(2\times2\) matrix?
   **A:** \(\dfrac{1}{\det M}\begin{pmatrix}M_{22} & -M_{12}\\ -M_{21} & M_{11}\end{pmatrix}\)
   **Why:** Swap the diagonal, negate the off-diagonal, divide by det.

309. **Q:** General inverse (cofactors)?
   **A:** \((M^{-1})_{ij} = \dfrac{(-1)^{i+j}\det\tilde M_{ji}}{\det M}\)
   **Why:** \(\tilde M_{ji}\): delete row \(j\) and column \(i\). Note the swapped indices.

310. **Q:** Orthogonal matrix (אורתוגונלית)?
   **A:** \(M^T = M^{-1}\)
   **Why:** Equivalently \(M^TM = I\): its columns are orthonormal vectors.

311. **Q:** Dot product written with matrices?
   **A:** \(\vec u\cdot\vec v = \vec u^{\,T}\vec v\)
   **Why:** A row vector times a column vector.

312. **Q:** Matrix times vector in index notation?
   **A:** \(w_i = M_{ij}v_j\)
   **Why:** The repeated \(j\) is summed; the free index \(i\) labels the component of the result.

313. **Q:** Active vs passive rotation?
   **A:** Active: rotate the contents of space. Passive: rotate the axes.
   **Why:** A passive rotation by \(\theta\) changes the components like an active rotation by \(-\theta\).

314. **Q:** 2D rotation matrix \(R(\theta)\) (active, counterclockwise)?
   **A:** \(\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}\)
   **Why:** From \(v_x' = v\cos(\alpha + \theta)\), \(v_y' = v\sin(\alpha + \theta)\).

315. **Q:** Clockwise rotation by \(\theta\) in terms of \(R(\theta)\)?
   **A:** \(R(-\theta) = R^T(\theta)\)
   **Why:** \(\cos\) is even and \(\sin\) is odd, so \(\theta \to -\theta\) just swaps the two off-diagonal entries.

316. **Q:** Rotation matrices: \(R^T = \;?\)
   **A:** \(R^{-1}\) (they're orthogonal)
   **Why:** Undoing a rotation by \(\theta\) is a rotation by \(-\theta\), and that is \(R^T\).

317. **Q:** Why don't rotations change dot products and lengths?
   **A:** \(\vec u'\cdot\vec v' = \vec u^{\,T}R^TR\,\vec v = \vec u\cdot\vec v\)
   **Why:** Because \(R^TR = I\).

318. **Q:** Do 2D rotations commute?
   **A:** Yes: \(R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)\)
   **Why:** Angles about the same axis simply add, in either order.

319. **Q:** Passive rotation of the axes by \(\theta\): new components of a fixed vector?
   **A:** \(\vec v' = R^T(\theta)\,\vec v\)
   **Why:** Same as actively rotating the vector by \(-\theta\).

320. **Q:** 3D rotation about \(\hat z\), \(R_z(\theta)\)?
   **A:** \(\begin{pmatrix}\cos\theta & -\sin\theta & 0\\ \sin\theta & \cos\theta & 0\\ 0 & 0 & 1\end{pmatrix}\)
   **Why:** Positive \(\theta\): right-hand rule about the axis.

321. **Q:** 3D rotation about \(\hat x\), \(R_x(\theta)\)?
   **A:** \(\begin{pmatrix}1 & 0 & 0\\ 0 & \cos\theta & -\sin\theta\\ 0 & \sin\theta & \cos\theta\end{pmatrix}\)
   **Why:** Cyclic: \(x\to y\to z\) becomes \(y\to z\to x\).

322. **Q:** 3D rotation about \(\hat y\), \(R_y(\theta)\)?
   **A:** \(\begin{pmatrix}\cos\theta & 0 & \sin\theta\\ 0 & 1 & 0\\ -\sin\theta & 0 & \cos\theta\end{pmatrix}\)
   **Why:** The minus is in the bottom-left: it rotates \(\hat z\) toward \(\hat x\).

323. **Q:** Do 3D rotations about different axes commute?
   **A:** Not in general; they do to first order for small angles
   **Why:** Try it with a book: \(90^\circ\) about \(x\) and then \(z\) ends differently from \(z\) and then \(x\).

324. **Q:** Scalar, defined by rotations?
   **A:** Unchanged under rotation of the axes: \(s' = s\)
   **Why:** Examples: the length of a vector, a dot product.

325. **Q:** Vector, defined by rotations?
   **A:** Components transform as \(v_i' = R^T_{ij}v_j\)
   **Why:** \(R\) is the rotation of the axes (a passive rotation), as in the notes.

326. **Q:** Rank-2 tensor, defined by rotations?
   **A:** \(T_{ij}' = R^T_{i\ell}R^T_{jm}T_{\ell m}\), i.e. \(T' = R^TTR\)
   **Why:** Each index transforms like a vector index.

327. **Q:** Tensor product (מכפלה טנזורית) \(\vec v\otimes\vec w\)?
   **A:** The rank-2 tensor \(T_{ij} = v_iw_j\)
   **Why:** As a matrix: \(\vec v\,\vec w^{\,T}\).

328. **Q:** Rank of a product of tensors?
   **A:** The number of free indices left over
   **Why:** Example: \(I_{ij}\omega_j\) has one free index, so it's a vector.

329. **Q:** Inertia tensor (טנזור האינרציה)?
   **A:** \(I_{ij} = \displaystyle\iiint\left(\delta_{ij}x_kx_k - x_ix_j\right)\rho\,dV\)
   **Why:** Positions measured from the center of mass or the fixed point.

330. **Q:** Angular momentum and kinetic energy from the inertia tensor?
   **A:** \(L_i = I_{ij}\omega_j,\quad E_K = \tfrac12 I_{ij}\omega_i\omega_j\)

331. **Q:** Are \(\vec L\) and \(\vec\omega\) always parallel?
   **A:** No, only for rotation about a principal axis
   **Why:** \(L_i = I_{ij}\omega_j\) is a matrix acting on \(\vec\omega\); the direction is kept only for an eigenvector.

332. **Q:** Principal axes of a rigid body?
   **A:** The eigenvector directions of the symmetric matrix \(I_{ij}\); the eigenvalues are the principal moments

333. **Q:** Invariant tensor (טנזור אינווריאנטי)?
   **A:** Its components are the same in every rotated set of axes

334. **Q:** Are there invariant (nonzero) vectors?
   **A:** No
   **Why:** Any nonzero vector's components change under some rotation. So physics laws have no "vector constants".

335. **Q:** Invariant rank-2 tensors in 2D?
   **A:** \(a\,\delta_{ij} + b\,\epsilon_{ij}\)
   **Why:** With \(\epsilon_{12} = 1\), \(\epsilon_{21} = -1\).

336. **Q:** Invariant tensors in 3D of rank 2 and rank 3?
   **A:** \(\delta_{ij}\) and \(\epsilon_{ijk}\) (times constants)
   **Why:** Higher ranks only as products of these.

337. **Q:** Why is \(\vec A\times\vec B\) a vector?
   **A:** \(\epsilon_{ijk}\) is an invariant rank-3 tensor, so \(\epsilon_{ijk}A_jB_k\) has one free index
