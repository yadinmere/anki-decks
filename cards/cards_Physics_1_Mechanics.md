# Physics 1 (Mechanics), English: all cards (text copy)

509 cards. Read-only copy of `decks/Physics_1_Mechanics.apkg`, made by `src/tools/export_cards.py`. Edit the source in `src/`, never this file. Math is in LaTeX; " / " marks a line break on the card.

## 00 How to solve problems (course sheet)

1. **Q:** The 5 steps for solving a physics exercise (course sheet)?
   **A:** 1 Picture → 2 Data → 3 Equations → 4 Solve → 5 Check
   **Why:** The sheet says the goal is practicing physics principles and math, not the final number.

2. **Q:** Step 1 (mental picture): what does it include?
   **A:** What's described, which laws apply, a sketch of bodies and forces, a rough guess of the answer
   **Why:** The rough guess is what lets you catch a wrong final answer in step 5.

3. **Q:** Step 2 (data): besides what's given and what's unknown, what else do you look for?
   **A:** Data that isn't stated outright but follows from the description
   **Why:** Example: "starts from rest" means \(v_0 = 0\); "ideal pulley" means the same \(T\) on both sides.

4. **Q:** Step 3 (equations): two things to verify after writing them?
   **A:** Number of equations = number of unknowns, and the units match
   **Why:** Also: pick coordinates that make the equations as simple as possible. Simpler equations, fewer mistakes.

5. **Q:** Step 4 (solve): what if you get more than one solution?
   **A:** Pick the one that fits the conditions of the problem
   **Why:** Example: a quadratic for time can give a negative root; it's thrown away.

6. **Q:** Step 5 (check): the four checks?
   **A:** Units, makes sense, limiting cases, matches your step-1 estimate
   **Why:** If it doesn't match the estimate, find out why.

## 01 Kinematics basics

7. **Q:** Position vector \(\vec r\)?
   **A:** The vector from the origin to the body: \(\vec r = x\hat\imath + y\hat\jmath + z\hat k\)
   **Why:** It depends on where you put the origin.

8. **Q:** Displacement \(\Delta\vec r\)?
   **A:** \(\Delta\vec r = \vec r_f - \vec r_i\)
   **Why:** The vector from the start point to the end point.

9. **Q:** Does displacement depend on where you put the origin?
   **A:** No
   **Why:** Shift the origin by \(\vec R\): \((\vec r_f-\vec R)-(\vec r_i-\vec R) = \vec r_f-\vec r_i\). The \(\vec R\) cancels.

10. **Q:** Distance (path length) vs displacement?
   **A:** Distance: total length of the path (scalar, ≥ 0). Displacement: vector from start to end.
   **Why:** Walk one full lap of a track: the distance is the length of the track, the displacement is zero.

11. **Q:** Which is bigger: the distance traveled or \(|\Delta\vec r|\)?
   **A:** Distance ≥ \(|\Delta\vec r|\)
   **Why:** A straight line is the shortest path between two points. Equal only for straight-line motion without turning back.

12. **Q:** Velocity (definition)?
   **A:** \(\vec v = \dfrac{d\vec r}{dt} = \dot{\vec r}\)
   **Why:** The rate of change of the position. It always points along the tangent to the path.

13. **Q:** Acceleration (definition)?
   **A:** \(\vec a = \dfrac{d\vec v}{dt} = \ddot{\vec r}\)
   **Why:** The rate of change of the velocity. It is nonzero when the speed or the direction changes.

14. **Q:** Speed vs velocity?
   **A:** Speed \(= |\vec v|\), a scalar ≥ 0. Velocity is a vector.
   **Why:** In uniform circular motion the speed is constant, but the velocity keeps changing direction.

15. **Q:** \(\vec v(t)\) from \(\vec a(t)\)?
   **A:** \(\vec v(t) = \vec v_0 + \displaystyle\int_0^t \vec a(t')\,dt'\)
   **Why:** It undoes \(\vec a = d\vec v/dt\). \(\vec v_0\) is the velocity at \(t = 0\).

16. **Q:** \(\vec r(t)\) from \(\vec v(t)\)?
   **A:** \(\vec r(t) = \vec r_0 + \displaystyle\int_0^t \vec v(t')\,dt'\)
   **Why:** It undoes \(\vec v = d\vec r/dt\). \(\vec r_0\) is the position at \(t = 0\).

17. **Q:** Going from \(\vec a(t)\) to \(\vec r(t)\): how many initial conditions are needed?
   **A:** Two: position and velocity at some time
   **Why:** Each of the two integrations adds an unknown constant.

18. **Q:** Distance traveled (path length) from the velocity?
   **A:** \(s = \displaystyle\int_{t_1}^{t_2} |\vec v|\,dt\)
   **Why:** In a tiny time \(dt\) the body covers \(ds = |\vec v|\,dt\). Add up all the pieces.

19. **Q:** Average velocity?
   **A:** \(\vec v_{\text{avg}} = \dfrac{\Delta\vec r}{\Delta t}\)
   **Why:** It uses the displacement, not the distance.

20. **Q:** In 1D, the velocity is the slope of which graph?
   **A:** \(x(t)\)
   **Why:** Because \(v = dx/dt\).

21. **Q:** In 1D, what does the area under \(v(t)\) give?
   **A:** The displacement \(\Delta x\)
   **Why:** Because \(\Delta x = \int_{t_1}^{t_2} v\,dt\) between two times. (Area below the axis counts as negative.)

22. **Q:** In 1D, the acceleration is the slope of which graph?
   **A:** \(v(t)\)
   **Why:** Because \(a = dv/dt\).

23. **Q:** Average acceleration?
   **A:** \(\vec a_{\text{avg}} = \dfrac{\Delta\vec v}{\Delta t}\)
   **Why:** Same idea as average velocity, one derivative up.

24. **Q:** A body's velocity is zero at some instant. Is its acceleration zero then?
   **A:** Not necessarily
   **Why:** A ball at the top of its flight has \(v = 0\) but \(a = g\) downward. Acceleration is the rate of change of \(v\), not \(v\) itself.

25. **Q:** When is a body speeding up, in terms of \(\vec a\) and \(\vec v\)?
   **A:** When \(\vec a\cdot\vec v \gt 0\): the acceleration has a component along the velocity
   **Why:** \(\frac{d}{dt}|\vec v|^2 = 2\,\vec a\cdot\vec v\). A negative \(a\) alone doesn't mean slowing down.

26. **Q:** Do physical results depend on your choice of origin and axes?
   **A:** No: the components change, but the physics doesn't
   **Why:** So choose axes that make the components simple, for example one axis along the acceleration.

## 02 Constant acceleration and projectiles

27. **Q:** Constant \(\vec a\): \(\vec v(t)\)?
   **A:** \(\vec v = \vec v_0 + \vec a\,t\)
   **Why:** Integrate the constant \(\vec a\) once: the velocity changes by the same amount every second.

28. **Q:** Constant \(\vec a\): \(\vec r(t)\)?
   **A:** \(\vec r = \vec r_0 + \vec v_0 t + \tfrac12\vec a t^2\)
   **Why:** Integrate \(\vec v = \vec v_0 + \vec a\,t\) once more. The \(\tfrac12\) comes from \(\int t\,dt\).

29. **Q:** Constant \(a\), 1D, without time: \(v^2 = \;?\)
   **A:** \(v^2 = v_0^2 + 2a\,(x - x_0)\)
   **Why:** Eliminate \(t\) between \(v(t)\) and \(x(t)\).

30. **Q:** Constant \(a\): displacement using the start and end velocities?
   **A:** \(\Delta x = \dfrac{v_0 + v}{2}\,t\)
   **Why:** Only for constant \(a\): then \(v\) changes linearly, so its average is the midpoint.

31. **Q:** Why can a 2D projectile be solved as two separate 1D problems?
   **A:** Each component of \(\vec a\) only changes the same component of \(\vec v\)
   **Why:** A vector equation holds separately for each axis.

32. **Q:** Projectile without air resistance (\(y\) up): \(a_x\) and \(a_y\)?
   **A:** \(a_x = 0,\quad a_y = -g\)
   **Why:** Gravity is the only force, and it is vertical.

33. **Q:** Launched at speed \(v_0\), angle \(\theta\) above the horizontal: \(v_{0x}\) and \(v_{0y}\)?
   **A:** \(v_{0x} = v_0\cos\theta\) / \(v_{0y} = v_0\sin\theta\)
   **Why:** \(\theta\) is measured from the horizontal, so the horizontal side is adjacent to it: cos.

34. **Q:** Projectile at the top of its path: which velocity component is zero?
   **A:** \(v_y = 0\) (\(v_x\) is not zero)
   **Why:** Nothing pushes horizontally, so \(v_x\) stays \(v_{0x}\) for the whole flight.

35. **Q:** Projectile (no air): how do you find the time to reach the top?
   **A:** Set \(v_y = v_{0y} - gt = 0\) and solve for \(t\)
   **Why:** At the top it stops rising for an instant, so only \(v_y\) is zero.

36. **Q:** Projectile (no air): how do you find the max height?
   **A:** Put the time to the top into \(y(t)\)
   **Why:** Or use \(v_y^2 = v_{0y}^2 - 2g\,\Delta y\) with \(v_y = 0\): no time needed.

37. **Q:** Projectile (no air): how do you find the time of flight?
   **A:** Set \(y(t)\) equal to the landing height and solve for \(t\)
   **Why:** Keep the root that makes sense (\(t \gt 0\), after launch). On level ground it's twice the time to the top.

38. **Q:** Projectile (no air): how do you find where it lands?
   **A:** Get the flight time from \(y(t)\), then put it into \(x(t)\)
   **Why:** \(x\) and \(y\) share the same \(t\): \(y\) tells you WHEN it lands, \(x\) tells you WHERE.

39. **Q:** Why is \(45^\circ\) the best launch angle on level ground (no air)?
   **A:** The distance is proportional to \(\sin\theta\cos\theta = \tfrac12\sin 2\theta\), largest at \(45^\circ\)
   **Why:** A steeper launch gives more flight time but less horizontal speed; \(45^\circ\) balances the two.

40. **Q:** Projectile landing higher or lower than it started: what changes in the method?
   **A:** Only the landing condition: set \(y(t)\) equal to the new height
   **Why:** There's no shortcut formula for this case, so always working from \(x(t)\) and \(y(t)\) is the safe habit.

41. **Q:** Shape of a projectile's path (no air)?
   **A:** A parabola (a vertical line if \(v_{0x} = 0\))
   **Why:** \(x\) is linear in \(t\) and \(y\) is quadratic in \(t\), so \(y\) is quadratic in \(x\).

42. **Q:** Two bodies moving under gravity only (no air): how does their relative velocity change?
   **A:** It stays constant
   **Why:** Both have the same acceleration \(\vec g\), so \(\frac{d}{dt}(\vec v_1 - \vec v_2) = 0\).

43. **Q:** Linear drag \(a = -g - kv\) (\(y\) up): terminal velocity?
   **A:** \(v_t = -\dfrac{g}{k}\)
   **Why:** Terminal velocity means \(a = 0\). Negative because the body moves down.

44. **Q:** Linear drag, released from rest: how does \(v\) approach the terminal velocity?
   **A:** Exponentially, with time constant \(1/k\)
   **Why:** The gap \(v - v_t\) shrinks like \(e^{-kt}\): it never quite reaches \(v_t\).

45. **Q:** Units of \(k\) in \(a = -g - kv\)?
   **A:** \(\mathrm{s^{-1}}\)
   **Why:** \(kv\) must be an acceleration.

46. **Q:** When may you use \(v = v_0 + at\) and \(x = x_0 + v_0t + \frac12at^2\)?
   **A:** Only when the acceleration is constant
   **Why:** They come from integrating a constant \(a\). If \(a\) depends on \(t\), \(v\) or \(x\), integrate or solve the differential equation.

47. **Q:** The acceleration is given as a function of velocity, \(a(v)\): how do you find \(v(t)\)?
   **A:** Separate variables: \(\dfrac{dv}{a(v)} = dt\), then integrate both sides
   **Why:** \(a = dv/dt\) is a differential equation for \(v\). Example: linear drag.

48. **Q:** The acceleration is given as a function of position, \(a(x)\): how do you find \(v(x)\)?
   **A:** Use \(a = v\,\dfrac{dv}{dx}\), so \(v\,dv = a(x)\,dx\)
   **Why:** Chain rule: \(\frac{dv}{dt} = \frac{dv}{dx}\frac{dx}{dt}\). Then integrate both sides between two positions.

## 03 Polar coordinates

49. **Q:** \(x, y\) from polar \(r, \theta\)?
   **A:** \(x = r\cos\theta,\quad y = r\sin\theta\)
   **Why:** A right triangle with hypotenuse \(r\): \(x\) is the side next to \(\theta\), \(y\) is the side opposite it.

50. **Q:** \(r\) from \(x, y\)?
   **A:** \(r = \sqrt{x^2 + y^2}\)
   **Why:** Pythagoras on the triangle with sides \(x\), \(y\) and hypotenuse \(r\).

51. **Q:** \(\theta\) from \(x, y\)?
   **A:** \(\tan\theta = y/x\), then pick the quadrant from the signs of \(x, y\)
   **Why:** \(\arctan(y/x)\) alone only gives angles between \(-\frac{\pi}{2}\) and \(\frac{\pi}{2}\); it can't tell \((x,y)\) from \((-x,-y)\).

52. **Q:** \(\hat r\) in Cartesian components?
   **A:** \(\hat r = \cos\theta\,\hat\imath + \sin\theta\,\hat\jmath\)
   **Why:** A unit vector pointing from the origin toward the body.

53. **Q:** \(\hat\theta\) in Cartesian components?
   **A:** \(\hat\theta = -\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath\)
   **Why:** \(\hat r\) rotated by \(+90^\circ\) (direction of increasing \(\theta\)).

54. **Q:** \(\hat\imath\) in terms of \(\hat r, \hat\theta\)?
   **A:** \(\hat\imath = \cos\theta\,\hat r - \sin\theta\,\hat\theta\)
   **Why:** Check: put in the Cartesian forms of \(\hat r, \hat\theta\). The \(\hat\jmath\) parts cancel and \(\cos^2\theta + \sin^2\theta = 1\).

55. **Q:** \(\hat\jmath\) in terms of \(\hat r, \hat\theta\)?
   **A:** \(\hat\jmath = \sin\theta\,\hat r + \cos\theta\,\hat\theta\)
   **Why:** Same check: the \(\hat\imath\) parts cancel, and the \(\hat\jmath\) parts add up to 1.

56. **Q:** Why do \(\hat r, \hat\theta\) change with time while \(\hat\imath, \hat\jmath\) don't?
   **A:** Their directions depend on \(\theta\), which changes as the body moves
   **Why:** \(\hat\imath, \hat\jmath\) are fixed in space, so their time derivatives are zero.

57. **Q:** \(\dfrac{d\hat r}{dt} = \;?\)
   **A:** \(\dot\theta\,\hat\theta\)
   **Why:** Chain rule on \(\hat r = \cos\theta\,\hat\imath + \sin\theta\,\hat\jmath\): you get \(\dot\theta\,(-\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath)\).

58. **Q:** \(\dfrac{d\hat\theta}{dt} = \;?\)
   **A:** \(-\dot\theta\,\hat r\)
   **Why:** Chain rule on \(\hat\theta = -\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath\): you get \(-\dot\theta\,(\cos\theta\,\hat\imath + \sin\theta\,\hat\jmath)\).

59. **Q:** Derivative of a vector whose length stays constant: direction?
   **A:** Perpendicular to the vector
   **Why:** \(\frac{d}{dt}(\vec A\cdot\vec A) = 2\vec A\cdot\frac{d\vec A}{dt} = 0\), since \(|\vec A|^2\) is constant.

60. **Q:** Time derivative of \(\vec A = A\hat A\): the two parts?
   **A:** \(\dfrac{dA}{dt}\hat A + A\dfrac{d\hat A}{dt}\)
   **Why:** First part: change in length. Second part: change in direction (rotation).

61. **Q:** Position vector in polar coordinates?
   **A:** \(\vec r = r\,\hat r\) (no \(\hat\theta\) term)
   **Why:** \(\hat r\) already points at the body.

62. **Q:** Velocity in polar coordinates?
   **A:** \(\vec v = \dot r\,\hat r + r\dot\theta\,\hat\theta\)
   **Why:** Differentiate \(r\hat r\) and use \(\dot{\hat r} = \dot\theta\hat\theta\).

63. **Q:** Radial component of acceleration, \(a_r\)?
   **A:** \(a_r = \ddot r - r\dot\theta^2\)
   **Why:** \(\ddot r\): the radial speed changing. \(-r\dot\theta^2\): the inward (centripetal) part that comes from going around.

64. **Q:** Tangential component of acceleration, \(a_\theta\)?
   **A:** \(a_\theta = r\ddot\theta + 2\dot r\dot\theta\)
   **Why:** \(r\ddot\theta\): the rotation speeding up. \(2\dot r\dot\theta\): the Coriolis term.

65. **Q:** Acceleration vector in polar coordinates?
   **A:** \(\vec a = (\ddot r - r\dot\theta^2)\,\hat r\) / \(+\ (r\ddot\theta + 2\dot r\dot\theta)\,\hat\theta\)
   **Why:** Differentiate \(\vec v = \dot r\hat r + r\dot\theta\hat\theta\), using \(\dot{\hat r} = \dot\theta\hat\theta\) and \(\dot{\hat\theta} = -\dot\theta\hat r\). Each component goes with its own unit vector.

66. **Q:** The \(-r\dot\theta^2\) term in \(a_r\) is called?
   **A:** The centripetal acceleration (points inward)
   **Why:** It is negative, so it points toward the origin. (Centrifugal would point outward; that's a different idea.)

67. **Q:** The \(2\dot r\dot\theta\) term in \(a_\theta\) is called?
   **A:** The Coriolis term
   **Why:** It appears when \(r\) and \(\theta\) change at the same time.

68. **Q:** Constant \(\dot r\) and constant \(\dot\theta\): is the acceleration zero?
   **A:** No: \(a_r = -r\dot\theta^2,\ a_\theta = 2\dot r\dot\theta\)
   **Why:** Constant rates in polar coordinates are not constant velocity, because \(\hat r, \hat\theta\) rotate.

69. **Q:** Angular velocity \(\omega\) and frequency \(f\)?
   **A:** \(\omega = 2\pi f\)
   **Why:** One full turn is \(2\pi\) radians.

70. **Q:** Are radians a unit with dimensions?
   **A:** No, radians are dimensionless
   **Why:** An angle in radians is arc length ÷ radius, a ratio of two lengths.

## 04 Relative velocity

71. **Q:** Body's velocity relative to the observer, via a moving system?
   **A:** \(\vec v_{b\text{-}o} = \vec v_{b\text{-}s} + \vec v_{s\text{-}o}\)
   **Why:** Positions add (\(\vec r_{b\text{-}o} = \vec r_{b\text{-}s} + \vec r_{s\text{-}o}\)); differentiate.

72. **Q:** Velocity of B as seen by A?
   **A:** \(\vec v_{B/A} = \vec v_B - \vec v_A\)
   **Why:** Same rule: \(\vec v_B = \vec v_{B/A} + \vec v_A\).

73. **Q:** Do two frames moving at constant velocity relative to each other measure the same acceleration?
   **A:** Yes
   **Why:** They differ by a constant velocity, and its derivative is 0.

74. **Q:** Crossing a river: which part of the velocity sets the crossing time?
   **A:** The component perpendicular to the banks
   **Why:** A current along the banks only shifts where you land, not how long it takes.

75. **Q:** Position in frame S, from the position \(\vec r\,'\) in a frame S′ whose origin is at \(\vec R\)?
   **A:** \(\vec r = \vec R + \vec r\,'\)
   **Why:** Vector addition (the triangle rule). Differentiating it gives the relative-velocity rule.

76. **Q:** \(\vec v_{AB}\) in terms of \(\vec v_{BA}\)?
   **A:** \(\vec v_{AB} = -\vec v_{BA}\)
   **Why:** \(\vec v_{AB}\) is the velocity of A as seen by B. If B sees A moving east, A sees B moving west at the same speed.

77. **Q:** Two moving bodies: a trick that often simplifies the problem?
   **A:** Work in the frame where one of the bodies is at rest
   **Why:** Then only one body moves, with the relative velocity. Valid as is when that frame is inertial.

## 05 Newton's laws

78. **Q:** Newton's 1st law?
   **A:** In an inertial frame, a body with zero net force keeps a constant velocity (or stays at rest)
   **Why:** In symbols: \(\sum\vec F = 0 \iff \vec a = 0\). It is what defines an inertial frame.

79. **Q:** Newton's 2nd law?
   **A:** \(\sum\vec F = m\vec a\) (body of constant mass)
   **Why:** It holds in an inertial frame. \(\sum\vec F\) is the net force on that one body.

80. **Q:** Newton's 3rd law?
   **A:** \(\vec F_{ab} = -\vec F_{ba}\): equal size, opposite direction, acting on different bodies
   **Why:** One is the force of \(b\) on \(a\), the other of \(a\) on \(b\). Both are the same type of force (e.g. both gravity).

81. **Q:** Inertial frame (מערכת ייחוס אינרציאלית)?
   **A:** A frame where Newton's 1st law holds: a body with no net force moves at constant velocity
   **Why:** The ground is (nearly) one. A frame moving at constant velocity relative to an inertial frame is inertial too.

82. **Q:** Why don't a 3rd-law pair of forces cancel each other?
   **A:** They act on different bodies
   **Why:** Only forces on the same body add up in that body's \(\sum\vec F\).

83. **Q:** Is the normal force the 3rd-law partner of a body's weight?
   **A:** No
   **Why:** Weight's partner is the body pulling the Earth up. The normal force's partner is the body pushing on the surface.

84. **Q:** Constant velocity means there are no forces?
   **A:** No: it means the net force is zero
   **Why:** Example: a car at a steady speed. The engine's push and the drag cancel.

85. **Q:** Newton's 2nd law is a vector equation, so in practice?
   **A:** Write it separately for each axis
   **Why:** Example: on a slope, one equation along the slope and one perpendicular to it.

86. **Q:** Which forces go in a body's free-body diagram?
   **A:** Only forces acting ON that body
   **Why:** \(\sum\vec F = m\vec a\) is about one body. Forces it exerts on other bodies belong in their diagrams.

87. **Q:** \(1\ \mathrm{N} = \;?\)
   **A:** \(1\ \mathrm{kg\cdot m/s^2}\)
   **Why:** From \(F = ma\): mass times acceleration.

88. **Q:** Weight (gravitational force near Earth)?
   **A:** \(\vec F_g = m\vec g\): size \(mg\), pointing down

89. **Q:** Mass vs weight?
   **A:** Mass (kg) is a property of the body. Weight \(mg\) (N) is a force.
   **Why:** On the Moon the mass is the same, but the weight is smaller because \(g\) is smaller there.

90. **Q:** What does a bathroom scale actually measure?
   **A:** The normal force \(N\) (it shows \(N/g\) as "mass")
   **Why:** The scale only feels how hard you press on it, and by Newton's 3rd law that equals \(N\).

91. **Q:** Elevator accelerating UP at \(a\): normal force on a person?
   **A:** \(N = m(g + a)\)
   **Why:** \(N - mg = ma\). The person feels heavier.

92. **Q:** Elevator accelerating DOWN at \(a\): normal force?
   **A:** \(N = m(g - a)\)
   **Why:** \(mg - N = ma\). The person feels lighter.

93. **Q:** Elevator moving at constant velocity (up or down): normal force?
   **A:** \(N = mg\)
   **Why:** \(a = 0\), so the forces balance. Velocity doesn't matter, only acceleration.

94. **Q:** Elevator in free fall: what does the scale read?
   **A:** 0 (weightless)
   **Why:** \(a = g\) downward gives \(N = m(g - g) = 0\).

95. **Q:** Which of \(x, v, a\) can change suddenly (jump)?
   **A:** Only \(a\)
   **Why:** Forces can switch on instantly. \(v\) and \(x\) are integrals of \(a\), so they change continuously.

96. **Q:** A pendulum hangs in a vehicle accelerating forward. Which way does it tilt, and why?
   **A:** Backward, so the rope can pull the bob forward
   **Why:** In the ground frame the bob accelerates with the vehicle. Only the rope's horizontal component can supply that \(ma\).

97. **Q:** Elevator and passenger accelerate together: quickest way to find the cable tension?
   **A:** Treat them as one body of mass \(M + m\)
   **Why:** The normal force between them is internal and drops out.

98. **Q:** General recipe for a Newton's-laws problem?
   **A:** Per body: free-body diagram, axes, \(\sum F = ma\) on each axis; then add the constraints and count unknowns
   **Why:** The constraints (ropes, surfaces) supply the missing equations.

99. **Q:** Net force on a massless object (ideal rope, ideal pulley, a junction)?
   **A:** Zero, whatever its acceleration
   **Why:** \(\sum\vec F = m\vec a\) with \(m = 0\). That's why the tension is the same along a massless rope.

100. **Q:** Two blocks pushed together: how do you find the contact force between them?
   **A:** Treat both as one body to get \(a\), then apply Newton's 2nd law to one block alone
   **Why:** The contact force is internal to the pair, so it only shows up when you isolate one block.

101. **Q:** Newton's 2nd law in polar coordinates (any motion in a plane)?
   **A:** \(F_r = m(\ddot r - r\dot\theta^2)\) / \(F_\theta = m(r\ddot\theta + 2\dot r\dot\theta)\)
   **Why:** \(F_r\), \(F_\theta\) are the net force's components along \(\hat r\), \(\hat\theta\). Each one is \(m\) times the matching polar component of \(\vec a\).

102. **Q:** Bead on a frictionless straight rod spinning at constant \(\omega\) in a horizontal plane: the two equations?
   **A:** Radial: \(\ddot r = \omega^2 r\) / Tangential: \(N = 2m\omega\dot r\)
   **Why:** The rod can only push perpendicular to itself (along \(\hat\theta\)), so \(F_r = 0\). Put \(\dot\theta = \omega\), \(\ddot\theta = 0\) into the polar equations.

## 06 Forces

103. **Q:** Normal force: direction?
   **A:** Perpendicular to the surface, pushing away from it
   **Why:** It is the perpendicular part of the contact force. The parallel part is friction.

104. **Q:** Normal force: size?
   **A:** Whatever keeps the body from going into the surface (not always \(mg\))
   **Why:** You find it from Newton's 2nd law on the perpendicular axis.

105. **Q:** Block on a slope of angle \(\alpha\) (no acceleration perpendicular to it): \(N\)?
   **A:** \(N = mg\cos\alpha\)
   **Why:** Perpendicular to the slope: \(N - mg\cos\alpha = 0\) (when no other force has a perpendicular part).

106. **Q:** Gravity's components on a slope of angle \(\alpha\)?
   **A:** Along the slope: \(mg\sin\alpha\). Perpendicular: \(mg\cos\alpha\).
   **Why:** Check \(\alpha = 0\) (flat): nothing along the slope, all \(mg\) into it.

107. **Q:** Acceleration down a frictionless slope?
   **A:** \(a = g\sin\alpha\)
   **Why:** Only \(mg\sin\alpha\) acts along the slope; divide by \(m\).

108. **Q:** Tension in a massless rope: same everywhere along it?
   **A:** Yes, if nothing with friction touches it
   **Why:** Any piece of the rope has zero mass, so the net force on it must be 0.

109. **Q:** Can a rope push?
   **A:** No, a rope can only pull (tension ≥ 0)
   **Why:** Pushed from its ends, a rope just goes slack. \(T = 0\) is the sign that it did.

110. **Q:** Hooke's law (spring force)?
   **A:** \(F = -k\,\Delta l\)
   **Why:** Valid for small deformations. The minus sign: the force opposes the deformation.

111. **Q:** In \(F = -k\Delta l\), what is \(\Delta l\)?
   **A:** The change in length from the spring's rest (natural) length
   **Why:** Not the spring's length itself.

112. **Q:** Units of the spring constant \(k\)?
   **A:** N/m
   **Why:** \(k = F/\Delta l\): force per length.

113. **Q:** Two springs in SERIES: \(k_{\text{eff}}\)?
   **A:** \(k_{\text{eff}} = \dfrac{k_1k_2}{k_1 + k_2}\)
   **Why:** Same force through both, so the stretches add: \(\frac{1}{k_{\text{eff}}} = \frac{1}{k_1} + \frac{1}{k_2}\).

114. **Q:** Two springs in PARALLEL: \(k_{\text{eff}}\)?
   **A:** \(k_{\text{eff}} = k_1 + k_2\)
   **Why:** Same stretch for both, so the forces add.

115. **Q:** Springs in series: is \(k_{\text{eff}}\) bigger or smaller than each \(k\)?
   **A:** Smaller than both
   **Why:** Two springs in a row stretch more for the same force: softer.

116. **Q:** Mass on a spring: angular frequency?
   **A:** \(\omega = \sqrt{k/m}\)
   **Why:** From \(m\ddot x = -kx\).

117. **Q:** Vertical spring with a hanging mass: equilibrium stretch?
   **A:** \(\Delta l = mg/k\)
   **Why:** At equilibrium \(k\Delta l = mg\).

118. **Q:** Does gravity change \(\omega\) of a vertical spring-mass?
   **A:** No, it only shifts the equilibrium point
   **Why:** Measured from the new equilibrium, the \(mg\) term cancels and \(m\ddot y = -ky\) is left.

119. **Q:** Period from angular frequency?
   **A:** \(T = \dfrac{2\pi}{\omega}\)
   **Why:** \(\omega\) is in rad/s and one cycle is \(2\pi\) rad.

120. **Q:** Static friction?
   **A:** \(f_s \le \mu_s N\)
   **Why:** It takes whatever value prevents sliding, up to a maximum.

121. **Q:** When does static friction equal \(\mu_s N\)?
   **A:** Only at the verge of slipping
   **Why:** Below that, it equals whatever is needed to prevent sliding; you find it from Newton's 2nd law.

122. **Q:** Kinetic friction?
   **A:** \(f_k = \mu_k N\)
   **Why:** For surfaces sliding on each other.

123. **Q:** Usually, which is bigger: \(\mu_s\) or \(\mu_k\)?
   **A:** \(\mu_s\) (typically \(\mu_k \lt  \mu_s\))
   **Why:** It's harder to start sliding than to keep sliding.

124. **Q:** Direction of friction?
   **A:** Opposite to the relative motion (or the tendency to move) between the surfaces

125. **Q:** Block resting on a slope (no other forces): static friction?
   **A:** \(f_s = mg\sin\alpha\), up the slope
   **Why:** It must cancel the gravity component along the slope.

126. **Q:** Steepest slope a block can rest on without sliding?
   **A:** \(\tan\alpha_{\max} = \mu_s\)
   **Why:** At the limit \(mg\sin\alpha = \mu_s mg\cos\alpha\).

127. **Q:** Block sliding DOWN a slope with kinetic friction: the two equations?
   **A:** Along: \(mg\sin\alpha - \mu_k N = ma\). Perpendicular: \(N = mg\cos\alpha\)
   **Why:** Friction points up the slope because the block moves down. Solve the second one for \(N\) first.

128. **Q:** Linear drag (viscous) force?
   **A:** \(\vec f = -\beta\vec v\)
   **Why:** Opposes the velocity and grows with speed.

129. **Q:** Terminal velocity: what condition defines it?
   **A:** Net force = 0, so \(a = 0\)
   **Why:** Drag has grown until it balances the other forces.

130. **Q:** Buoyancy force?
   **A:** \(F_B = \rho V g\), upward
   **Why:** \(\rho\) = density of the FLUID, \(V\) = submerged volume of the body.

131. **Q:** How do you decide whether a block will start to slide?
   **A:** Assume it doesn't, compute the static friction needed, and compare it with \(\mu_s N\)
   **Why:** If the needed friction is larger than \(\mu_s N\), it slides, and the friction becomes \(\mu_k N\).

132. **Q:** The direction of static friction is unknown: what do you do?
   **A:** Pick a direction; a negative result means it points the other way
   **Why:** Static friction adjusts itself, so its direction comes out of the equations.

133. **Q:** Rope wrapped around a fixed post (friction coefficient \(\mu\)) by a total angle \(\theta\), about to slip: ratio of the two tensions?
   **A:** \(\dfrac{T_{\text{big}}}{T_{\text{small}}} = e^{\mu\theta}\), \(\theta\) in radians
   **Why:** A short piece \(d\theta\) is pressed onto the post by \(N = T\,d\theta\), so friction lets the tension grow by \(dT = \mu T\,d\theta\). That's why a few turns of rope hold a ship.

134. **Q:** Uniform rope (mass \(M\), length \(L\)) hanging at rest from its top: tension at height \(y\) above the bottom end?
   **A:** \(T = Mg\,\dfrac{y}{L}\)
   **Why:** That point holds up the rope below it, of mass \(M\frac{y}{L}\). So a rope with mass does NOT have the same tension everywhere.

135. **Q:** Newton's law of gravitation: force on \(m_2\) from \(m_1\)?
   **A:** \(\vec F = -\dfrac{Gm_1m_2}{r^2}\,\hat r\), with \(\hat r\) pointing from \(m_1\) to \(m_2\)
   **Why:** The minus sign makes it attractive. \(G \approx 6.67\times10^{-11}\,\mathrm{N\,m^2/kg^2}\).

136. **Q:** Surface gravity \(g\) of a planet of mass \(M\) and radius \(R\)?
   **A:** \(g = \dfrac{GM}{R^2}\)
   **Why:** The weight \(mg\) is the gravitational force \(\frac{GMm}{R^2}\), so \(m\) cancels. Earth's numbers give about \(9.8\,\mathrm{m/s^2}\).

137. **Q:** Gravity of a uniform spherical shell (or uniform sphere) on a mass OUTSIDE it?
   **A:** As if all its mass were a point at the center
   **Why:** Newton's shell theorem. It also holds for a sphere whose density depends only on the distance from the center.

138. **Q:** Gravity of a uniform spherical shell on a mass INSIDE it?
   **A:** Zero, anywhere inside
   **Why:** The near part of the shell is closer but smaller; the far part is farther but bigger. The pulls cancel exactly.

139. **Q:** Inside a uniform solid sphere (mass \(M\), radius \(R\)), at distance \(r\) from the center: gravitational force on \(m\)?
   **A:** \(F = \dfrac{GMm}{R^3}\,r\), toward the center
   **Why:** Only the mass inside radius \(r\), \(M\frac{r^3}{R^3}\), pulls; the shells outside give zero. The force grows linearly with \(r\), like a spring.

140. **Q:** Gravity at a small height \(h\) above the surface (\(h \ll R\))?
   **A:** \(g(h) \approx g\left(1 - \dfrac{2h}{R}\right)\)
   **Why:** \(\frac{GM}{(R+h)^2} = \frac{g}{(1 + h/R)^2}\), and \((1+x)^{-2} \approx 1 - 2x\) for small \(x\).

141. **Q:** Quadratic drag \(f = Cv^2\) (fast motion through air): terminal speed when falling?
   **A:** \(v_t = \sqrt{\dfrac{mg}{C}}\)
   **Why:** At terminal speed the drag balances the weight: \(Cv_t^2 = mg\). Linear drag fits slow, small bodies; \(v^2\) drag fits most everyday objects in air.

## 07 Pulleys and constraints

142. **Q:** "Ideal pulley" means?
   **A:** Massless and frictionless
   **Why:** Then it only redirects the rope: the tension is the same on both sides.

143. **Q:** Ideal pulley: tension on its two sides?
   **A:** Equal
   **Why:** Rope massless and pulley ideal, so the pulley only changes the rope's direction.

144. **Q:** Massless movable pulley with a rope of tension \(T\) wrapped under it (both segments parallel): force needed to hold it?
   **A:** \(2T\)
   **Why:** Two rope segments pull on it; a massless body must have zero net force.

145. **Q:** In a pulley problem, you have fewer equations than unknowns. What's usually missing?
   **A:** The rope-length constraint
   **Why:** Rope length is constant; differentiate it twice to relate the accelerations.

146. **Q:** Inextensible rope: what does it give you?
   **A:** A relation between the accelerations of the bodies it connects
   **Why:** Its total length is fixed, so the displacements of the bodies are tied together.

147. **Q:** Atwood machine (\(m_1 \gt m_2\), ideal pulley): the two equations?
   **A:** \(m_1g - T = m_1a\) and \(T - m_2g = m_2a\)
   **Why:** Same \(T\) and same \(a\) for both (one rope). Add the equations and \(T\) cancels.

148. **Q:** Atwood machine: once you have \(a\), how do you get \(T\)?
   **A:** Put \(a\) back into either mass's equation
   **Why:** Both give the same \(T\), so using the other one is a free check.

149. **Q:** Atwood with \(m_1 \gt  m_2\): how does \(T\) compare to \(m_1g\) and \(m_2g\)?
   **A:** \(m_2 g \lt  T \lt  m_1 g\)
   **Why:** \(m_1\) accelerates down, so \(T \lt  m_1g\). \(m_2\) accelerates up, so \(T \gt  m_2g\).

150. **Q:** Block \(m_1\) on a frictionless table pulled by hanging \(m_2\): the two equations?
   **A:** Table block: \(T = m_1a\). Hanging block: \(m_2g - T = m_2a\)
   **Why:** Same \(T\) and \(a\) (one rope). On the table, \(N\) and \(m_1g\) cancel, so only \(T\) is left horizontally.

151. **Q:** Trick for one rope connecting several bodies?
   **A:** Choose each body's positive direction along the rope's motion, so all share the same \(a\)
   **Why:** Otherwise one body gets \(+a\) and another \(-a\), an easy place for a sign mistake.

152. **Q:** Movable pulley: how do you get the relation between the accelerations?
   **A:** Write the rope's length in terms of the positions, then differentiate twice
   **Why:** The length is constant, so its second derivative is zero. The signs come out automatically.

153. **Q:** Block on a frictionless wedge that can itself slide on a frictionless floor: which equation is easy to forget?
   **A:** The constraint: relative to the wedge, the block moves along the wedge's surface
   **Why:** \(\vec a_{\text{block}} = \vec A_{\text{wedge}} + \vec a_{\text{rel}}\), with \(\vec a_{\text{rel}}\) along the slope. The block's normal force pushes the wedge, so the wedge does not stay put.

## 08 Circular motion

154. **Q:** Uniform circular motion: acceleration size and direction?
   **A:** \(a = \dfrac{v^2}{r} = \omega^2 r\), toward the center
   **Why:** The speed is constant, but the direction of the velocity keeps turning toward the center.

155. **Q:** Speed on a circle from angular velocity?
   **A:** \(v = \omega r\)
   **Why:** Arc length is \(r\varphi\); differentiate.

156. **Q:** Circular motion (\(r\) constant): velocity vector with unit vectors?
   **A:** \(\vec v = r\dot\theta\,\hat\theta = r\omega\,\hat\theta\)
   **Why:** Set \(\dot r = 0\) in \(\vec v = \dot r\hat r + r\dot\theta\hat\theta\). The velocity has no \(\hat r\) part: it is always tangent to the circle.

157. **Q:** Circular motion (\(r\) constant): acceleration vector with unit vectors?
   **A:** \(\vec a = -r\dot\theta^2\,\hat r + r\ddot\theta\,\hat\theta\)
   **Why:** Set \(\dot r = \ddot r = 0\) in the general polar \(\vec a\). The \(\hat r\) part turns the velocity; the \(\hat\theta\) part changes the speed.

158. **Q:** Uniform circular motion: acceleration vector with unit vectors?
   **A:** \(\vec a = -\omega^2 r\,\hat r\)
   **Why:** Constant speed means \(\ddot\theta = 0\), so only the \(\hat r\) part is left. The minus sign is how "toward the center" shows up in the math.

159. **Q:** Uniform circular motion, origin at the center: \(\vec a\) in terms of the position \(\vec r\)?
   **A:** \(\vec a = -\omega^2\,\vec r\)
   **Why:** \(\vec r = r\hat r\), so \(-\omega^2 r\hat r = -\omega^2\vec r\). Each of \(x\) and \(y\) obeys \(\ddot x = -\omega^2 x\), like SHM.

160. **Q:** Counterclockwise circular motion: unit vector of \(\vec v\) in \(\hat\imath, \hat\jmath\)?
   **A:** \(\hat v = \hat\theta = -\sin\theta\,\hat\imath + \cos\theta\,\hat\jmath\)
   **Why:** The velocity is tangent to the circle, along \(\hat\theta\). Clockwise (\(\dot\theta \lt 0\)) flips it: \(\hat v = -\hat\theta\).

161. **Q:** Uniform circular motion: unit vector of \(\vec a\) in \(\hat\imath, \hat\jmath\)?
   **A:** \(\hat a = -\hat r = -\cos\theta\,\hat\imath - \sin\theta\,\hat\jmath\)
   **Why:** The acceleration points to the center, opposite \(\hat r\), in either direction of motion. If the speed changes, \(\vec a\) tilts and this no longer holds.

162. **Q:** Is the "centripetal force" a new kind of force?
   **A:** No: it's the net inward part of the real forces
   **Why:** Tension, normal force, friction or gravity supply it. Never add it as an extra arrow.

163. **Q:** Bead on a hoop of radius \(R\) spinning about its vertical diameter: radius of the bead's circle?
   **A:** \(R\sin\theta\) (not \(R\))
   **Why:** The bead circles the vertical axis; its distance from that axis is \(R\sin\theta\).

164. **Q:** Car on a flat curve: how do you find the max speed without skidding?
   **A:** Set the needed \(mv^2/r\) equal to the most static friction can give, \(\mu_s mg\)
   **Why:** Any faster and friction can't supply enough inward force, so the car slides outward.

165. **Q:** Mass on a string in a vertical circle: how do you find the minimum speed at the top?
   **A:** Set \(T = 0\) at the top, so gravity alone supplies \(mv^2/R\)
   **Why:** Any slower and gravity pulls it in more than the circle needs, so the string goes slack.

166. **Q:** Circular motion problem: which axis do you choose first?
   **A:** The radial one, pointing toward the center
   **Why:** Then the net inward force is \(+mv^2/r\), with no sign mistakes.

167. **Q:** Radial equation of motion (Newton's 2nd law along the radius)?
   **A:** \(\sum F_{\text{inward}} = \dfrac{mv^2}{r} = m\omega^2 r\)
   **Why:** Inward forces count positive, outward ones negative.

168. **Q:** Tangential equation of motion?
   **A:** \(\sum F_{\text{tangential}} = ma_t = m\dfrac{dv}{dt}\)
   **Why:** It changes the speed; the radial equation changes the direction.

169. **Q:** Non-uniform circular motion: does the total acceleration point to the center?
   **A:** No: it's tilted forward (speeding up) or backward (slowing down)
   **Why:** \(a_r\) points inward and \(a_t\) along the velocity; the total is their vector sum.

170. **Q:** Splitting \(\vec a\) along a curved path: the two parts?
   **A:** \(\vec a = a_t\,\hat t + a_n\,\hat n\)
   **Why:** \(a_t\): tangential (תאוצה משיקית), along the velocity. \(a_n\): normal (תאוצה נורמלית), perpendicular to it, toward the inside of the curve.

171. **Q:** The unit vector \(\hat t\) in \(\vec a = a_t\hat t + a_n\hat n\)?
   **A:** \(\hat t = \dfrac{\vec v}{|\vec v|}\)
   **Why:** It points along the velocity, so it is tangent to the path.

172. **Q:** In \(\vec a = a_t\hat t + a_n\hat n\), what does each part do?
   **A:** \(a_t\) changes the speed; \(a_n\) changes the direction
   **Why:** \(a_n\) is the centripetal part. On a straight line \(a_n = 0\); at constant speed \(a_t = 0\).

173. **Q:** Where does \(\vec a = a_t\hat t + a_n\hat n\) come from?
   **A:** Write \(\vec v = v\,\hat t\) and differentiate: \(\vec a = \dot v\,\hat t + v\,\dot{\hat t}\)
   **Why:** \(\hat t\) has constant length 1, so \(\dot{\hat t}\) is perpendicular to it. That second term is the \(a_n\hat n\) part.

174. **Q:** Tangential acceleration \(a_t\) from \(\vec a\) and \(\vec v\)?
   **A:** \(a_t = \dfrac{\vec a\cdot\vec v}{|\vec v|}\)
   **Why:** It is the projection of \(\vec a\) on the direction of motion. Negative means the body is slowing down.

175. **Q:** Tangential acceleration \(a_t\) in terms of the speed?
   **A:** \(a_t = \dfrac{d|\vec v|}{dt}\)
   **Why:** Differentiate \(|\vec v|^2 = \vec v\cdot\vec v\): \(2|\vec v|\frac{d|\vec v|}{dt} = 2\,\vec a\cdot\vec v\).

176. **Q:** Normal acceleration \(a_n\) from \(\vec a\) and \(\vec v\)?
   **A:** \(a_n = \dfrac{|\vec a\times\vec v|}{|\vec v|}\)
   **Why:** \(|\vec a\times\vec v| = |\vec a||\vec v|\sin\varphi\), and \(|\vec a|\sin\varphi\) is the part of \(\vec a\) perpendicular to \(\vec v\).

177. **Q:** Normal acceleration \(a_n\) from \(|\vec a|\) and \(a_t\)?
   **A:** \(a_n = \sqrt{a^2 - a_t^2}\)
   **Why:** \(a_t\) and \(a_n\) are perpendicular, so \(a^2 = a_t^2 + a_n^2\).

178. **Q:** Normal acceleration \(a_n\) from the speed and the radius of curvature \(\rho\)?
   **A:** \(a_n = \dfrac{v^2}{\rho}\)
   **Why:** \(\rho\) (רדיוס עקמומיות) is the radius of the circle that best fits the path at that point. On a circle \(\rho = r\), giving \(v^2/r\).

179. **Q:** Moving in a circle at constant speed: can the net force be zero?
   **A:** No: it must be \(mv^2/r\), toward the center
   **Why:** The velocity keeps changing direction, so there is acceleration.

180. **Q:** A ball on a string moves in a circle and the string breaks. Which way does it go?
   **A:** Along the tangent (straight, in the direction of its velocity at that moment)
   **Why:** No more inward force, so by Newton's 1st law it keeps its velocity.

181. **Q:** Period of uniform circular motion?
   **A:** \(T = \dfrac{2\pi r}{v} = \dfrac{2\pi}{\omega}\)
   **Why:** One lap is \(2\pi r\) at speed \(v\).

182. **Q:** Mass on a string, horizontal circle on a frictionless table: what supplies the centripetal force?
   **A:** The tension
   **Why:** \(N\) and \(mg\) are vertical and cancel.

183. **Q:** Bead on a hoop spinning about a vertical axis: what supplies the centripetal force?
   **A:** The horizontal component of the normal force
   **Why:** \(\vec N\) lies along the hoop's radius; its horizontal part points toward the rotation axis.

184. **Q:** Car turning on a flat road: what supplies the centripetal force?
   **A:** Static friction from the road
   **Why:** It is the only horizontal force on the car; \(N\) and \(mg\) are vertical.

185. **Q:** Why is it STATIC friction for a turning car (not kinetic)?
   **A:** The tires don't slide sideways on the road
   **Why:** If they do slide (skid), it becomes kinetic friction and the car can't hold the curve.

186. **Q:** Banked curve without friction: what supplies the centripetal force?
   **A:** The horizontal component of the normal force, \(N\sin\theta\)
   **Why:** \(\vec N\) is perpendicular to the tilted road, so it leans toward the center of the turn.

187. **Q:** Banked curve without friction: how do you link the angle and the speed?
   **A:** Vertical: \(N\cos\theta = mg\). Horizontal: \(N\sin\theta = mv^2/r\). Divide them
   **Why:** Dividing cancels \(N\) and \(m\). At that speed no friction is needed.

188. **Q:** Banked curve without friction: is \(N\) bigger or smaller than \(mg\)?
   **A:** Bigger: \(N = mg/\cos\theta\)
   **Why:** Only its vertical part \(N\cos\theta\) balances \(mg\).

189. **Q:** Conical pendulum (bob on a string circling below the pivot): what does each part of \(T\) do?
   **A:** Vertical part balances \(mg\); horizontal part supplies \(mv^2/r\)
   **Why:** Vertically there is no acceleration; horizontally the bob moves in a circle.

190. **Q:** Conical pendulum with string length \(L\) at angle \(\theta\) from the vertical: radius of the circle?
   **A:** \(r = L\sin\theta\) (not \(L\))
   **Why:** The radius is the distance from the rotation axis.

191. **Q:** Conical pendulum and banked curve: what do they have in common?
   **A:** Same setup: one tilted force (\(T\) or \(N\)), vertical part cancels \(mg\), horizontal part gives \(mv^2/r\)
   **Why:** So once you've solved one, you've solved the other. Here \(\theta\) is the force's angle from the vertical.

192. **Q:** Vertical circle on a string: tension at the BOTTOM?
   **A:** \(T = mg + \dfrac{mv^2}{r}\)
   **Why:** Inward is up: \(T - mg = mv^2/r\). The tension is largest here.

193. **Q:** Vertical circle on a string: tension at the TOP?
   **A:** \(T = \dfrac{mv^2}{r} - mg\)
   **Why:** Inward is down: \(T + mg = mv^2/r\).

194. **Q:** Mass on a light ROD in a vertical circle: minimum speed at the top?
   **A:** Anything above 0
   **Why:** A rod can push as well as pull. A string can only pull, so it needs \(v \ge \sqrt{gR}\).

195. **Q:** Car over the top of a hill of radius \(r\): normal force?
   **A:** \(N = mg - \dfrac{mv^2}{r}\) (feels lighter)
   **Why:** Inward is down: \(mg - N = mv^2/r\). At \(v^2 = gr\) the car loses contact.

196. **Q:** Car at the bottom of a dip of radius \(r\): normal force?
   **A:** \(N = mg + \dfrac{mv^2}{r}\) (feels heavier)
   **Why:** Inward is up: \(N - mg = mv^2/r\).

197. **Q:** Should you draw a "centrifugal force" in a free-body diagram?
   **A:** No, not in an inertial (ground) frame
   **Why:** Only real forces go in the diagram. The outward "push" you feel in a turning car is your body tending to go straight.

## 09 Common mistakes

198. **Q:** On a slope of angle \(\alpha\), what angle does \(\vec N\) make with the vertical?
   **A:** \(\alpha\)
   **Why:** \(\vec N\) ⟂ slope and vertical ⟂ horizontal. Rotating both lines by \(90^\circ\) keeps the angle between them.

199. **Q:** On a slope of angle \(\alpha\), what angle does \(\vec N\) make with the horizontal?
   **A:** \(90^\circ - \alpha\)
   **Why:** It is \(\alpha\) away from the vertical, and the vertical is \(90^\circ\) from the horizontal.

200. **Q:** Components of \(\vec N\) on a slope of angle \(\alpha\) (horizontal/vertical axes)?
   **A:** Vertical: \(N\cos\alpha\). Horizontal: \(N\sin\alpha\).
   **Why:** Quick test: at \(\alpha = 0\) (flat ground), \(\vec N\) must be fully vertical.

201. **Q:** Which component gets \(\cos\)?
   **A:** The one along the axis the angle is measured FROM
   **Why:** cos = adjacent side ÷ hypotenuse.

202. **Q:** Fast check that components are right?
   **A:** Plug in an extreme angle (0 or \(90^\circ\)) and see if the result makes sense
   **Why:** At angle 0 the component along the reference axis must be the whole vector, and the other one must vanish.

203. **Q:** Why tilt the axes along a slope?
   **A:** \(\vec N\) lies on one axis and \(\vec a\) on the other, so \(N\) drops out of the along-slope equation
   **Why:** With horizontal and vertical axes, both \(N\) and \(a\) show up in both equations.

204. **Q:** Rope over an ideal pulley: is the tension doubled anywhere?
   **A:** No. Same \(T\) on both sides; \(2T\) only where two segments pull one body
   **Why:** Example: a movable pulley hanging from two rope segments is pulled up by \(2T\).

205. **Q:** Is the normal force always \(mg\)?
   **A:** No
   **Why:** Only if nothing else acts vertically and \(a_y = 0\) (flat ground, no extra forces).

206. **Q:** Is static friction always \(\mu_s N\)?
   **A:** No, only at the verge of slipping; otherwise it's less
   **Why:** Example: a block resting on a flat table with nothing pushing it has zero friction, not \(\mu_s N\).

207. **Q:** "Find the tension": vector or magnitude?
   **A:** Plain \(T\) usually means the size; \(\vec T\) means size and direction. If unsure, give both
   **Why:** The direction is always along the rope, so giving it costs one line.

208. **Q:** Is \(\omega\) the same as the frequency \(f\)?
   **A:** No: \(\omega = 2\pi f\)
   **Why:** \(\omega\) is in rad/s; \(f\) is in cycles per second (Hz).

209. **Q:** Does \(\sin\theta \approx \theta\) work in degrees?
   **A:** No, only in radians
   **Why:** \(\sin 1^\circ \approx 0.0175\), which is \(1^\circ\) written in radians. It is nowhere near 1.

210. **Q:** Equal force sizes in a 3rd-law pair even if the bodies' masses differ?
   **A:** Yes, always
   **Why:** Their accelerations differ, not their forces.

211. **Q:** Is \(a_t\) the same as \(\left|\dfrac{d\vec v}{dt}\right|\)?
   **A:** No: \(a_t = \dfrac{d|\vec v|}{dt}\) (change of speed); \(\left|\dfrac{d\vec v}{dt}\right|\) is the whole \(|\vec a|\)
   **Why:** At constant speed on a circle, \(a_t = 0\) but \(|\vec a| = v^2/r\).

212. **Q:** Does friction always oppose a body's motion?
   **A:** No: it opposes the relative sliding between the two surfaces
   **Why:** Static friction is what pushes a walking person, or an accelerating car, forward.

213. **Q:** Two uniform spheres attract with \(F = \dfrac{Gm_1m_2}{r^2}\). What is \(r\)?
   **A:** The distance between their CENTERS (not between their surfaces)
   **Why:** By the shell theorem each sphere acts like a point at its center.

## 10 Momentum and systems (ahead of lectures)

214. **Q:** Momentum?
   **A:** \(\vec p = m\vec v\)

215. **Q:** Impulse (course sheet)?
   **A:** \(\Delta\vec p = \displaystyle\int\vec F\,dt\)
   **Why:** Integrate \(\vec F = d\vec p/dt\) over time.

216. **Q:** Units of impulse?
   **A:** \(\mathrm{N\cdot s} = \mathrm{kg\cdot m/s}\)

217. **Q:** Total momentum of a system?
   **A:** \(\vec P = \sum_i m_i\vec v_i\)

218. **Q:** Newton's 2nd law for a system?
   **A:** \(\dfrac{d\vec P}{dt} = \sum\vec F_{\text{ext}}\)
   **Why:** Internal forces cancel in pairs by Newton's 3rd law.

219. **Q:** When is a system's momentum conserved?
   **A:** When the net EXTERNAL force is zero
   **Why:** Also per component: no external force along \(x\) means \(P_x\) is conserved.

220. **Q:** Center of mass position?
   **A:** \(\vec R_{cm} = \dfrac{\sum_i m_i\vec r_i}{\sum_i m_i}\)
   **Why:** A weighted average of the positions: heavier parts count more.

221. **Q:** Two masses on a line: center of mass?
   **A:** \(x_{cm} = \dfrac{m_1x_1 + m_2x_2}{m_1 + m_2}\), closer to the heavier one
   **Why:** Check: equal masses give the midpoint, \(\frac{x_1 + x_2}{2}\).

222. **Q:** Velocity of the center of mass?
   **A:** \(\vec V_{cm} = \dfrac{\vec P}{M}\)
   **Why:** Differentiate \(\vec R_{cm}\): the numerator becomes \(\sum m_i\vec v_i = \vec P\).

223. **Q:** How does the center of mass move?
   **A:** \(M\vec a_{cm} = \sum\vec F_{\text{ext}}\)
   **Why:** Like one particle with all the mass and all the external force.

224. **Q:** A projectile explodes in midair (no air). The center of mass?
   **A:** Keeps following the original parabola (until a piece hits something)
   **Why:** The explosion's forces are internal.

## 11 Momentum, center of mass, impulse (K&K 4.1-4.6)

225. **Q:** \(\vec F_{jk}\) in a system of particles?
   **A:** The force on particle \(j\) exerted by particle \(k\) (an internal force)
   **Why:** By the 3rd law \(\vec F_{kj} = -\vec F_{jk}\). So when you add the forces on all the particles, the internal ones cancel in pairs.

226. **Q:** What decides whether a force is internal or external?
   **A:** Which bodies you chose to include in the system
   **Why:** The rope between two blocks is internal if both blocks are in the system, external if you take one block alone.

227. **Q:** Total momentum is conserved. Is each body's momentum constant?
   **A:** No, only the sum
   **Why:** Internal forces move momentum from one body to another; what one gains, the other loses.

228. **Q:** Center of mass of a continuous body?
   **A:** \(\vec R_{cm} = \dfrac{1}{M}\displaystyle\int\vec r\,dm\)
   **Why:** The sum \(\sum m_j\vec r_j\) becomes an integral when the mass is spread out. \(M = \int dm\) is the total mass.

229. **Q:** \(dm\) for a thin rod, a thin sheet, a solid?
   **A:** Rod: \(dm = \lambda\,dx\) / Sheet: \(dm = \sigma\,dA\) / Solid: \(dm = \rho\,dV\)
   **Why:** \(\lambda\), \(\sigma\), \(\rho\) are the mass per unit length, per unit area and per unit volume.

230. **Q:** Uniform body of mass \(M\) (length \(L\), area \(A\) or volume \(V\)): \(\lambda\), \(\sigma\) and \(\rho\)?
   **A:** \(\lambda = \dfrac{M}{L}\), \(\sigma = \dfrac{M}{A}\), \(\rho = \dfrac{M}{V}\)
   **Why:** Uniform means the same mass in every piece of the same size, so divide the mass by the length, area or volume.

231. **Q:** Center-of-mass integral: the key step?
   **A:** Write \(dm\) in terms of one variable (e.g. \(dm = \lambda\,dx\)) with limits that cover the whole body
   **Why:** Then \(\int\vec r\,dm\) is an ordinary integral. Find \(M = \int dm\) the same way, or from the density.

232. **Q:** How do you compute the vector \(\vec R_{cm}\) in practice?
   **A:** One component at a time: \(X = \dfrac1M\displaystyle\int x\,dm\), and the same for \(Y\), \(Z\)
   **Why:** Use symmetry first: often some components are zero without any integral.

233. **Q:** Symmetry shortcut for the center of mass?
   **A:** If the body AND its density are symmetric about a plane or an axis, the CM lies on it
   **Why:** Each piece on one side has a mirror piece on the other side, so their contributions across it cancel.

234. **Q:** Must the center of mass be inside the body?
   **A:** No: a ring's CM is at its empty center
   **Why:** The CM is a mass-weighted average position, not a point of material.

235. **Q:** Center of mass of a body made of several parts?
   **A:** Treat each part as a point mass at its own CM: \(\vec R_{cm} = \dfrac{\sum M_i\vec R_i}{\sum M_i}\)
   **Why:** \(M_i\), \(\vec R_i\): mass and CM of part \(i\). The integral over the whole body splits into one integral per part.

236. **Q:** Center of mass of a body with a piece cut out?
   **A:** Treat the hole as a NEGATIVE mass: \(\vec R_{cm} = \dfrac{M\vec R_M - m\vec R_m}{M - m}\)
   **Why:** \(M\), \(\vec R_M\): the full body before cutting; \(m\), \(\vec R_m\): the removed piece. Full body = what's left + the piece, so subtract the piece.

237. **Q:** Non-uniform rod from \(x = 0\) to \(L\), density \(\lambda(x)\): center of mass?
   **A:** \(X = \dfrac{\int_0^L x\,\lambda(x)\,dx}{\int_0^L \lambda(x)\,dx}\)
   **Why:** The denominator is the mass \(M\). Where \(\lambda\) is larger, \(X\) is pulled toward that end.

238. **Q:** Area element \(dA\) in polar coordinates (for a 2D center-of-mass integral)?
   **A:** \(dA = r\,dr\,d\theta\)
   **Why:** A small patch has sides \(dr\) and \(r\,d\theta\) (a piece of arc). Forgetting the \(r\) is a common mistake.

239. **Q:** Thin wire arc (circle of radius \(R\)): how do you write \(dm\) and the position of the piece?
   **A:** \(dm = \lambda R\,d\theta\), at \((R\cos\theta,\ R\sin\theta)\)
   **Why:** An arc of angle \(d\theta\) has length \(R\,d\theta\). Then integrate over \(\theta\).

240. **Q:** Uniform thin semicircular wire of radius \(R\): center of mass?
   **A:** On the symmetry axis, \(\dfrac{2R}{\pi}\) from the circle's center
   **Why:** \(\frac{1}{\pi R}\int_0^\pi R\sin\theta\,R\,d\theta = \frac{2R}{\pi}\). It is outside the wire, in the empty middle.

241. **Q:** Uniform semicircular disk (half a flat disk) of radius \(R\): center of mass?
   **A:** On the symmetry axis, \(\dfrac{4R}{3\pi}\) from the center
   **Why:** Smaller than the wire's \(\frac{2R}{\pi}\): the disk also has mass near the center.

242. **Q:** Uniform flat triangle with corners \(\vec r_1, \vec r_2, \vec r_3\): center of mass?
   **A:** \(\vec R_{cm} = \dfrac{\vec r_1 + \vec r_2 + \vec r_3}{3}\), where the medians meet
   **Why:** It lies \(\tfrac23\) of the way from each corner to the middle of the opposite side.

243. **Q:** Uniform solid hemisphere: which slices make the CM integral easy?
   **A:** Thin disks parallel to the flat face: \(dm = \rho\,\pi(R^2 - z^2)\,dz\)
   **Why:** Every point of a slice has the same height \(z\) above the flat face, so \(\int z\,dm\) is a 1D integral. The slice's radius comes from \(r^2 + z^2 = R^2\).

244. **Q:** Uniform solid hemisphere of radius \(R\): center of mass?
   **A:** On the axis, \(\dfrac{3R}{8}\) from the flat face
   **Why:** Slices near the flat face are bigger, so the CM sits below \(\frac{R}{2}\).

245. **Q:** Uniform thin hemispherical shell (a bowl) of radius \(R\): center of mass?
   **A:** On the axis, \(\dfrac{R}{2}\) from the rim's plane
   **Why:** Higher than the solid hemisphere's \(\frac{3R}{8}\): the shell has no mass near the flat face's center.

246. **Q:** Uniform solid cone of height \(h\): center of mass?
   **A:** On the axis, \(\dfrac{h}{4}\) above the base
   **Why:** Most of the volume is near the wide base. Slice it into disks whose radius shrinks linearly toward the tip.

247. **Q:** No external force on a system: how does its center of mass move?
   **A:** In a straight line at constant velocity (it stays put if it starts at rest)
   **Why:** \(M\ddot{\vec R}_{cm} = \sum\vec F_{\text{ext}} = 0\). The parts can move in any way.

248. **Q:** Person walks along a boat on frictionless water: how do you find how far the boat moves?
   **A:** The CM doesn't move: \(m\,\Delta x_{\text{person}} + M\,\Delta x_{\text{boat}} = 0\)
   **Why:** \(m\): person, \(M\): boat; both \(\Delta x\) are measured relative to the water, not to the boat. Water friction is ignored, so nothing external acts horizontally.

249. **Q:** Person walks a distance \(L\) along the boat. Is the person's displacement relative to the water \(L\)?
   **A:** No: it's \(L + \Delta x_{\text{boat}}\) (with signs)
   **Why:** \(L\) is measured relative to the boat, which moves the other way. Mixing frames is the classic mistake here.

250. **Q:** A shell splits in two in midair, and both pieces land at the same time on level ground. Where are they?
   **A:** Their CM lands where the whole shell would have: \(m_1x_1 + m_2x_2 = (m_1 + m_2)X\)
   **Why:** \(X\): the landing point with no explosion. The split is internal, and until the landing only gravity acts.

251. **Q:** A baton is thrown spinning through the air (no air drag): how does its center of mass move?
   **A:** Along a parabola, like a point mass; the rest of the baton spins around it
   **Why:** The only external force is gravity: \(M\ddot{\vec R}_{cm} = M\vec g\).

252. **Q:** Center-of-mass coordinates: \(\vec r_j\,'\)?
   **A:** \(\vec r_j\,' = \vec r_j - \vec R_{cm}\): position of particle \(j\) measured from the CM
   **Why:** So \(\vec r_j = \vec R_{cm} + \vec r_j\,'\): the motion splits into the CM's motion plus motion around the CM.

253. **Q:** \(\sum_j m_j\vec r_j\,' = \;?\)
   **A:** \(\vec 0\)
   **Why:** \(\sum m_j(\vec r_j - \vec R_{cm}) = M\vec R_{cm} - M\vec R_{cm}\). The CM is at the origin of its own coordinates.

254. **Q:** Total momentum measured in the CM frame?
   **A:** Zero: \(\sum_j m_j\vec v_j\,' = 0\)
   **Why:** Differentiate \(\sum m_j\vec r_j\,' = 0\). That's why collisions look simplest in the CM frame.

255. **Q:** Two bodies, \(\vec r = \vec r_1 - \vec r_2\): their positions \(\vec r_1\,'\), \(\vec r_2\,'\) from the CM?
   **A:** \(\vec r_1\,' = \dfrac{m_2}{m_1 + m_2}\,\vec r\) / \(\vec r_2\,' = -\dfrac{m_1}{m_1 + m_2}\,\vec r\)
   **Why:** They point in opposite directions, and the LIGHTER body is farther from the CM.

256. **Q:** Two bodies orbit each other, no external force: what does each one do?
   **A:** Each moves around their common CM, always on opposite sides of it
   **Why:** \(m_1\vec r_1\,' = -m_2\vec r_2\,'\) at every moment. A star wobbles around its CM with a planet, which is how some planets are found.

257. **Q:** Before writing momentum conservation, what do you decide?
   **A:** The system, and the two moments (before and after) you compare
   **Why:** Then check that no net external force (or impulse) acts on that system between the two moments, in an inertial frame.

258. **Q:** Short collision or explosion: which external forces may you ignore?
   **A:** Ordinary-sized ones like gravity. NOT forces from a wall, floor or pivot that takes part in the collision
   **Why:** Impulse = force \(\times\) time, so an ordinary force over a tiny time gives a tiny impulse. A surface that takes part in the collision pushes (and rubs) very hard during that time.

259. **Q:** A ball falls toward the Earth. Is momentum conserved for the ball? For ball + Earth?
   **A:** Ball alone: no / Ball + Earth: yes
   **Why:** Gravity is external to the ball but internal to ball + Earth. The Earth gets the opposite momentum, but its huge mass makes its velocity tiny.

260. **Q:** A gun on a frictionless floor fires a shell upward at an angle. Which momentum component is conserved?
   **A:** Only the horizontal one
   **Why:** During the firing the floor pushes up hard (a big vertical external impulse); nothing pushes horizontally.

261. **Q:** Horizontal recoil: a shell \(m\) leaves at speed \(v_0\) RELATIVE TO the gun \(M\), all at rest at first. The gun's velocity?
   **A:** \(V = -\dfrac{m v_0}{M + m}\)
   **Why:** The shell's ground velocity is \(v_0 + V\), so \(m(v_0 + V) + MV = 0\). Using \(v_0\) as the ground speed would give the wrong \(-mv_0/M\).

262. **Q:** Speeds given RELATIVE to another moving body: what must you do before using momentum conservation?
   **A:** Convert them all to velocities in one inertial frame (e.g. the ground)
   **Why:** \(\vec P = \sum m_j\vec v_j\) needs every velocity measured in the same inertial frame.

263. **Q:** Two bodies at rest push apart (no external force): ratio of their speeds?
   **A:** \(\dfrac{v_1}{v_2} = \dfrac{m_2}{m_1}\), in opposite directions
   **Why:** \(m_1\vec v_1 + m_2\vec v_2 = 0\): equal momenta, so the lighter body moves faster.

264. **Q:** Impulse on a body is the area under which graph?
   **A:** \(F(t)\), between the start and end times
   **Why:** \(\vec I = \int_{t_1}^{t_2}\vec F\,dt\). For a vector, each component has its own graph and area.

265. **Q:** Average force during a collision?
   **A:** \(\vec F_{\text{avg}} = \dfrac{\Delta\vec p}{\Delta t}\)
   **Why:** It's the constant force that would give the same impulse in the same time.

266. **Q:** Same change of momentum spread over a longer time: what happens to the force?
   **A:** The average force gets smaller
   **Why:** \(F_{\text{avg}} = \Delta p/\Delta t\). That's why you bend your knees when you land, and why airbags work.

267. **Q:** Direction of the impulse (and of the average force) on a body?
   **A:** Along \(\Delta\vec p = \vec p_f - \vec p_i\)
   **Why:** Not along \(\vec p_i\) or \(\vec p_f\). A ball bouncing off a wall gets an impulse pointing away from the wall.

268. **Q:** A ball hits a wall head-on at speed \(v\) and bounces back at speed \(v\): \(|\Delta\vec p|\)?
   **A:** \(2mv\) (not 0)
   **Why:** The velocity goes from \(+v\) to \(-v\): momentum is a vector, so the change is \(-v - (+v)\) times \(m\).

269. **Q:** A ball sticks to a wall vs bounces back from it: which gives the wall a bigger impulse?
   **A:** Bouncing back (up to twice as much)
   **Why:** Sticking: \(\Delta p = mv\). Bouncing at the same speed: \(2mv\), because the wall also has to send it back.

270. **Q:** A ball hits a smooth wall at angle \(\theta\) from the wall's normal and bounces elastically: \(|\Delta\vec p|\)?
   **A:** \(2mv\cos\theta\), pointing straight out of the wall
   **Why:** A smooth wall only pushes perpendicular to itself, so only the perpendicular component (\(v\cos\theta\)) reverses.

271. **Q:** Impulse of gravity on a body during a time \(t\)?
   **A:** \(m\vec g\,t\)
   **Why:** A constant force gives \(\int\vec F\,dt = \vec F\,t\). So a projectile's momentum changes only vertically.

272. **Q:** Two bodies collide: how do the impulses they give each other compare?
   **A:** Equal in size, opposite in direction
   **Why:** By the 3rd law the forces are opposite at every instant, and they act for the same time.

273. **Q:** Do you need the force at every instant to find a collision's impulse?
   **A:** No: the impulse equals \(\Delta\vec p\), from the velocities before and after
   **Why:** The details of \(F(t)\) during the collision are usually unknown. \(\Delta\vec p\) gives the total anyway.

274. **Q:** A very short collision in the middle of a longer motion (e.g. an acrobat grabs a clown in midair): how do you split the problem?
   **A:** Before and after the grab: ordinary kinematics. During the grab: momentum conservation only
   **Why:** The grab is so short that gravity's impulse during it is negligible. During the long flights gravity does act, so momentum isn't conserved there.

275. **Q:** Two bodies interact only with each other (force law unknown) and meet: where?
   **A:** At the center of mass, which moves at constant velocity: \(X_{cm}(t) = X_{cm}(0) + V_{cm}\,t\)
   **Why:** Internal forces don't change \(\vec P\), so the CM moves uniformly whatever the force is. When they touch, both are at the CM.

276. **Q:** Someone jumps off a cart at speed \(u\) "relative to the cart": relative to its velocity before the jump, or after?
   **A:** The problem must say: the jumper's ground velocity is \(v_{\text{before}} + u\) or \(v_{\text{after}} + u\)
   **Why:** The two readings give different momentum equations. In the week-5 tutorial they even flip which is faster: jumping together or one at a time.

## 12 Mass flow, rockets, momentum flux (K&K 4.7-4.10)

277. **Q:** Body gaining or losing mass: why not just write \(\vec F = \dfrac{d}{dt}(M\vec v)\)?
   **A:** Newton's law holds for a FIXED set of particles; mass that arrives or leaves carries momentum too
   **Why:** \(\frac{d}{dt}(M\vec v)\) ignores the momentum of that mass. Include it in the system instead.

278. **Q:** Method for any mass-flow problem (sand into a cart, rockets)?
   **A:** System = body + the bit \(\Delta m\). Write \(\vec P(t)\) and \(\vec P(t + \Delta t)\), then \(\vec F_{\text{ext}} = \lim\dfrac{\Delta\vec P}{\Delta t}\)
   **Why:** Both moments must contain the same particles. Terms like \(\Delta m\,\Delta v\) vanish in the limit.

279. **Q:** Body of mass \(M(t)\) gaining or losing mass: equation of motion?
   **A:** \(M\dfrac{d\vec v}{dt} = \vec F_{\text{ext}} + \vec u_{\text{rel}}\dfrac{dM}{dt}\)
   **Why:** \(\vec u_{\text{rel}}\): velocity of the arriving or leaving mass RELATIVE TO the body. \(\frac{dM}{dt} \gt 0\) when gaining mass, \(\lt 0\) when losing.

280. **Q:** Sand falls straight down into a cart moving at constant speed \(v\): horizontal force needed?
   **A:** \(F = v\dfrac{dM}{dt}\)
   **Why:** The sand arrives with no horizontal velocity and must be brought up to \(v\). In the general equation \(u_{\text{rel}} = -v\) and \(\dot v = 0\).

281. **Q:** A cart leaks sand through a hole in its floor, no horizontal external force. Does its speed change?
   **A:** No
   **Why:** The sand leaves with the cart's own velocity, so \(\vec u_{\text{rel}} = 0\) and \(M\dot{\vec v} = 0\).

282. **Q:** Rocket equation (exhaust speed \(u\) relative to the rocket, no external force)?
   **A:** \(M\dfrac{dv}{dt} = -u\dfrac{dM}{dt}\)
   **Why:** The exhaust leaves backward, \(u_{\text{rel}} = -u\). Since \(\frac{dM}{dt} \lt 0\), the right side is positive: the rocket speeds up.

283. **Q:** Thrust of a rocket?
   **A:** \(u\left|\dfrac{dM}{dt}\right|\), forward
   **Why:** Each second the exhaust carries away momentum \(u|\dot M|\) backward (relative to the rocket); the rocket gets the same forward.

284. **Q:** Rocket in free space: speed gained burning from mass \(M_0\) to \(M_f\)?
   **A:** \(v_f - v_0 = u\ln\dfrac{M_0}{M_f}\)
   **Why:** Separate variables: \(dv = -u\frac{dM}{M}\), integrate from \(M_0\) to \(M_f\). It doesn't depend on how fast the fuel burns.

285. **Q:** Rocket rising straight up in uniform gravity, starting from rest: \(v(t)\)?
   **A:** \(v = u\ln\dfrac{M_0}{M(t)} - gt\)
   **Why:** Gravity adds \(-Mg\): \(M\dot v = -u\dot M - Mg\). It only lifts off if the thrust \(u|\dot M|\) exceeds the weight.

286. **Q:** Can a rocket go faster than its own exhaust speed \(u\)?
   **A:** Yes, once \(\dfrac{M_0}{M_f} \gt e \approx 2.7\)
   **Why:** Then \(\ln\frac{M_0}{M_f} \gt 1\). \(u\) is measured relative to the rocket, which keeps moving faster.

287. **Q:** Rocket problems: is the exhaust speed \(u\) relative to the ground?
   **A:** No, relative to the rocket. The exhaust's ground velocity is \(v - u\) (forward positive)
   **Why:** Using \(u\) as a ground velocity is the most common mistake. The equation needs the velocity relative to the rocket.

288. **Q:** A steady stream hits a surface: force on the surface?
   **A:** (Mass per second) \(\times\) (change in velocity of each bit): \(F = \dfrac{dm}{dt}\,|\Delta\vec v|\)
   **Why:** Each second the surface takes that much momentum out of the stream. By the 3rd law it feels that force.

289. **Q:** A stream (mass per second \(\dfrac{dm}{dt}\), speed \(v\)) hits a wall head-on. Force if it stops? If it bounces straight back at \(v\)?
   **A:** Stops: \(\dfrac{dm}{dt}\,v\) / Bounces back: \(2\dfrac{dm}{dt}\,v\)
   **Why:** Bouncing reverses the velocity, so each bit's \(\Delta v\) is \(2v\) instead of \(v\).

290. **Q:** Balls of mass \(m\) hit a wall, \(n\) per second, at speed \(v\), each bouncing straight back at \(v\): average force?
   **A:** \(F_{\text{avg}} = 2nmv\)
   **Why:** Each ball gives the wall an impulse \(2mv\), and there are \(n\) of them per second. This is how a gas presses on its container.

291. **Q:** Jet of fluid (density \(\rho\), cross-section area \(A\), speed \(v\)): mass per second?
   **A:** \(\dfrac{dm}{dt} = \rho A v\)
   **Why:** In a time \(dt\) a cylinder of length \(v\,dt\), volume \(Av\,dt\), passes any point.

292. **Q:** Same jet stopped head-on by a wall (no bounce): force on the wall?
   **A:** \(F = \rho A v^2\)
   **Why:** \(\frac{dm}{dt}\,v\) with \(\frac{dm}{dt} = \rho Av\). Double the speed and the force is 4 times bigger.

293. **Q:** Momentum flux of a stream (density \(\rho\), speed \(v\))?
   **A:** \(J = \rho v^2\): momentum carried per unit area per unit time
   **Why:** \(\rho v\) is the mass crossing each m² per second, and each kg carries momentum \(v\).

294. **Q:** Units of momentum flux?
   **A:** \(\mathrm{N/m^2}\), the same as pressure
   **Why:** Momentum per time is force, so momentum per area per time is force per area.

295. **Q:** Stream with momentum flux \(J\) hits an area \(A\) head-on: force if absorbed? if reflected straight back?
   **A:** Absorbed: \(JA\) / Reflected: \(2JA\)
   **Why:** Reflecting reverses the momentum, so twice as much is transferred.

296. **Q:** Why does a fire hose push back on the person holding it?
   **A:** The nozzle speeds the water up, so it pushes the water forward; the water pushes back
   **Why:** The force is (mass per second) \(\times\) (gain in speed). By the 3rd law it acts backward on the nozzle.

297. **Q:** Wind at speed \(v\) hits a sail of area \(S\) moving downwind at \(v_s\), and the air stops relative to the sail. Force on the sail?
   **A:** \(F = \rho S\,(v - v_s)^2\)
   **Why:** Both the mass per second, \(\rho S(v - v_s)\), and each bit's change of velocity, \(v - v_s\), use the speed relative to the sail. So the push dies out as \(v_s\) approaches \(v\).

298. **Q:** \(N\) people jump off the back of a flatcar, each at speed \(u\) relative to the car right AFTER their jump. Which gives the car more speed: all together, or one at a time?
   **A:** One at a time
   **Why:** Each later jumper pushes off a car that is already moving, so the speed-ups add up. It's a rocket that throws its fuel in lumps.

299. **Q:** Rocket losing mass at the rate \(\gamma = -\dfrac{dM}{dt} \gt 0\), exhaust at speed \(u\) backward relative to it: equation of motion?
   **A:** \(M a = F_{\text{ext}} + \gamma u\) (forward positive)
   **Why:** \(\gamma u\) is the thrust. It is \(M\frac{dv}{dt} = -u\frac{dM}{dt}\) with the external forces added, written with the week-5 tutorial's \(\gamma\).

300. **Q:** Rocket at rest on a rough slope (angle \(\theta\), coefficient \(\mu_s\)), exhaust pointing downhill: when does it start moving uphill?
   **A:** When \(\gamma u \gt Mg(\sin\theta + \mu_s\cos\theta)\)
   **Why:** The thrust \(\gamma u\) must beat gravity's pull down the slope and the largest static friction, \(\mu_s Mg\cos\theta\). Friction points downhill because the rocket tends to move uphill.

301. **Q:** Mass flows into a body and out of it at equal rates, so \(M\) stays constant. Does the speed stay constant?
   **A:** Not necessarily
   **Why:** If the incoming mass moves at a different velocity than the body, it changes the momentum even though \(M\) doesn't change. Example: rain falling into a cart with a hole slows it down.

302. **Q:** Several mass flows into or out of a body at once: equation of motion?
   **A:** \(M\dfrac{d\vec v}{dt} = \vec F_{\text{ext}} + \sum_i \vec u_{\text{rel},i}\dfrac{dm_i}{dt}\): one term per flow
   **Why:** \(\vec u_{\text{rel},i}\): velocity of flow \(i\) as seen from the body, not from the ground. \(\frac{dm_i}{dt} \gt 0\) for a flow coming in, \(\lt 0\) for one going out.

303. **Q:** Mass leaves a body at rate \(R(t)\) (mass per time). Total momentum it has carried away by time \(t\)?
   **A:** \(\displaystyle\int_0^t R(t')\,\vec v_{\text{out}}(t')\,dt'\), not (mass that left) \(\times\) (current velocity)
   **Why:** \(\vec v_{\text{out}}(t')\): ground velocity of the bit that left at time \(t'\). Each bit keeps the velocity it had when it left, and that velocity changes over time.

## 13 Work, energy and power (ahead of lectures)

304. **Q:** Uniform circular motion: does the net force do work?
   **A:** No
   **Why:** It's always perpendicular to the velocity, so the speed doesn't change.

305. **Q:** Work by a constant force over a straight displacement?
   **A:** \(W = \vec F\cdot\Delta\vec r = F\,\Delta r\cos\phi\)
   **Why:** \(\phi\) = angle between \(\vec F\) and \(\Delta\vec r\).

306. **Q:** Work in general (course sheet)?
   **A:** \(W_{12} = \displaystyle\int_1^2 \vec F\cdot d\vec r\)
   **Why:** Cut the path into tiny straight pieces. On each one the work is \(\vec F\cdot d\vec r\); add them up.

307. **Q:** Kinetic energy?
   **A:** \(K = \dfrac{mv^2}{2} = \dfrac{p^2}{2m}\)
   **Why:** With \(p = mv\): \(\frac{p^2}{2m} = \frac{m^2v^2}{2m} = \frac{mv^2}{2}\).

308. **Q:** Work-energy theorem?
   **A:** \(W_{\text{net}} = \Delta K\)
   **Why:** Work of the NET force. Comes from integrating \(\vec F = m\vec a\) along the path.

309. **Q:** Power delivered by a force?
   **A:** \(P = \vec F\cdot\vec v\)
   **Why:** \(dW = \vec F\cdot d\vec r\); divide by \(dt\).

310. **Q:** Rate of change of kinetic energy (course sheet)?
   **A:** \(\dfrac{dK}{dt} = \vec F\cdot\vec v\) (net force)
   **Why:** Differentiate \(\tfrac12 m\,\vec v\cdot\vec v\): you get \(m\vec a\cdot\vec v = \vec F\cdot\vec v\).

311. **Q:** Units: joule and watt?
   **A:** \(1\,\mathrm{J} = 1\,\mathrm{N\cdot m}\),  \(1\,\mathrm{W} = 1\,\mathrm{J/s}\)

312. **Q:** Work done by a force perpendicular to the velocity?
   **A:** 0
   **Why:** \(\vec F\cdot\vec v = 0\). Example: the normal force on a fixed surface, the centripetal force.

313. **Q:** Negative work means?
   **A:** The force opposes the motion and reduces \(K\)
   **Why:** Examples: gravity on a ball that is moving up, friction on a sliding block.

314. **Q:** Work by gravity when a body drops a height \(h\)?
   **A:** \(+mgh\)
   **Why:** Force and displacement both point down.

315. **Q:** Work by kinetic friction on a body sliding a distance \(d\) over a fixed surface?
   **A:** \(-\mu_k N d\)
   **Why:** Friction always opposes the sliding.

316. **Q:** Kinetic energy of a system (course sheet)?
   **A:** \(K = K_{cm} + K_{int}\), with \(K_{cm} = \dfrac{MV_{cm}^2}{2}\)
   **Why:** \(K_{int}\) is the motion relative to the center of mass.

317. **Q:** Can internal forces change a system's total momentum? Its total kinetic energy?
   **A:** Momentum: no / Kinetic energy: yes
   **Why:** Internal forces cancel when you add them, but their work does not. An explosion turns chemical energy into kinetic energy.

318. **Q:** Two bodies at rest push apart: which one gets more kinetic energy?
   **A:** The lighter one: \(\dfrac{K_1}{K_2} = \dfrac{m_2}{m_1}\)
   **Why:** Both get the same \(p\), and \(K = \frac{p^2}{2m}\). A bullet gets far more energy than the gun.

319. **Q:** Force \(\times\) time gives the change of what? Force \(\times\) distance?
   **A:** Force \(\times\) time: momentum (impulse) / Force \(\times\) distance: kinetic energy (work)
   **Why:** For the net force: \(\int\vec F\,dt = \Delta\vec p\) and \(\int\vec F\cdot d\vec r = \Delta K\).

320. **Q:** Cart loaded with sand at constant speed: does the pushing force's power all become kinetic energy?
   **A:** No: only half. The other half becomes heat
   **Why:** Power \(Fv = v^2\frac{dM}{dt}\), but the kinetic energy grows by \(\tfrac12v^2\frac{dM}{dt}\). Each grain is dragged up to speed by friction, an inelastic process.

321. **Q:** Kinetic friction coefficient that changes with position, \(\mu(x)\): work done by friction as a body slides from \(x_1\) to \(x_2 \gt x_1\)?
   **A:** \(W_f = -\displaystyle\int_{x_1}^{x_2}\mu(x)\,N\,dx\)
   **Why:** \(-\mu N d\) only works when \(\mu N\) is constant. Otherwise add up \(-\mu N\,dx\) over each small piece of the path.

322. **Q:** Work along a path made of straight pieces parallel to the axes: what simplifies on each piece?
   **A:** Where \(y\) is constant, \(dy = 0\): only \(\int F_x\,dx\) counts (and the other way round)
   **Why:** \(\vec F\cdot d\vec r = F_x\,dx + F_y\,dy\). Put the fixed coordinate's value into \(F_x\) before integrating.

## 14 Potential energy and conservation (ahead of lectures)

323. **Q:** Vertical circle (no friction): how do you relate the speeds at the top and bottom?
   **A:** Energy conservation between the two points (height difference \(2R\))
   **Why:** The tension is always perpendicular to the velocity, so it does no work. The speed still changes, because gravity does work.

324. **Q:** Conservative force?
   **A:** Its work depends only on the start and end points, not the path
   **Why:** Equivalently: zero work around any closed path.

325. **Q:** Conservative or not: gravity, spring, friction, drag?
   **A:** Gravity, spring: conservative. Friction, drag: not.
   **Why:** Friction's work depends on the length of the path: a longer route loses more energy.

326. **Q:** Force from potential energy in 1D?
   **A:** \(F = -\dfrac{dU}{dx}\)
   **Why:** The force points toward lower \(U\).

327. **Q:** Gravitational potential energy (course sheet)?
   **A:** \(U_g = -m\vec g\cdot\vec r = mgh\)
   **Why:** With \(\vec g = -g\hat y\): \(-m(-g)\,y = mgy\).

328. **Q:** Spring potential energy?
   **A:** \(U_k = \dfrac{k(\Delta l)^2}{2}\)
   **Why:** \(U = -\int F\,dx = \int kx\,dx\), with \(U = 0\) at the rest length.

329. **Q:** Mechanical energy?
   **A:** \(E = K + U\)
   **Why:** \(K\) is the energy of motion. \(U\) is energy stored in the position (height, spring stretch).

330. **Q:** When is mechanical energy conserved?
   **A:** When only conservative forces do work
   **Why:** Then the net work is \(-\Delta U\), and the work-energy theorem gives \(\Delta K + \Delta U = 0\).

331. **Q:** Energy with non-conservative forces (course sheet)?
   **A:** \(\Delta E = W_{\text{non-cons}}\)
   **Why:** Example: friction makes \(W \lt  0\), so \(E\) drops.

332. **Q:** Speed after falling \(h\) from rest (no air)?
   **A:** \(v = \sqrt{2gh}\)
   **Why:** \(mgh = \tfrac12 mv^2\). Mass cancels.

333. **Q:** Equilibrium points on a \(U(x)\) graph?
   **A:** Where \(\dfrac{dU}{dx} = 0\)
   **Why:** There \(F = -dU/dx = 0\).

334. **Q:** Stable vs unstable equilibrium on \(U(x)\)?
   **A:** Stable: minimum of \(U\). Unstable: maximum.
   **Why:** At a minimum, a small push creates a force back toward it.

335. **Q:** Where should you put \(U = 0\)?
   **A:** Anywhere you like
   **Why:** Only differences in \(U\) affect the physics.

336. **Q:** Gravitational potential energy of a system?
   **A:** \(U_g = -M\vec g\cdot\vec R_{cm}\) (= \(Mgh_{cm}\))
   **Why:** As if all the mass sat at the center of mass.

337. **Q:** Energy or Newton's laws: which one do you use?
   **A:** Energy for speeds at given positions; Newton when you need forces, accelerations or time
   **Why:** Energy conservation has no time in it, and it skips forces that do no work.

338. **Q:** Energy diagram \(U(x)\) with total energy \(E\): where are the turning points?
   **A:** Where \(U(x) = E\)
   **Why:** There \(K = E - U = 0\): the body stops for an instant and turns back.

339. **Q:** Energy diagram: where can a body with energy \(E\) be?
   **A:** Only where \(U(x) \le E\)
   **Why:** \(K = E - U\) can't be negative.

340. **Q:** 1D motion with energy conserved: how do you get the time to go from \(x_1\) to \(x_2\)?
   **A:** \(t = \displaystyle\int_{x_1}^{x_2}\frac{dx}{\sqrt{\frac{2}{m}\left(E - U(x)\right)}}\)
   **Why:** Solve \(E = \tfrac12m\dot x^2 + U(x)\) for \(\dot x = \frac{dx}{dt}\), then separate. Written for motion toward larger \(x\).

341. **Q:** Gravitational potential energy of \(m\) at distance \(r\) from a mass \(M\) (or outside a uniform sphere)?
   **A:** \(U = -\dfrac{GMm}{r}\), zero at \(r\to\infty\)
   **Why:** \(F_r = -\frac{dU}{dr} = -\frac{GMm}{r^2}\), attractive. \(U \lt 0\) because work is needed to pull the two apart.

342. **Q:** How is \(mgh\) related to \(-\dfrac{GMm}{r}\)?
   **A:** \(mgh\) is the first term of \(U(R + h) - U(R)\), valid for \(h \ll R\)
   **Why:** \(-\frac{GMm}{R+h} + \frac{GMm}{R} \approx \frac{GMm}{R^2}h = mgh\). For large heights use the full \(-\frac{GMm}{r}\).

343. **Q:** How do you find the escape speed from a planet's surface?
   **A:** Set the total energy to 0: \(\tfrac12mv^2 - \dfrac{GMm}{R} = 0\), so \(v = \sqrt{\dfrac{2GM}{R}}\)
   **Why:** That is just enough to reach \(r\to\infty\) with zero speed left. It ignores air and the planet's spin.

344. **Q:** Body sliding on the outside of a smooth sphere (radius \(R\)): how do you find where it leaves the surface?
   **A:** Set \(N = 0\) in \(mg\cos\theta - N = \dfrac{mv^2}{R}\), with \(v^2\) from energy conservation
   **Why:** \(\theta\) is measured from the top. Contact ends where the surface would have to pull the body instead of pushing it.

## 15 Collisions (ahead of lectures)

345. **Q:** Why is momentum conserved in a collision?
   **A:** Collision forces are internal and act briefly; external impulse during it is negligible

346. **Q:** Elastic collision?
   **A:** Kinetic energy is conserved too
   **Why:** Momentum is conserved as well. Example: billiard balls, to a good approximation.

347. **Q:** Inelastic collision?
   **A:** Kinetic energy is not conserved (some goes to heat, deformation)
   **Why:** Momentum is still conserved.

348. **Q:** Perfectly inelastic (bodies stick): final velocity?
   **A:** \(v_f = \dfrac{m_1v_1 + m_2v_2}{m_1 + m_2}\)
   **Why:** Momentum conservation with one common final velocity.

349. **Q:** 1D elastic, equal masses, one initially at rest?
   **A:** They swap velocities
   **Why:** Momentum gives \(v_1 = v_1' + v_2'\), and the reversed relative velocity gives \(v_2' - v_1' = v_1\). Together: \(v_1' = 0\), \(v_2' = v_1\).

350. **Q:** 1D elastic collision: what happens to the relative velocity?
   **A:** It reverses: \(v_2' - v_1' = -(v_2 - v_1)\)
   **Why:** It follows from momentum and energy conservation together. It holds only for elastic collisions.

351. **Q:** 1D elastic collision: which two equations do you solve?
   **A:** Momentum conservation, plus either energy conservation or "relative velocity reverses"
   **Why:** The relative-velocity rule is the energy equation already simplified. It's linear, so it's much easier to solve.

352. **Q:** A ball dropped from height \(h\) bounces back up to \(h'\). How do you get the floor's impulse?
   **A:** \(v = \sqrt{2gh}\) and \(v' = \sqrt{2gh'}\) from energy, then \(I = m(v + v')\), upward
   **Why:** The velocity reverses, so the speeds add. Gravity's impulse during the short contact is ignored.

353. **Q:** Elastic collision seen in the CM frame: what changes?
   **A:** Only the directions; each body keeps its speed
   **Why:** In the CM frame \(\vec p_1 = -\vec p_2\), before and after. Then energy conservation, \(\frac{p^2}{2m_1} + \frac{p^2}{2m_2}\) = const, keeps the same \(|\vec p|\).

354. **Q:** Elastic collision, equal masses, one at rest, NOT head-on: angle between the final velocities?
   **A:** \(90^\circ\)
   **Why:** Momentum: \(\vec v = \vec v_1' + \vec v_2'\). Energy: \(v^2 = v_1'^2 + v_2'^2\), which with the first holds only if \(\vec v_1'\cdot\vec v_2' = 0\).

355. **Q:** The most kinetic energy a collision can lose (no external force)?
   **A:** The kinetic energy relative to the CM, \(K_{int}\). It is all lost when the bodies stick
   **Why:** Momentum fixes \(\vec V_{cm}\), so \(\tfrac12MV_{cm}^2\) can't change. Only \(K_{int}\) can turn into heat.

356. **Q:** 1D elastic, target at rest, hit at speed \(v\): a very light body hits a very heavy one? A very heavy body hits a very light one?
   **A:** Light hits heavy: it bounces back at about \(-v\) / Heavy hits light: the light one flies off at about \(2v\)
   **Why:** The heavy body hardly changes speed. Relative to it, the light one just reverses its velocity (the relative velocity reverses).

## 16 Rotation kinematics (ahead of lectures)

357. **Q:** Angular velocity and angular acceleration (course sheet)?
   **A:** \(\omega = \dfrac{d\varphi}{dt},\quad \alpha = \dfrac{d\omega}{dt}\)

358. **Q:** Constant \(\alpha\): \(\varphi(t)\)?
   **A:** \(\varphi = \varphi_0 + \omega_0 t + \tfrac12\alpha t^2\)
   **Why:** Same form as \(x(t)\) with constant \(a\).

359. **Q:** Speed of a point at distance \(r\) from the axis (course sheet)?
   **A:** \(v = |\omega|\,r\)
   **Why:** The arc length is \(s = r\varphi\); differentiate with \(r\) fixed.

360. **Q:** Tangential acceleration on a circle (course sheet)?
   **A:** \(a_t = \alpha r\)
   **Why:** Differentiate \(v = \omega r\) with \(r\) fixed.

361. **Q:** Radial (centripetal) acceleration (course sheet)?
   **A:** \(a_r = \omega^2 r\)
   **Why:** It is \(\frac{v^2}{r}\) with \(v = \omega r\).

362. **Q:** Total acceleration size on a circle with changing speed?
   **A:** \(\sqrt{a_t^2 + a_r^2}\)
   **Why:** The two components are perpendicular.

363. **Q:** Direction of the angular velocity vector?
   **A:** Along the axis, by the right-hand rule
   **Why:** Fingers curl with the rotation; thumb points along \(\vec\omega\).

364. **Q:** Vector \(\vec A\) of fixed length rotating with angular velocity \(\vec\omega\): \(\dfrac{d\vec A}{dt}\)?
   **A:** \(\vec\omega\times\vec A\)
   **Why:** The tip moves on a circle around \(\vec\omega\), perpendicular to both. Example: \(\dot{\hat r} = \dot\theta\,\hat\theta\) is this with \(\vec\omega = \dot\theta\,\hat k\).

365. **Q:** Point of a body rotating about a fixed axis through the origin: velocity?
   **A:** \(\vec v = \vec\omega\times\vec r\)
   **Why:** Its size is \(\omega r\sin\phi\) (\(\phi\): angle between \(\vec\omega\) and \(\vec r\)), which is \(\omega\) times the distance from the axis. It points along the point's circle.

## 17 Torque and angular momentum (ahead of lectures)

366. **Q:** Torque (course sheet)?
   **A:** \(\vec\tau = \vec r\times\vec F\)
   **Why:** It measures how strongly a force turns a body about the point that \(\vec r\) is measured from.

367. **Q:** Size of torque?
   **A:** \(\tau = rF\sin\phi\) = force × lever arm
   **Why:** \(\phi\) = angle between \(\vec r\) and \(\vec F\). Lever arm = \(r\sin\phi\).

368. **Q:** When is the torque about a point zero?
   **A:** When \(\vec F\) is along \(\vec r\) (its line passes through the point), or \(\vec r = 0\)
   **Why:** Then the lever arm is zero: the force can't turn the body about that point.

369. **Q:** Angular momentum of a particle (course sheet)?
   **A:** \(\vec\ell = \vec r\times\vec p\)
   **Why:** The rotational version of momentum, about the point that \(\vec r\) is measured from.

370. **Q:** Do \(\vec\tau\) and \(\vec\ell\) depend on the choice of origin?
   **A:** Yes
   **Why:** Both use \(\vec r\), which is measured from that point.

371. **Q:** Rotational Newton's 2nd law (course sheet)?
   **A:** \(\dfrac{d\vec L}{dt} = \sum\vec\tau_{\text{ext}}\)
   **Why:** Torques from internal forces cancel (for central forces).

372. **Q:** When is angular momentum conserved?
   **A:** When the net external torque (about that point) is zero
   **Why:** From \(\frac{d\vec L}{dt} = \sum\vec\tau_{\text{ext}}\): zero torque means \(\vec L\) doesn't change.

373. **Q:** Particle moving in a straight line at constant velocity: \(\vec\ell\) about the origin?
   **A:** Constant (\(= mvd\), \(d\) = perpendicular distance to the line)
   **Why:** No force, so no torque.

374. **Q:** Rigid body about a fixed axis: angular momentum along the axis (course sheet)?
   **A:** \(L = I\omega\)
   **Why:** Like \(p = mv\): \(I\) plays the role of the mass and \(\omega\) of the velocity.

375. **Q:** Rigid body about a fixed axis: Newton's 2nd law (course sheet)?
   **A:** \(\sum\tau = I\alpha\)
   **Why:** Like \(F = ma\). It is \(\frac{dL}{dt} = \tau\) with \(L = I\omega\) and constant \(I\).

376. **Q:** Angular momentum of a system (course sheet)?
   **A:** \(\vec L = \vec L_{cm} + \vec L_{int}\), with \(\vec L_{cm} = M\vec R_{cm}\times\vec V_{cm}\)

377. **Q:** Skater pulls her arms in. What happens and why?
   **A:** Spins faster: \(I\) drops, and \(L = I\omega\) is conserved

378. **Q:** Conditions for a rigid body in static equilibrium?
   **A:** \(\sum\vec F = 0\) and \(\sum\vec\tau = 0\)
   **Why:** If \(\sum\vec F = 0\), the total torque is the same about every point, so pick any convenient point.

379. **Q:** Atwood machine whose pulley has moment of inertia \(I\) (rope doesn't slip): are the two tensions equal?
   **A:** No: \((T_1 - T_2)R = I\alpha\), with \(\alpha = \dfrac{a}{R}\)
   **Why:** The difference of the tensions gives the torque that spins the pulley up. Only a massless pulley (\(I = 0\)) has equal tensions.

380. **Q:** Torque of gravity on an extended body (uniform \(\vec g\))?
   **A:** \(\vec\tau = \vec R_{cm}\times M\vec g\): as if all the weight acted at the CM
   **Why:** \(\sum\vec r_j\times m_j\vec g = \left(\sum m_j\vec r_j\right)\times\vec g\). So gravity gives no torque about the CM itself.

381. **Q:** Angular impulse?
   **A:** \(\displaystyle\int\vec\tau\,dt = \Delta\vec L\)
   **Why:** Integrate \(\frac{d\vec L}{dt} = \vec\tau\) over time, just like \(\int\vec F\,dt = \Delta\vec p\).

382. **Q:** Power delivered by a torque on a body rotating about a fixed axis?
   **A:** \(P = \tau\omega\)
   **Why:** Only the tangential part \(F_t\) of a force at radius \(r\) does work: \(dW = F_tr\,d\theta = \tau\,d\theta\). Divide by \(dt\).

## 18 Rigid bodies (ahead of lectures)

383. **Q:** Moment of inertia (course sheet)?
   **A:** \(I = \sum_i m_i R_i^2\), \(R_i\) = distance from the AXIS
   **Why:** Distance from the axis, not from the origin.

384. **Q:** Units of \(I\)?
   **A:** \(\mathrm{kg\cdot m^2}\)
   **Why:** Mass times distance squared, from \(I = \sum m_iR_i^2\).

385. **Q:** Parallel-axis (Steiner) theorem?
   **A:** \(I_O = I_{cm} + Md^2\)
   **Why:** \(d\) = distance between the two parallel axes; one must pass through the center of mass.

386. **Q:** About which of many parallel axes is \(I\) smallest?
   **A:** The one through the center of mass
   **Why:** Steiner: any other axis adds \(Md^2 \gt  0\).

387. **Q:** Thin ring (hoop), axis through its center perpendicular to its plane?
   **A:** \(MR^2\)
   **Why:** All the mass is at distance \(R\).

388. **Q:** Uniform disk (or solid cylinder), axis through its center perpendicular to its face?
   **A:** \(\tfrac12 MR^2\)
   **Why:** Less than the ring's \(MR^2\), because most of the mass is closer to the axis than \(R\).

389. **Q:** Thin rod of length \(L\) about its center (perpendicular axis)?
   **A:** \(\tfrac{1}{12}ML^2\)

390. **Q:** Thin rod of length \(L\) about one end (perpendicular axis)?
   **A:** \(\tfrac13 ML^2\)
   **Why:** Steiner: \(\frac{1}{12}ML^2 + M(\frac{L}{2})^2\).

391. **Q:** Solid sphere about a diameter?
   **A:** \(\tfrac25 MR^2\)
   **Why:** Less than the shell's \(\tfrac23MR^2\): the mass is spread inward, closer to the axis.

392. **Q:** Thin spherical shell about a diameter?
   **A:** \(\tfrac23 MR^2\)

393. **Q:** Kinetic energy of a rigid body (course sheet)?
   **A:** \(K = \dfrac{MV_{cm}^2}{2} + \dfrac{I_{cm}\omega^2}{2}\)
   **Why:** Motion of the center of mass + rotation about it.

394. **Q:** Rolling without slipping: relation between \(v_{cm}\) and \(\omega\)?
   **A:** \(v_{cm} = \omega R\)
   **Why:** The contact point is momentarily at rest.

395. **Q:** Rolling without slipping: velocity of the contact point?
   **A:** 0
   **Why:** \(v_{cm} - \omega R = 0\).

396. **Q:** Rolling without slipping down a slope: how do you find the acceleration?
   **A:** Newton for the center of mass + torque about the center, linked by \(a = \alpha R\)
   **Why:** Friction appears in both equations; the rolling condition lets you eliminate it. Energy conservation also works.

397. **Q:** Race down a slope, rolling without slipping: hoop vs solid disk. Who wins?
   **A:** The disk
   **Why:** Smaller \(I/(MR^2)\) (½ vs 1), so less energy goes into spinning.

398. **Q:** Does static friction do work on a body rolling without slipping?
   **A:** No
   **Why:** It acts at the contact point, which isn't moving.

399. **Q:** Moment of inertia of a continuous body?
   **A:** \(I = \displaystyle\int r_\perp^2\,dm\), with \(r_\perp\) = distance from the axis
   **Why:** The sum \(\sum m_iR_i^2\) with the mass spread out. Write \(dm\) the same way as for the center of mass.

400. **Q:** Perpendicular-axis theorem (flat body in the \(xy\) plane)?
   **A:** \(I_z = I_x + I_y\)
   **Why:** For each piece, distance\(^2\) from the \(z\) axis is \(x^2 + y^2\). Only for flat bodies; example: a disk has \(I_x = \frac14MR^2\).

401. **Q:** Physical pendulum (a body swinging about a fixed pivot), small angles: \(\omega\)?
   **A:** \(\omega = \sqrt{\dfrac{Mgl}{I}}\)
   **Why:** \(l\): pivot to CM; \(I\): about the pivot. Gravity's torque \(-Mgl\sin\theta \approx -Mgl\theta\) gives SHM.

402. **Q:** Is \(\vec L\) always parallel to \(\vec\omega\)?
   **A:** No: only when the body spins about a principal axis (e.g. a symmetry axis)
   **Why:** In general \(L_i = I_{ij}\omega_j\). A rod tilted to its rotation axis has \(\vec L\) tilted too, and needs a torque to keep turning.

403. **Q:** Gyroscope with a fast spin \(L_s = I_s\omega_s\), CM a distance \(l\) from the pivot, axle horizontal: precession rate?
   **A:** \(\Omega = \dfrac{\tau}{L_s} = \dfrac{Mgl}{I_s\omega_s}\)
   **Why:** The torque is horizontal and perpendicular to \(\vec L_s\), so it only swings \(\vec L_s\) around: \(\tau = \Omega L_s\). Valid when the spin is fast (\(\Omega \ll \omega_s\)).

## 19 Non-inertial frames (K&K ch. 9)

404. **Q:** Frame accelerating at \(\vec A\) (not rotating) relative to an inertial frame: Newton's 2nd law written in it?
   **A:** \(m\vec a\,' = \vec F - m\vec A\)
   **Why:** \(\vec a = \vec a\,' + \vec A\), and \(\vec F = m\vec a\) holds only in the inertial frame. \(\vec F\) is the sum of the real forces.

405. **Q:** Fictitious (inertial) force in a frame accelerating at \(\vec A\)?
   **A:** \(\vec F_{\text{fict}} = -m\vec A\), on every body, opposite to the frame's acceleration
   **Why:** No other body exerts it, so it has no 3rd-law partner. Add it to the real forces only when you work in the accelerating frame.

406. **Q:** Effective gravity in a frame accelerating at \(\vec A\)?
   **A:** \(\vec g_{\text{eff}} = \vec g - \vec A\)
   **Why:** Weight plus the fictitious force: \(m\vec g - m\vec A = m\vec g_{\text{eff}}\). A plumb line or a hanging pendulum lines up with \(\vec g_{\text{eff}}\).

407. **Q:** Pendulum of length \(L\) in a car with constant HORIZONTAL acceleration \(A\): period of small swings?
   **A:** \(T = 2\pi\sqrt{\dfrac{L}{g_{\text{eff}}}}\), with \(g_{\text{eff}} = \sqrt{g^2 + A^2}\)
   **Why:** In the car's frame, \(\vec g\) is replaced by \(\vec g_{\text{eff}} = \vec g - \vec A\), and the pendulum swings about the tilted direction of \(\vec g_{\text{eff}}\).

408. **Q:** Principle of equivalence?
   **A:** Locally, a uniform gravitational field can't be told apart from an accelerating frame
   **Why:** It works because gravitational mass equals inertial mass: weight \(m\vec g\) and the fictitious force \(-m\vec A\) are proportional to the same \(m\).

409. **Q:** Any vector \(\vec A\), seen from a frame rotating at \(\vec\Omega\): how do its rates of change in the two frames relate?
   **A:** \(\left(\dfrac{d\vec A}{dt}\right)_{\text{in}} =\) / \(\left(\dfrac{d\vec A}{dt}\right)_{\text{rot}} + \vec\Omega\times\vec A\)
   **Why:** Even a vector fixed in the rotating frame changes as seen from outside, at the rate \(\vec\Omega\times\vec A\). "in" = inertial, "rot" = rotating.

410. **Q:** Velocity of a body: inertial frame vs a frame rotating at \(\vec\Omega\) (same origin)?
   **A:** \(\vec v_{\text{in}} = \vec v_{\text{rot}} + \vec\Omega\times\vec r\)
   **Why:** Apply the rule for rates of change in a rotating frame to \(\vec r\).

411. **Q:** Acceleration: inertial frame vs a frame rotating at a constant \(\vec\Omega\)?
   **A:** \(\vec a_{\text{in}} = \vec a_{\text{rot}} + 2\vec\Omega\times\vec v_{\text{rot}}\) / \(+\ \vec\Omega\times(\vec\Omega\times\vec r)\)
   **Why:** Apply the derivative rule twice. \(\vec\Omega\times\vec v_{\text{rot}}\) appears twice: once from differentiating \(\vec v_{\text{rot}}\), once from differentiating \(\vec\Omega\times\vec r\).

412. **Q:** Newton's 2nd law in a frame rotating at a constant \(\vec\Omega\)?
   **A:** \(m\vec a_{\text{rot}} = \vec F - 2m\vec\Omega\times\vec v_{\text{rot}}\) / \(-\ m\vec\Omega\times(\vec\Omega\times\vec r)\)
   **Why:** Put \(m\vec a_{\text{in}} = \vec F\) into the acceleration rule. The two extra terms are the Coriolis force and the centrifugal force.

413. **Q:** Centrifugal force in a frame rotating at \(\vec\Omega\): formula, size and direction?
   **A:** \(-m\vec\Omega\times(\vec\Omega\times\vec r)\): size \(m\Omega^2 r_\perp\), pointing straight away from the axis
   **Why:** \(r_\perp\) is the distance from the rotation axis. It is the outward push you feel in a turning car, described in the car's frame.

414. **Q:** Coriolis force: formula, and which bodies feel it?
   **A:** \(-2m\vec\Omega\times\vec v_{\text{rot}}\): only bodies that move in the rotating frame
   **Why:** It is perpendicular to \(\vec v_{\text{rot}}\), so it does no work, it only bends the path. It is also zero for motion parallel to \(\vec\Omega\).

415. **Q:** A body at rest in an inertial frame, at distance \(r\) from the axis of a frame rotating at \(\Omega\): in the rotating frame, what gives it the inward force for its circle?
   **A:** Centrifugal \(m\Omega^2 r\) outward plus Coriolis \(2m\Omega^2 r\) inward: net \(m\Omega^2 r\) inward
   **Why:** In the rotating frame it goes around a circle at speed \(\Omega r\), so it needs a net inward \(m\Omega^2 r\). No real force acts on it at all.

416. **Q:** Water in a bucket spinning at a constant \(\Omega\) about its vertical axis: shape of the surface?
   **A:** A parabola: \(z = \dfrac{\Omega^2 r^2}{2g}\) above the height at the center
   **Why:** In the rotating frame the water is at rest, so its surface is perpendicular to \(\vec g_{\text{eff}}\), which has an outward part \(\Omega^2 r\). The slope is \(\frac{dz}{dr} = \frac{\Omega^2 r}{g}\).

417. **Q:** Rotating Earth: how does the centrifugal force change the measured \(g\) at the equator? At the poles?
   **A:** Equator: smaller by \(\Omega^2 R\) (about 0.3%) / Poles: no change
   **Why:** The centrifugal force, \(m\Omega^2 r_\perp\), is largest at the equator, where it points straight up, and zero on the axis.

418. **Q:** Northern hemisphere: which way does the Coriolis force deflect a body moving horizontally?
   **A:** To the right of its motion (to the left in the southern hemisphere)
   **Why:** Only the vertical part of \(\vec\Omega\) gives a horizontal force on horizontal motion, and it points up in the north. The horizontal part of \(\vec\Omega\) gives only a small up-or-down force.

419. **Q:** Foucault pendulum at latitude \(\lambda\): how fast does its swing plane turn?
   **A:** At \(\Omega\sin\lambda\): one full turn a day at a pole, no turning at the equator
   **Why:** Only the vertical part of Earth's rotation, \(\Omega\sin\lambda\), bends the swing sideways (through the Coriolis force).

420. **Q:** Why does the Moon raise TWO tidal bulges, one facing it and one on the opposite side?
   **A:** Tides come from the DIFFERENCE between the Moon's pull at each point and at Earth's center
   **Why:** The whole Earth falls toward the Moon. The near side is pulled more than the center and the far side less, so both sides stretch away from the center.

## 20 Central forces and orbits (K&K ch. 10) (ahead of lectures)

421. **Q:** Two bodies that interact only with each other: how do you reduce it to a one-body problem?
   **A:** Relative coordinate \(\vec r = \vec r_1 - \vec r_2\): \(\mu\ddot{\vec r} = \vec F\), with \(\mu = \dfrac{m_1m_2}{m_1 + m_2}\)
   **Why:** \(\vec F\) is the force on body 1 from body 2, and \(\mu\) is called the reduced mass. The CM moves at constant velocity, so only \(\vec r\) needs solving.

422. **Q:** Reduced mass when one body is much heavier, \(m_2 \gg m_1\)?
   **A:** \(\mu \approx m_1\), slightly less
   **Why:** \(\mu = \frac{m_1}{1 + m_1/m_2}\). That's why a planet can be treated as orbiting a fixed Sun.

423. **Q:** Central force \(f(r)\hat r\): which two quantities are conserved?
   **A:** Angular momentum \(\vec L\) about the force center, and the energy \(E\)
   **Why:** \(\vec r\times f(r)\hat r = 0\): no torque about the center. And \(f(r)\hat r\) is conservative, with \(U(r) = -\int f(r)\,dr\).

424. **Q:** Why does motion under a central force stay in one plane?
   **A:** \(\vec L = \vec r\times\vec p\) is constant, and \(\vec r\) is always perpendicular to it
   **Why:** So the body never leaves the plane through the force center perpendicular to \(\vec L\).

425. **Q:** Energy of a central-force orbit written with \(r\) and \(\dot r\) only?
   **A:** \(E = \tfrac12\mu\dot r^2 + \dfrac{L^2}{2\mu r^2} + U(r)\)
   **Why:** The kinetic energy is \(\frac12\mu(\dot r^2 + r^2\dot\theta^2)\), and \(\dot\theta = \frac{L}{\mu r^2}\). So the sideways part becomes a function of \(r\) alone.

426. **Q:** Effective potential \(U_{\text{eff}}(r)\) of a central-force problem?
   **A:** \(U_{\text{eff}} = U(r) + \dfrac{L^2}{2\mu r^2}\)
   **Why:** With it the radial motion is a 1D problem: \(E = \frac12\mu\dot r^2 + U_{\text{eff}}(r)\). The \(\frac{L^2}{2\mu r^2}\) term (the centrifugal barrier) keeps an orbit with \(L \neq 0\) away from \(r = 0\).

427. **Q:** Orbit with energy \(E\): how do you find its nearest and farthest distances?
   **A:** They are the turning points, where \(U_{\text{eff}}(r) = E\)
   **Why:** There \(\dot r = 0\), so the velocity is purely sideways. Between them the orbit is allowed, where \(U_{\text{eff}} \le E\).

428. **Q:** Circular orbit of radius \(r_0\): condition on \(U_{\text{eff}}\)?
   **A:** \(U_{\text{eff}}'(r_0) = 0\) and \(E = U_{\text{eff}}(r_0)\); stable if \(r_0\) is a minimum
   **Why:** \(\dot r\) must stay 0, which needs zero radial "force" \(-U_{\text{eff}}'\). At a minimum a small push only makes \(r\) oscillate.

429. **Q:** Speed of a circular orbit of radius \(r\) around a mass \(M\) (with \(M \gg m\))?
   **A:** \(v = \sqrt{\dfrac{GM}{r}}\)
   **Why:** Gravity supplies the centripetal force: \(\frac{GMm}{r^2} = \frac{mv^2}{r}\). The mass \(m\) cancels.

430. **Q:** Circular orbit under gravity: kinetic, potential and total energy?
   **A:** \(K = \dfrac{GMm}{2r}\), \(U = -\dfrac{GMm}{r}\), \(E = -\dfrac{GMm}{2r}\)
   **Why:** So \(K = -\frac12 U\) and \(E = -K\). A bound orbit has negative total energy.

431. **Q:** Orbit under gravity: what decides whether it is an ellipse, a parabola or a hyperbola?
   **A:** The energy: \(E \lt 0\) ellipse (a circle at the bottom of \(U_{\text{eff}}\)), \(E = 0\) parabola, \(E \gt 0\) hyperbola
   **Why:** With \(E \lt 0\) the body is trapped between two turning points. With \(E \ge 0\) there is no far turning point, so it escapes.

432. **Q:** Kepler orbit (\(U = -\dfrac{k}{r}\)): equation of the orbit?
   **A:** \(r = \dfrac{r_0}{1 + \epsilon\cos\theta}\), with \(r_0 = \dfrac{L^2}{\mu k}\) and \(\theta\) measured from the nearest point
   **Why:** K&K writes \(1 - \epsilon\cos\theta\): the same orbit with \(\theta\) measured from the far point instead. For gravity, \(k = GMm\).

433. **Q:** Kepler orbit: eccentricity \(\epsilon\) in terms of the energy and angular momentum?
   **A:** \(\epsilon = \sqrt{1 + \dfrac{2EL^2}{\mu k^2}}\)
   **Why:** It comes from the two turning points of \(U_{\text{eff}}\). The lowest allowed \(E\) for a given \(L\), the bottom of \(U_{\text{eff}}\), gives \(\epsilon = 0\): a circle.

434. **Q:** Kepler's first law?
   **A:** Planets move on ellipses with the Sun at one focus
   **Why:** It is the bound (\(E \lt 0\)) solution for a \(\frac{1}{r^2}\) force. Strictly, the Sun also moves a little around the common CM.

435. **Q:** Kepler's second law, and why it holds?
   **A:** Equal areas in equal times: \(\dfrac{dA}{dt} = \dfrac{L}{2\mu}\), a constant
   **Why:** In a time \(dt\) the radius sweeps a thin triangle of area \(\frac12 r^2\,d\theta\), and \(r^2\dot\theta = \frac{L}{\mu}\). It holds for ANY central force.

436. **Q:** Kepler's third law?
   **A:** \(T^2 = \dfrac{4\pi^2}{G(M + m)}\,a^3\), \(a\) = semi-major axis
   **Why:** For \(m \ll M\) it's \(T^2 \propto a^3\) with the same constant for every planet. Quick check with a circle: \(v = \frac{2\pi a}{T} = \sqrt{\frac{GM}{a}}\).

437. **Q:** Energy of an elliptical orbit with semi-major axis \(a\) (gravity, \(m \ll M\))?
   **A:** \(E = -\dfrac{GMm}{2a}\)
   **Why:** It depends only on \(a\), not on how stretched the ellipse is. For a circle \(a = r\), giving \(-\frac{GMm}{2r}\).

438. **Q:** Ellipse with nearest and farthest distances \(r_{\min}\), \(r_{\max}\) from the focus: semi-major axis?
   **A:** \(a = \dfrac{r_{\min} + r_{\max}}{2}\)
   **Why:** The major axis runs from the nearest point to the farthest one, passing through the focus.

439. **Q:** Orbit: how do the speeds at the nearest and farthest points compare?
   **A:** \(r_{\min}v_{\max} = r_{\max}v_{\min}\)
   **Why:** At both points \(\vec v\perp\vec r\), so there \(L = \mu r v\), and \(L\) is conserved.

440. **Q:** Small radial oscillations about a circular orbit at \(r_0\): their frequency?
   **A:** \(\omega_r = \sqrt{\dfrac{U_{\text{eff}}''(r_0)}{\mu}}\)
   **Why:** The radial motion is 1D motion in \(U_{\text{eff}}\), so the small-oscillation rule applies at its minimum. For gravity \(\omega_r\) equals the orbital \(\dot\theta\), so the slightly perturbed orbit closes: an ellipse.

441. **Q:** Satellite in a circular orbit fires its engine briefly forward (speeding up): what happens to the orbit?
   **A:** It becomes an ellipse whose nearest point is where the engine fired; \(E\) and \(a\) grow
   **Why:** Right after the burn \(\vec v\) is still perpendicular to \(\vec r\), so that point is a turning point. With more than circular speed, it is the nearest one.

## 21 Harmonic motion (ahead of lectures)

442. **Q:** Equation of simple harmonic motion (course sheet)?
   **A:** \(m\ddot x = -kx\), with \(\omega^2 = k/m\)
   **Why:** A restoring force proportional to the displacement: it always pushes back toward \(x = 0\).

443. **Q:** General solution of SHM (course sheet)?
   **A:** \(x = A\cos(\omega t + \phi)\)
   **Why:** Check: differentiating \(\cos\) twice gives \(\ddot x = -\omega^2 x\).

444. **Q:** What fixes \(A\) and \(\phi\) in SHM?
   **A:** The initial conditions (\(x_0\) and \(v_0\))
   **Why:** Second-order equation, so two constants.

445. **Q:** Does the period of SHM depend on the amplitude?
   **A:** No
   **Why:** \(\omega = \sqrt{k/m}\) has no \(A\) in it.

446. **Q:** SHM: maximum speed?
   **A:** \(A\omega\)
   **Why:** \(v = -A\omega\sin(\omega t + \phi)\).

447. **Q:** SHM: maximum acceleration?
   **A:** \(A\omega^2\)
   **Why:** \(a = -\omega^2 x\), largest at \(x = \pm A\).

448. **Q:** SHM: where is the speed largest?
   **A:** At the equilibrium point (\(x = 0\))
   **Why:** There all the energy is kinetic.

449. **Q:** Total energy of SHM?
   **A:** \(E = \tfrac12 kA^2\)
   **Why:** At \(x = A\) the speed is 0, so all energy is spring energy.

450. **Q:** Small oscillations around a minimum \(x_c\) of \(U(x)\) (course sheet): effective \(k\)?
   **A:** \(k = \left.\dfrac{d^2U}{dx^2}\right|_{x_c}\)
   **Why:** Taylor: \(U \approx U(x_c) + \tfrac12 U''(x_c)(x - x_c)^2\), since \(U'(x_c) = 0\).

451. **Q:** Simple pendulum (small angles): \(\omega\)?
   **A:** \(\omega = \sqrt{g/L}\)
   **Why:** \(\sin\theta\approx\theta\) turns the equation into SHM. Mass cancels.

452. **Q:** How do you find the oscillation frequency of any system?
   **A:** Bring its equation of motion to the form \(\ddot x = -\omega^2 x\) + constant; read off \(\omega\)
   **Why:** \(\omega\) is the square root of the coefficient of \(x\). A constant term only shifts the equilibrium point.

453. **Q:** Normal mode of coupled oscillators?
   **A:** A motion where every part oscillates at the same frequency, with fixed amplitude ratios
   **Why:** Any motion of the system is a sum of its normal modes. \(N\) coupled coordinates give \(N\) modes.

454. **Q:** Two equal masses \(m\) between two walls, joined in a line by three equal springs \(k\): the normal modes?
   **A:** In phase: \(\omega = \sqrt{k/m}\) / Opposite: \(\omega = \sqrt{3k/m}\)
   **Why:** In phase, the middle spring never stretches. Moving oppositely, each mass feels its outer spring plus the middle one stretched twice as much.

455. **Q:** Quality factor \(Q\) of a lightly damped oscillator, \(m\ddot x = -kx - b\dot x\)?
   **A:** \(Q = \dfrac{\omega_0 m}{b}\), with \(\omega_0 = \sqrt{k/m}\)
   **Why:** \(Q \approx 2\pi\times\) (stored energy) / (energy lost per cycle). Large \(Q\): many swings before it dies out, and a sharp resonance.

456. **Q:** Lightly damped oscillator (\(m\ddot x = -kx - b\dot x\)): how does its energy decay?
   **A:** \(E \propto e^{-bt/m}\)
   **Why:** The amplitude decays like \(e^{-bt/2m}\), and the energy goes as the amplitude squared.

457. **Q:** Pendulum of length \(L\) at angle \(\theta\): height above the lowest point, and its small-angle form?
   **A:** \(h = L(1 - \cos\theta) \approx \tfrac12 L\theta^2\)
   **Why:** \(\cos\theta \approx 1 - \frac{\theta^2}{2}\). So \(U \approx \frac12 mgL\,\theta^2\), the shape of a spring's potential, which is why small swings are SHM.

## 22 Special relativity (ahead of lectures)

458. **Q:** The two postulates of special relativity?
   **A:** Physics laws are the same in all inertial frames; \(c\) is the same in all inertial frames

459. **Q:** \(\gamma\) (course sheet)?
   **A:** \(\gamma = \dfrac{1}{\sqrt{1 - v^2/c^2}}\)

460. **Q:** Range of \(\gamma\)?
   **A:** \(\gamma \ge 1\); \(\gamma \to 1\) when \(v \ll c\)
   **Why:** \(v \lt c\), so the square root is at most 1 and its inverse is at least 1.

461. **Q:** Lorentz transformation for \(x'\) (boost along \(x\))?
   **A:** \(x' = \gamma(x - vt)\)
   **Why:** The ordinary \(x - vt\), multiplied by \(\gamma\). For \(v \ll c\), \(\gamma \to 1\) and the ordinary rule is back.

462. **Q:** Lorentz transformation for \(t'\) (boost along \(x\))?
   **A:** \(t' = \gamma\left(t - \dfrac{vx}{c^2}\right)\)

463. **Q:** Boost along \(x\): what happens to \(y\) and \(z\)?
   **A:** Unchanged: \(y' = y,\ z' = z\)
   **Why:** There is no relative motion along those directions.

464. **Q:** Spacetime interval, this course's sign convention?
   **A:** \(ds^2 = -c^2dt^2\) \(+\,dx^2 + dy^2 + dz^2\)
   **Why:** Note the minus on the time part. Some books use the opposite signs.

465. **Q:** Is \(ds^2\) the same in all inertial frames?
   **A:** Yes, it's invariant

466. **Q:** In this course's convention, a timelike interval (\(|dx| \lt  c\,dt\)) has \(ds^2\)?
   **A:** Negative
   **Why:** The \(-c^2dt^2\) term is the bigger one.

467. **Q:** Proper time \(\tau\)?
   **A:** Time between two events in the frame where they happen at the same place
   **Why:** For example, time read on a clock moving with the object.

468. **Q:** Time dilation?
   **A:** \(\Delta t = \gamma\,\Delta\tau\)
   **Why:** A moving clock runs slow: the frame where it moves measures more time.

469. **Q:** Length contraction?
   **A:** \(L = \dfrac{L_0}{\gamma}\)
   **Why:** \(L_0\) = proper length, measured in the object's rest frame. Only the length along the motion shrinks.

470. **Q:** Why aren't simultaneous events always simultaneous in another frame?
   **A:** \(t' = \gamma(t - vx/c^2)\) depends on \(x\)
   **Why:** Same \(t\) at different \(x\) gives different \(t'\).

471. **Q:** Relativistic velocity addition (course sheet), \(x\) component?
   **A:** \(V_x' = \dfrac{V_x - v}{1 - V_xv/c^2}\)

472. **Q:** Relativistic velocity addition (course sheet), \(y\) component?
   **A:** \(V_y' = \dfrac{V_y}{\gamma\left(1 - V_xv/c^2\right)}\)
   **Why:** \(y' = y\), but time transforms.

473. **Q:** Velocity addition: what if \(V_x = c\)?
   **A:** \(V_x' = c\) too
   **Why:** Light has the same speed in every frame.

474. **Q:** Velocity addition when all speeds \(\ll c\)?
   **A:** \(V_x' \approx V_x - v\) (the ordinary rule)
   **Why:** The \(V_xv/c^2\) term is tiny.

475. **Q:** Relativistic momentum?
   **A:** \(\vec p = \gamma m\vec v\)
   **Why:** For \(v \ll c\), \(\gamma \to 1\) and it becomes the ordinary \(m\vec v\).

476. **Q:** Relativistic energy?
   **A:** \(E = \gamma mc^2\); rest energy \(mc^2\)
   **Why:** Even at rest (\(\gamma = 1\)) a body has the energy \(mc^2\).

477. **Q:** 4-momentum (course sheet)?
   **A:** \(P^\mu = \left(\dfrac{E}{c},\ \vec P\right)\) / \(= (\gamma mc,\ \gamma m\vec V)\)

478. **Q:** Square of the 4-momentum, this course's convention?
   **A:** \(P^2 = -\dfrac{E^2}{c^2} + \vec P^2 = -m^2c^2\)

479. **Q:** Energy-momentum relation?
   **A:** \(E^2 = (pc)^2 + (mc^2)^2\)
   **Why:** Same as \(P^2 = -m^2c^2\), multiplied by \(-c^2\).

480. **Q:** Energy of a massless particle (like light)?
   **A:** \(E = pc\)
   **Why:** Set \(m = 0\) in \(E^2 = (pc)^2 + (mc^2)^2\).

481. **Q:** Relativistic kinetic energy?
   **A:** \(K = (\gamma - 1)mc^2\)
   **Why:** For \(v \ll c\) it becomes \(\tfrac12 mv^2\).

482. **Q:** Relativistic Doppler effect: source and observer approaching at speed \(v\) (\(\beta = v/c\))?
   **A:** \(f = f_0\sqrt{\dfrac{1 + \beta}{1 - \beta}}\) (higher)
   **Why:** \(f_0\) is the frequency in the source's own frame; moving apart, change \(\beta\) to \(-\beta\) (lower). Unlike sound, only the relative speed matters.

483. **Q:** Invariant mass \(M\) of a system of particles?
   **A:** \(M^2c^4 = \left(\sum E\right)^2 - \left(\sum\vec p\right)^2c^2\), the same in every frame
   **Why:** It is minus \(c^2\) times the square of the total 4-momentum. In the CM frame \(\sum\vec p = 0\), so there \(Mc^2\) is the total energy.

484. **Q:** Is a system's rest mass the sum of its particles' rest masses?
   **A:** No. Total energy and momentum are conserved, not the sum of rest masses
   **Why:** Two photons moving apart have \(M \gt 0\) though each has \(m = 0\). The particles' kinetic energy counts toward \(M\).

485. **Q:** Relativistic Newton's 2nd law: is \(\vec F = m\vec a\)?
   **A:** No: \(\vec F = \dfrac{d\vec p}{dt}\), with \(\vec p = \gamma m\vec v\)
   **Why:** \(\gamma\) changes with the speed, so in general \(\vec F\) is not even parallel to \(\vec a\).

## 23 Formula sheet terms (Hebrew)

486. **Q:** מהירות רגעית
   **A:** instantaneous velocity

487. **Q:** תאוצה רגעית
   **A:** instantaneous acceleration

488. **Q:** כוח הכבידה
   **A:** gravitational force (weight)

489. **Q:** כוח הקפיץ
   **A:** spring force

490. **Q:** כוח חיכוך סטטי / קינטי
   **A:** static / kinetic friction

491. **Q:** מתקף
   **A:** impulse

492. **Q:** תנע
   **A:** momentum

493. **Q:** הספק
   **A:** power

494. **Q:** עבודה
   **A:** work

495. **Q:** משפט עבודה-אנרגיה
   **A:** work-energy theorem

496. **Q:** אנרגיה מכנית
   **A:** mechanical energy

497. **Q:** כוחות לא משמרים
   **A:** non-conservative forces

498. **Q:** מרכז המסה
   **A:** center of mass

499. **Q:** זווית הסיבוב, מהירות זוויתית, תאוצה זוויתית
   **A:** rotation angle, angular velocity, angular acceleration

500. **Q:** תנועה הרמונית פשוטה
   **A:** simple harmonic motion

501. **Q:** תנע זוויתי
   **A:** angular momentum

502. **Q:** מומנט פיתול (מומנט כוח)
   **A:** torque

503. **Q:** מומנט התמד
   **A:** moment of inertia

504. **Q:** משפט שטיינר
   **A:** parallel-axis (Steiner) theorem

505. **Q:** גוף קשיח
   **A:** rigid body

506. **Q:** אלמנט אורך במרחב-זמן
   **A:** spacetime interval (ds²)

507. **Q:** טרנספורמציות לורנץ
   **A:** Lorentz transformations

508. **Q:** חיבור מהירויות
   **A:** velocity addition

509. **Q:** וקטור תנע-אנרגיה יחסותי
   **A:** relativistic 4-momentum
