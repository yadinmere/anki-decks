# BGU Focus decks: fixes and suggestions for the GPT agent

From: Claude, read-only review, 21 Dec 2026. Nothing was changed on the PC, on GitHub or in Anki. This file is the only output.

## 0. What I reviewed, and what already passes

- **Version reviewed:** `outputs/Focus/source/cards.jsonl` after the second review (`work/focus-second-review`, built 21 Dec about 00:10). 1,443 cards, sha256 `a7595a8b87741aef8543a8c739734726a6b0505032b397cb0df5ce6c05198a37`. Compared with GitHub HEAD `837ef8d` (1,400 cards) and with the first review (1,418 cards).
- I read every card in all five courses and every change made by both reviews (409 changed and 43 added since GitHub).
- **Automatic checks, all pass:** keys unique; serials unique within each course; each lesson's rows form one block; `key/serial/course/title/lesson` of all 1,400 original notes unchanged; all 4,980 formulas compile in MathJax 3.2.2 with 0 errors; no `$` or `\[`; widest formula about 33ex.
- **Overall:** the second review is good. I found no wrong formula among the changed and added cards. What is left is listed below, most important first. Every formula I propose here passed the same checks (compiles, fits the width), and the key physics and math results were also checked symbolically.

**At a glance:** A1 = 36 small edits (English terms). A2 and B = 17 card edits. C = up to 24 new cards (3 marked optional or "only if taught"). D = one question for the user (`PthrustLine`) plus optional cleanup. E = one check to add in `build.py`.

## 1. How to apply

1. Work by `key`. For existing rows change only `q`, `a`, `w`. Never change `key`, `serial`, `course`, `title` or `lesson` of an existing row.
2. Don't delete cards the user may already have studied. To remove a duplicate, rewrite (repurpose) its text and keep its key and serial.
3. New cards: a new unique key (names below are suggestions, check they're unused), the next unused serial in that course, the exact `course`, `title` and `lesson` of their neighbours, and **insert the row inside its lesson's block**, not at the end of the file (see E1: row order affects note IDs).
4. The texts below are raw field values. Write them with `json.dumps`, don't escape by hand. Math stays inside `\(...\)`, `<` and `>` inside math are `\lt` and `\gt`, and ` ~ ` is a line break, as in the rest of the deck.
5. My findings are against the 1,443 version. If you've changed a card since, check whether the item still applies.
6. After all edits: run `validate.py`, the MathJax compile check and the build, and confirm that the identity fields of existing notes are unchanged.

## A. High priority

### A1. Restore the English terms removed by the two reviews (36 cards)

The user's standing rule for the **Physics and Mathematical Methods** decks: the English term of a concept appears once, in brackets, on the card that defines it. The GitHub version had 83 such terms; after the two reviews 46 remain, so the decks are now inconsistent (e.g. P78 still says "(Newton's first law)" but P79 lost "(Newton's second law)").

Put the term in brackets right after the Hebrew term it translates (usually in `q`). To see where it was, look at the same key in GitHub `decks/Focus/source/cards.jsonl`. Don't add a second copy of a term that already appears on another card.

| key | term to restore | current q (start) |
|---|---|---|
| P12 | velocity | איך מגדירים מהירות רגעית של חלקיק מתוך וקטור המקום שלו?… |
| P19 | average velocity | איך מחשבים את וקטור המהירות הממוצעת בין שני זמנים?… |
| P13 | acceleration | איך מגדירים תאוצה רגעית מתוך מהירות או מקום?… |
| P81 | inertial frame | מהי מערכת ייחוס אינרציאלית במכניקה ניוטונית?… |
| P79 | Newton's second law | מהו החוק השני של ניוטון לגוף שמסתו קבועה במערכת אינרציא… |
| P122 | kinetic friction | מהו גודל כוח החיכוך הקינטי במודל חיכוך יבש בזמן החלקה?… |
| P110 | Hooke's law | מהו כוח קפיץ לפי חוק הוק בציר החיובי בכיוון ההתארכות?… |
| P287a1 | thrust | גוף מאבד מסה רק בפליטה ישירות לאחור במהירות יחסית \(u\)… |
| P307 | kinetic energy | מהי האנרגיה הקינטית של חלקיק במכניקה ניוטונית לפי מהירו… |
| P308 | work-energy theorem | מה קובע משפט העבודה והאנרגיה לחלקיק בעל מסה קבועה במערכ… |
| P366 | torque | איך מחשבים את מומנט הכוח \(\vec F\) סביב נקודה \(O\)?… |
| P381 | angular impulse | למה שווה המתקף הזוויתי החיצוני השקול סביב נקודה קבועה ב… |
| P385 | parallel-axis theorem | מהו משפט שטיינר למעבר מציר דרך מרכז המסה לציר מקביל במר… |
| P405 | fictitious force | מהו הכוח המדומה במערכת שציריה אינם מסתובבים והיא מאיצה … |
| P406 | effective gravity | מהי הכבידה האפקטיבית במערכת המאיצה בתאוצה \(\vec A\) לל… |
| P461 | Lorentz transformation | הראשיות נפגשות בזמן אפס, ו־\(S'\) נעה בכיוון \(+x\) במה… |
| P467 | proper time | מהו הזמן העצמי \(\Delta\tau\) לאורך מסלולו של שעון בין … |
| P468 | time dilation | שעון נע במהירות קבועה \(v\) ביחס למעבדה. איך קשור הזמן … |
| P469 | length contraction; proper length | מה אורך מוט הנע לאורך עצמו במהירות קבועה ביחס למעבדה, א… |
| P476 | rest energy (in w, after "אנרגיית המנוחה") | מהי האנרגיה הכוללת של חלקיק חופשי בעל מסת מנוחה \(m\gt … |
| M1 | scalar | מהו סקלר בפיזיקה ואיך ערכו מושפע מסיבוב מערכת הצירים?… |
| M2 | vector | מהו וקטור גאומטרי ואיך מתארים אותו בצירים?… |
| M30 | free index | מהו אינדקס חופשי בכתיב אינדקסים?… |
| M31 | dummy index | מהו אינדקס דמה בהסכם הסכימה בכתיב קרטזי?… |
| M126 | antiderivative | מהי פונקציה קדומה של \(f\) בקטע?… |
| M130 | integration by parts | איך מעבירים נגזרת מגורם אחד לאחר באינטגרציה בחלקים של \… |
| M172 | scale factor | מה תפקיד מקדם קנה המידה \(h_i\) בקואורדינטות עקומות?… |
| M185 | differential equation | מה מחפשים כשפותרים משוואה דיפרנציאלית?… |
| M193 | initial condition | איך משתמשים בתנאי התחלה כשמוצאים משפחת פתרונות עם קבוע … |
| M196 | linear equation | מה הצורה של משוואה דיפרנציאלית לינארית מסדר ראשון לאחר … |
| M197 | homogeneous | מתי המשוואה \(\dot x=f(t)x+g(t)\) הומוגנית, ואיזה פתרון… |
| M210 | superposition principle | מהו עקרון הסופרפוזיציה עבור פתרונות של אותה משוואה דיפר… |
| M245 | total differential | מהו הדיפרנציאל הכולל של פונקציה גזירה \(f(x,y)\)?… |
| M252 | directional derivative | איך מחשבים נגזרת כיוונית של פונקציה גזירה בכיוון וקטור … |
| M284 | Jacobian | בהצבה \(x=x(u,v)\) ו־\(y=y(u,v)\), איך ממירים את אלמנט … |
| M313 | line integral | איך מגדירים אינטגרל קווי של שדה וקטורי \(\vec F\) לאורך… |

### A2. Calculus: the explanations around `e` go in a circle

- `C189a3` (lim (e^x−1)/x = 1) explains it with (e^x)' = e^x, and `C243` explains (e^x)' = e^x with that same limit.
- `C189a4` (lim ln(1+x)/x = 1) uses ln'(1) = 1, and `C259` gets ln' from (e^x)'.

So no card gives a reason that doesn't depend on another card in the loop. The course's order is: the sequence (1+1/n)^n defines e (`C118`) → lim (1+x)^(1/x) = e → lim ln(1+x)/x = 1 → lim (e^x−1)/x = 1 → (e^x)' = e^x → (ln x)' = 1/x. The card for the second step is missing. Fix: add it and rewrite two explanations. Keep `C243` and `C259` as they are; they become correct once these are in.

```text
key: CexpBaseLimit   (NEW)
course: C | lesson: 12 גבול פונקציה | position: insert right before C189a4 | serial: next unused in course C
q: מהו \(\lim_{x\to0}(1+x)^{1/x}\)?
a: \(e\)
w: עבור \(x=1/n\) זו הסדרה \((1+\frac1n)^n\) שמגדירה את \(e\). עבור \(x\to0^+\) כללי חוסמים את הביטוי בין שתי סדרות כאלה עם \(n=\lfloor1/x\rfloor\) ומשתמשים בכלל הסנדוויץ'. עבור \(x\to0^-\) ההצבה \(x=-\frac{y}{1+y}\) מחזירה למקרה הימני.
```

```text
key: C189a4   (EDIT: replace w)   [C143, 12 גבול פונקציה]
w: כותבים \(\frac{\ln(1+x)}{x}=\ln\big((1+x)^{1/x}\big)\). הביטוי בתוך הלוגריתם שואף ל־\(e\), והלוגריתם רציף ב־\(e\), ולכן הגבול הוא \(\ln e=1\).
```

```text
key: C189a3   (EDIT: replace w)   [C142, 12 גבול פונקציה]
w: מציבים \(t=e^x-1\). אז \(x=\ln(1+t)\), ו־\(t\to0\) כאשר \(x\to0\). הביטוי הופך ל־\(\frac{t}{\ln(1+t)}\). זה ההופכי של \(\frac{\ln(1+t)}{t}\), ששואף ל־\(1\), ולכן גם הביטוי שואף ל־\(1\).
```


## B. Medium: fixes to existing cards

### B1. `LrectOneSide` uses rank before rank is taught
The card is in lesson 06, but its answer uses "rank(BA) ≤ m", the rank-of-a-product fact (`L165`, lesson 11). An argument that uses only `L46` (lesson 03: more unknowns than equations gives a nonzero solution) is enough. The `w` (the example) stays.

```text
key: LrectOneSide   (EDIT: replace a)   [L213, 06 הפיכות]
a: לא. כי \(m\lt n\), למערכת \(Ax=0\) יש פתרון \(x\ne0\), ואז \(BAx=0\ne x\).
```


### B2. `L95post1` duplicates `L95`, and a basic determinant fact is missing
`L95` already explains why adding a multiple of a row doesn't change the determinant, so `L95post1` asks the same thing. Meanwhile "zero row or two equal rows → det = 0" is used in `L95`'s explanation but never stated on a card. Repurpose `L95post1` (same key, same serial). The argument below works over every field, including fields where 1+1=0.

```text
key: L95post1   (EDIT: repurpose: replace q, a, w)   [L177, 07 דטרמיננטות]
q: מהי הדטרמיננטה של מטריצה ריבועית שיש בה שורת אפסים או שתי שורות שוות?
a: \(0\)
w: שורת אפסים: מפתחים לפי השורה הזאת וכל המחוברים מתאפסים. שתי שורות שוות: ב־\(2\times2\) מתקבל \(ab-ba=0\). במטריצה גדולה יותר מפתחים לפי שורה אחרת, וכל מינור שוב מכיל שתי שורות שוות.
```


### B3. `L2b2` is the only card that defines a field, but it asks only "which two operations"
The real content (the field axioms) is hidden in `w`. Change `q` and `a`; keep the current `w`, which lists the axioms.

```text
key: L2b2   (EDIT: replace q, a)   [L1, 01 שדות]
q: מהו שדה?
a: קבוצה עם חיבור וכפל שמקיימים את חוקי החשבון הרגילים, שבה \(0\ne1\) ולכל איבר שאינו אפס יש הופכי כפלי.
```


### B4. `P453b1`: the definition of a normal mode lost "harmonic, one frequency"
"All displacements are constant multiples of the same function of time" is true of a normal mode, but the answer must say that this function is harmonic with one frequency.

```text
key: P453b1   (EDIT: replace a, w)   [P214, 16 תנודות ואופנים נורמליים]
a: תנועה שבה כל הקואורדינטות מתנודדות הרמונית באותה תדירות \(\omega\), עם יחסי משרעות קבועים.
w: לכל מסה \(x_j(t)=A_j\cos(\omega t+\phi)\): אותה תדירות ואותה פאזה לכולן. המקדמים \(A_j\) קובעים מי נע יותר, מי נע בכיוון ההפוך (\(A_j\lt0\)) ומי נשאר במקומו (\(A_j=0\)). כל תנועה אחרת של המערכת היא סכום של אופנים כאלה.
```


### B5. Trig: `T43` and `T44` ask for the smallest period but don't explain why it is the smallest
`T43` only rules out half a turn (it doesn't rule out, say, a third of a turn), and `T44` only shows that π works.

```text
key: T43   (EDIT: replace w)   [T44, 03 סימנים ומחזוריות]
w: אחרי סיבוב שלם חוזרים לאותה נקודה, ולכן \(2\pi\) הוא מחזור. אין מחזור קצר יותר: אם \(T\) מחזור של \(\sin\), מציבים \(x=\pi/2\) ומקבלים \(\sin(\pi/2+T)=1\), וזה קורה רק כש־\(T\) כפולה של \(2\pi\). עבור \(\cos\) מציבים \(x=0\).
```

```text
key: T44   (EDIT: replace w)   [T45, 03 סימנים ומחזוריות]
w: חצי סיבוב הופך את הסימן של \(x\) וגם של \(y\), ולכן \(y/x\) לא משתנה. אין מחזור קצר יותר: אם \(T\) מחזור, אז \(\tan T=\tan0=0\), וזה קורה רק כש־\(T\) כפולה של \(\pi\).
```


### B6. Calculus explanations that only check, instead of explaining why
- `C242` ((cos x)' = −sin x): the explanation is only a check at one point.
- `C241` ((sin x)' = cos x): names the two limits but skips the step that uses them.
- `C230` (arcsin'): doesn't say why the root is positive.
- `C9` (Bernoulli): says "by induction" without the step, which is exactly where x ≥ −1 is needed.

```text
key: C242   (EDIT: replace w)   [C179, 16 כללי גזירה]
w: \(\cos x=\sin(x+\frac\pi2)\). לפי כלל השרשרת הנגזרת היא \(\cos(x+\frac\pi2)=-\sin x\).
```

```text
key: C241   (EDIT: replace w)   [C178, 16 כללי גזירה]
w: לפי נוסחת הסכום ~ \(\frac{\sin(x+h)-\sin x}{h}\) ~ \(=\sin x\cdot\frac{\cos h-1}{h}+\cos x\cdot\frac{\sin h}{h}\). ~ כש־\(h\to0\) הגורם הראשון שואף ל־\(0\) והשני ל־\(1\), ולכן מתקבל \(\cos x\).
```

```text
key: C230   (EDIT: replace w)   [C185, 16 כללי גזירה]
w: לפי כלל הנגזרת של פונקציה הפוכה מתקבל \(\frac{1}{\cos(\arcsin x)}\). הזווית \(\arcsin x\) נמצאת בקטע \([-\frac\pi2,\frac\pi2]\), ושם הקוסינוס אינו שלילי, ולכן \(\cos(\arcsin x)=+\sqrt{1-x^2}\). בקצוות \(x=\pm1\) המכנה מתאפס ואין נגזרת.
```

```text
key: C9   (EDIT: replace w)   [C25, 02 ערך מוחלט ואי שוויונות]
w: מוכיחים באינדוקציה. אם \((1+x)^n\ge1+nx\), כופלים את שני האגפים ב־\(1+x\ge0\), וזה המקום שבו צריך \(x\ge-1\). מקבלים ~ \((1+x)^{n+1}\ge(1+nx)(1+x)\) ~ \(=1+(n+1)x+nx^2\), וזה לפחות \(1+(n+1)x\) כי \(nx^2\ge0\).
```


### B7. Linear algebra explanations
- `L60` (lesson 04) explains with "columns don't span", but span is only taught in lesson 09. The argument below uses only row reduction.
- `L93` (swapping rows flips the sign of det): the explanation is only an example.

```text
key: L60   (EDIT: replace w)   [L50, 04 מרחב הפתרונות]
w: אם \(A\) מסדר \(n\) ויש פתרון לא־טריוויאלי למערכת ההומוגנית, יש משתנה חופשי, ולכן בצורה המדורגת של \(A\) יש שורת אפסים. בוחרים \(c\) שאחרי אותן פעולות שורה נותן בשורה הזאת מספר שונה מאפס, ומקבלים שורת סתירה. \(c\) כזה קיים כי פעולות שורה הפיכות.
```

```text
key: L93   (EDIT: replace w)   [L81, 07 דטרמיננטות]
w: ב־\(2\times2\) רואים ישירות: \(ad-bc\) הופך ל־\(cb-da=-(ad-bc)\). במטריצה גדולה יותר מפתחים לפי שורה שלא הוחלפה. בכל מינור מופיעה אותה החלפה, ולכן כל התרומות מחליפות סימן.
```


### B8. Physics explanations
- `P413` (centrifugal force): give the vector form, which `P413a1`, `P413a2` and the new `ProtFrameEOM` use.
- `P45a3` (unit conversion): explain why the factor may be squared, not just give an example.
- `P18` (path length): explain why it's |v| and not v.

```text
key: P413   (EDIT: replace w)   [P259, 20 מערכות מואצות]
w: בכתיב וקטורי \(\vec F_{\rm cf}=-m\vec\Omega\times(\vec\Omega\times\vec r)\). זה וקטור שמצביע החוצה מהציר וגודלו \(m\Omega^2r_\perp\), כאשר \(r_\perp\) הוא המרחק מהציר.
```

```text
key: P45a3   (EDIT: replace w)   [P8, 01 יחידות ובדיקות]
w: מקדם המרה הוא מנה ששווה לאחת, \(\frac{1\,\mathrm{cm}}{10^{-2}\,\mathrm m}=1\), ולכן מותר להעלות אותו בכל חזקה. כשהיחידה בריבוע גם המקדם בריבוע: \(1\,\mathrm{cm^2}=(10^{-2}\,\mathrm m)^2=10^{-4}\,\mathrm{m^2}\).
```

```text
key: P18   (EDIT: replace w)   [P25, 02 מקום ומהירות]
w: בזמן קטנטן \(dt\) הגוף עובר \(ds=|\vec v|\,dt\). מסכמים את כל החלקים. לוקחים את גודל המהירות כי הדרך סופרת גם תנועה הלוך וחזור, ואילו האינטגרל של \(\vec v\) עצמו נותן רק את ההעתק.
```


## C. Coverage gaps: new cards

These are in the syllabus, lecture notes or exam review problems but have no card. For most of them a version already exists in the user's older decks (text copies in the repo's `cards/` folder), which can be used as a cross-check:

| new key | older-deck card |
|---|---|
| CexpBaseLimit | cards_Calculus_1.md #178 |
| LdetInverse | cards_Linear_Algebra_1.md #99 |
| L95post1 (B2) | cards_Linear_Algebra_1.md #101 |
| MvarConst, MvarConstF | cards_Mathematical_Methods_in_Physics.md #199–202 |
| MrotY | cards_Mathematical_Methods_in_Physics.md #367 (also #365 R_z, #366 R_x) |
| MinertiaL, MinertiaKE | cards_Mathematical_Methods_in_Physics.md #375–376 |
| MinvVector, MinvTensor3D, MinvTensor2D, McrossVector | cards_Mathematical_Methods_in_Physics.md #379–382 |
| PdampedEnergy | cards_Physics_1_Mechanics.md #456 |
| PvertCircleRod | cards_Physics_1_Mechanics.md #194 |
| PhumpNormal | cards_Physics_1_Mechanics.md #195 |
| ProdEndI, PshellI, PperpAxis | cards_Physics_1_Mechanics.md #390, #392, #400 |

### C1. Linear algebra

```text
key: LdetInverse   (NEW)
course: L | lesson: 07 דטרמיננטות | position: insert right after L97a1 | serial: next unused in course L
q: אם \(A\) הפיכה, מהי \(\det(A^{-1})\)?
a: \(1/\det A\)
w: \(AA^{-1}=I\), ולפי כפליות הדטרמיננטה \(\det A\cdot\det(A^{-1})=\det I=1\). מכאן גם ש־\(\det A\ne0\) לכל מטריצה הפיכה.
```


### C2. Mathematical Methods: variation of constants (lesson 09)
Lecture 6 solves ẋ = f(t)x + g(t) by variation of constants. The Focus deck only has the integrating factor (`M198a1`), so the lecture's own method is missing.

```text
key: MvarConst   (NEW)
course: M | lesson: 09 משוואות מסדר ראשון | position: insert right after M198 | serial: next unused in course M
q: איך פותרים \(\dot x=f(t)x+g(t)\) בשיטת וריאציית הקבוע (variation of constants)?
a: מציבים \(x=c(t)e^{F(t)}\) עם \(F'=f\), ומקבלים \(\dot c=g\,e^{-F}\).
w: זה הפתרון של המשוואה ההומוגנית כשהקבוע הופך לפונקציה. בהצבה האיבר \(f\,c\,e^{F}\) מופיע בשני האגפים ומתבטל, ונשאר \(\dot c\,e^{F}=g\). קבוע האינטגרציה של \(c(t)\) מחזיר את הפתרון ההומוגני \(Ce^{F}\).
```

```text
key: MvarConstF   (NEW)
course: M | lesson: 09 משוואות מסדר ראשון | position: insert right after MvarConst | serial: next unused in course M
q: בשיטת וריאציית הקבוע, למה לא צריך קבוע אינטגרציה כשמחשבים את \(F=\int f\,dt\)?
a: הוא מתבטל: החלפת \(F\) ב־\(F+k\) כופלת את \(e^{F}\) ב־\(e^{k}\) ואת \(c(t)\) ב־\(e^{-k}\).
w: \(c(t)=\int g\,e^{-F}dt\), ולכן הגורם \(e^{-k}\) נכנס ל־\(c\) והגורם \(e^{k}\) נכנס ל־\(e^{F}\). המכפלה \(x=c\,e^{F}\) לא משתנה.
```


### C3. Mathematical Methods: rotations and tensors (lesson 19, lecture 11)
Lecture 11 covers these explicitly (rotation about y, L and E_K from the inertia tensor, invariant tensors, why A×B is a vector). The lesson has only 15 cards and none of these.

```text
key: MrotY   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after M359 | serial: next unused in course M
q: מהי מטריצת הסיבוב האקטיבי \(R_y(\theta)\) בתלת־ממד סביב ציר \(y\) לפי כלל יד ימין?
a: \(\begin{pmatrix}\cos\theta&0&\sin\theta\\0&1&0\\-\sin\theta&0&\cos\theta\end{pmatrix}\)
w: סיבוב חיובי סביב \(y\) מזיז את \(\hat z\) לכיוון \(\hat x\), כי \(\hat z\times\hat x=\hat y\). לכן \(R_y\hat z=(\sin\theta,0,\cos\theta)\), והמינוס נמצא מתחת לאלכסון, בניגוד ל־\(R_x\) ול־\(R_z\).
```

```text
key: MinertiaL   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after M374 | serial: next unused in course M
q: איך מקבלים את התנע הזוויתי של גוף קשיח מטנזור ההתמד ומהמהירות הזוויתית?
a: \(L_i=I_{ij}\omega_j\)
w: טנזור ההתמד פועל על \(\vec\omega\) כמו מטריצה. לכן \(\vec L\) מקביל ל־\(\vec\omega\) רק כש־\(\vec\omega\) לאורך ציר ראשי, כלומר וקטור עצמי של \(I\).
```

```text
key: MinertiaKE   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after MinertiaL | serial: next unused in course M
q: מהי האנרגיה הקינטית של גוף קשיח מסתובב בעזרת טנזור ההתמד?
a: \(E_K=\tfrac12I_{ij}\omega_i\omega_j\)
w: זה \(\tfrac12\vec\omega\cdot\vec L\). סביב ציר ראשי עם מומנט התמד \(I\) זה חוזר ל־\(\tfrac12I\omega^2\). לא נשאר אינדקס חופשי, ולכן התוצאה סקלר.
```

```text
key: MinvVector   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after M378 | serial: next unused in course M
q: האם יש וקטור שאינו אפס שרכיביו לא משתנים בשום סיבוב של הצירים?
a: לא.
w: לכל וקטור שאינו אפס יש סיבוב שמשנה את כיוונו ביחס לצירים, ולכן גם את רכיביו. לכן בחוקי הפיזיקה היסודיים אין קבועים וקטוריים, ורק טנזורים מדרגה שתיים ומעלה יכולים להיות אינווריאנטיים.
```

```text
key: MinvTensor3D   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after MinvVector | serial: next unused in course M
q: אילו טנזורים אינווריאנטיים יש בתלת־ממד בדרגה שתיים ובדרגה שלוש?
a: בדרגה שתיים רק כפולות של \(\delta_{ij}\), ובדרגה שלוש רק כפולות של \(\epsilon_{ijk}\).
w: \(\delta_{ij}\) נשאר מטריצת היחידה כי \(R^TIR=I\). \(\epsilon_{ijk}\) נשאר זהה בכל סיבוב, שהדטרמיננטה שלו \(+1\). בדרגות גבוהות יותר מתקבלות רק מכפלות שלהם.
```

```text
key: MinvTensor2D   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert right after MinvTensor3D (optional card) | serial: next unused in course M
q: אילו טנזורים מדרגה שתיים בדו־ממד אינווריאנטיים תחת סיבובים?
a: \(a\,\delta_{ij}+b\,\epsilon_{ij}\) עם קבועים \(a,b\)
w: הדרישה שהרכיבים לא ישתנו בכל זווית נותנת \(T_{11}=T_{22}\) ו־\(T_{12}=-T_{21}\). כאן \(\epsilon_{12}=1\) ו־\(\epsilon_{21}=-1\).
```

```text
key: McrossVector   (NEW)
course: M | lesson: 19 סיבובים וטנזורים | position: insert after the invariant-tensor cards | serial: next unused in course M
q: למה \(\vec A\times\vec B\) הוא וקטור, כלומר רכיביו משתנים בסיבוב כמו רכיבי וקטור?
a: כי \(\epsilon_{ijk}\) טנזור אינווריאנטי, ולכן \(\epsilon_{ijk}A_jB_k\) היא מכפלת טנזורים עם אינדקס חופשי אחד.
w: כל מכפלה של טנזורים היא טנזור שדרגתו היא מספר האינדקסים החופשיים שנשארים. כאן נשאר רק \(i\).
```


### C4. Physics

Damping and resonance (lesson 22 has only 7 cards). The damped frequency ω_d and the driven amplitude and phase are already in the MM deck (`M232`, `M235post1`, `M235post2`), so I don't add them again here.

```text
key: PdampedEnergy   (NEW)
course: P | lesson: 22 ריסון ותהודה | position: insert right after P455a1 | serial: next unused in course P
q: איך דועכת האנרגיה של מתנד בריסון חלש \(m\ddot x=-kx-b\dot x\)?
a: \(E(t)\approx E_0e^{-bt/m}\)
w: האנרגיה פרופורציונית לריבוע המשרעת, והמשרעת דועכת כמו \(e^{-bt/(2m)}\). לכן האנרגיה יורדת פי \(e\) בזמן \(m/b\), ובזמן הזה המתנד עובר בערך \(Q=\omega_0m/b\) רדיאנים של תנודה.
```

```text
key: PresonanceWidth   (NEW)
course: P | lesson: 22 ריסון ותהודה | position: insert right after P455a3 | serial: next unused in course P
q: מה רוחב עקומת התהודה של מתנד מאולץ \(m\ddot x+b\dot x+kx=F_0\cos\omega t\)?
a: הרוחב המלא בחצי הגובה של עקומת ההספק הוא \(\Delta\omega=b/m=\omega_0/Q\).
w: בנקודות חצי ההספק מתקיים \(|\omega_0^2-\omega^2|=(b/m)\omega\), והמרחק ביניהן יוצא בדיוק \(b/m\). לכן ריסון חלש, כלומר \(Q\) גדול, נותן תהודה צרה וחדה.
```


Relativity (lesson 23). The syllabus lists Galilean relativity, and causality is a standard exam question.

```text
key: PgalileanTransf   (NEW)
course: P | lesson: 23 זמן ומרחב ביחסות | position: insert right before P458a1 | serial: next unused in course P
q: מערכת \(S'\) נעה במהירות קבועה \(V\) בכיוון \(+x\) ביחס ל־\(S\), והראשיות נפגשות בזמן אפס. מהי טרנספורמציית גליליי (Galilean transformation)?
a: \(x'=x-Vt\), \(y'=y\), \(z'=z\), \(t'=t\)
w: גזירה לפי הזמן נותנת \(u'_x=u_x-V\): מהירויות פשוט מתחברות. התאוצה זהה בשתי המערכות, ולכן החוק השני של ניוטון נראה אותו דבר בכל מערכת אינרציאלית. טרנספורמציית לורנץ מתקרבת אליה כש־\(V\ll c\).
```

```text
key: PintervalCausal   (NEW)
course: P | lesson: 23 זמן ומרחב ביחסות | position: insert right after P464 | serial: next unused in course P
q: לפי האינטרוול \(ds^2=-c^2dt^2+d\vec r^{\,2}\) בין שני אירועים, מתי אחד מהם יכול להשפיע על השני?
a: רק כאשר \(ds^2\le0\): אינטרוול דמוי־זמן (timelike) או דמוי־אור (lightlike).
w: אז אות שנע לכל היותר במהירות האור מספיק כדי להגיע מאירוע לאירוע. כש־\(ds^2\gt0\) (דמוי־מרחב, spacelike) יש מערכת שבה האירועים בו־זמניים, וסדר הזמנים שלהם תלוי בצופה. הסימן זהה בכל המערכות כי \(ds^2\) אינווריאנטי.
```


Circular motion (lesson 08). The string case is covered (`P192`, `P193`, `P193post1`, `P193a1`); the rod and the hump are not.

```text
key: PvertCircleRod   (NEW)
course: P | lesson: 08 תנועה מעגלית ומסלול עקום | position: insert right after P193a1 | serial: next unused in course P
q: גוף קטן מחובר למוט קשיח וקל ונע במעגל אנכי ברדיוס \(R\). איזו מהירות צריך בראש המעגל כדי להשלים סיבוב?
a: כל מהירות גדולה מאפס. בתחתית זה דורש \(v\gt2\sqrt{gR}\).
w: מוט יכול גם לדחוף וגם למשוך, ולכן בראש המעגל הוא משלים כל כוח שחסר. חוט רק מושך, ולכן הוא דורש \(v\ge\sqrt{gR}\) בראש. משימור אנרגיה \(v_{\rm bottom}^2=v_{\rm top}^2+4gR\).
```

```text
key: PhumpNormal   (NEW)
course: P | lesson: 08 תנועה מעגלית ומסלול עקום | position: insert right after PvertCircleRod | serial: next unused in course P
q: רכב עובר במהירות \(v\) בפסגה של גבעה שרדיוס העקמומיות שלה \(R\). מהו הכוח הנורמלי?
a: \(N=mg-mv^2/R\), כל עוד \(v^2\le gR\).
w: בפסגה מרכז המעגל נמצא מתחת לרכב, ולכן הכוח השקול כלפי מטה הוא \(mg-N=mv^2/R\). כש־\(v^2\) מגיע ל־\(gR\) הנורמל מתאפס והרכב מאבד מגע. בתחתית של שקע המצב הפוך: \(N=mg+mv^2/R\).
```


Angular momentum and rigid bodies (lessons 17–18).

```text
key: ProtKEvsI   (NEW)
course: P | lesson: 17 תנע זוויתי ומומנטים | position: insert right after P377 | serial: next unused in course P
q: מומנט ההתמד של גוף מסתובב קטן בלי מומנט חיצוני סביב הציר, למשל מחליקה שמקרבת את הידיים. מה קורה לאנרגיה הקינטית של הסיבוב?
a: היא גדלה, כי \(K=L^2/(2I)\) ו־\(L\) קבוע.
w: \(K=\tfrac12I\omega^2=\frac{(I\omega)^2}{2I}\). את העבודה הנוספת עושים הכוחות הפנימיים, למשל השרירים שמושכים את הידיים פנימה. לכן התנע הזוויתי נשמר אבל האנרגיה הקינטית לא.
```

```text
key: ProdEndI   (NEW)
course: P | lesson: 18 גוף קשיח | position: insert right after P389 | serial: next unused in course P
q: מהו מומנט ההתמד של מוט דק ואחיד באורך \(L\) סביב ציר ניצב שעובר בקצהו?
a: \(ML^2/3\)
w: לפי משפט שטיינר: \(\tfrac1{12}ML^2+M(\tfrac L2)^2=\tfrac13ML^2\). אותו דבר יוצא מהאינטגרל \(\int_0^L x^2\frac ML\,dx\).
```

```text
key: PshellI   (NEW)
course: P | lesson: 18 גוף קשיח | position: insert right after P391 | serial: next unused in course P
q: מהו מומנט ההתמד של קליפה כדורית דקה במסה \(M\) וברדיוס \(R\) סביב קוטר?
a: \(\tfrac23MR^2\)
w: כל המסה במרחק \(R\) מהמרכז, ולכן \(I_x+I_y+I_z=\int2r^2\,dm=2MR^2\). מהסימטריה שלושת המומנטים שווים, ולכן כל אחד \(\tfrac23MR^2\), יותר מה־\(\tfrac25MR^2\) של כדור מלא.
```

```text
key: PperpAxis   (NEW)
course: P | lesson: 18 גוף קשיח | position: insert right after PshellI (only if taught) | serial: next unused in course P
q: מה קובע משפט הצירים הניצבים (perpendicular-axis theorem) לגוף שטוח במישור \(xy\)?
a: \(I_z=I_x+I_y\), כשכל שלושת הצירים עוברים באותה נקודה.
w: לכל חלק \(z=0\), ולכן ריבוע המרחק מציר \(z\) הוא \(x^2+y^2\): סכום ריבועי המרחקים מציר \(y\) ומציר \(x\). המשפט נכון רק לגוף שטוח. למשל לדסקה \(I_x=\tfrac14MR^2\).
```


Rotating frames (lesson 20). The three fictitious forces have separate cards, but nothing puts the whole equation together.

```text
key: ProtFrameEOM   (NEW)
course: P | lesson: 20 מערכות מואצות | position: insert right after P413a2 | serial: next unused in course P
q: מהי משוואת התנועה של גוף במערכת שמסתובבת במהירות זוויתית \(\vec\Omega\) סביב ראשית קבועה של מערכת אינרציאלית?
a: \(m\vec a_{\rm rot}=\vec F-2m\vec\Omega\times\vec v_{\rm rot}\) ~ \(-m\vec\Omega\times(\vec\Omega\times\vec r)-m\dot{\vec\Omega}\times\vec r\)
w: מפעילים פעמיים את הכלל שמקשר בין קצב שינוי במערכת האינרציאלית לקצב במערכת המסתובבת. שלושת האיברים הנוספים הם כוח קוריוליס, הכוח הצנטריפוגלי וכוח אוילר. \(\vec F\) כולל רק כוחות אמיתיים.
```


Variable mass (lesson 11). A rocket in gravity is missing (`P284` and `P286` are both without external force). See D1 for how this connects to `PthrustLine`.

```text
key: ProcketGravity   (NEW)
course: P | lesson: 11 מסה משתנה וזרימה | position: insert right after P286 (or use as the new text of PthrustLine, see D1) | serial: next unused in course P
q: טיל עולה אנכית ממנוחה בכבידה אחידה \(g\), ופולט גז לאחור במהירות יחסית קבועה \(u\). מה מהירותו כפונקציה של הזמן בהזנחת גרר?
a: \(v(t)=u\ln\dfrac{M_0}{M(t)}-gt\)
w: בכל רגע \(M\dot v=-u\dot M-Mg\). מחלקים ב־\(M\) ומבצעים אינטגרציה: הדחף נותן את הלוגריתם, והכבידה מורידה \(g\) בכל שנייה. כדי שהטיל יתרומם בכלל, הדחף ההתחלתי \(-u\dot M\) חייב להיות גדול מ־\(M_0g\).
```


Only if aberration and beaming were taught (the syllabus lists them under four-vectors):

```text
key: Paberration   (NEW)
course: P | lesson: 23 זמן ומרחב ביחסות | position: near P471post1 (only if aberration/beaming was taught) | serial: next unused in course P
q: מקור נע במהירות \(V=\beta c\) בכיוון \(+x\). במערכת המנוחה שלו הוא פולט אור בזווית \(\theta'\) מציר \(x\). באיזו זווית \(\theta\) רואים את האור במעבדה?
a: \(\cos\theta=\dfrac{\cos\theta'+\beta}{1+\beta\cos\theta'}\)
w: זו טרנספורמציית המהירויות היחסותית עבור פוטון, עם \(u'_x=c\cos\theta'\) ו־\(u_x=c\cos\theta\). אור שנפלט בניצב, \(\theta'=90^\circ\), נראה בזווית שבה \(\cos\theta=\beta\), כלומר \(\sin\theta=1/\gamma\). לכן חצי מהאור שהמקור פולט באופן אחיד נכנס לחרוט צר קדימה (beaming).
```


Also in the syllabus, and only worth a card if the lectures covered them: elasticity (stress, strain, Young's modulus). The tutorials only use Hooke's law for springs.

## D. Cleanup (low priority)

### D1. `PthrustLine` (added in the first review) repeats existing cards
The rocket cluster `P287a3`, `P287a3post1`, `P287a3post2`, `P287a4` and `PthrustLine` is five cards about one scenario (thrust at angle β over a straight inclined path). All five are physically correct, but `PthrustLine` repeats `P287a3` + `P287a3post2` (same equation F sin β = Mg cos α, same condition), and the general principle is already `P86a1`. **Ask the user** whether he has imported a Focus build that contains `PthrustLine`:
- If not: delete the `PthrustLine` row and add `ProcketGravity` (C4) as a new card.
- If yes, or he isn't sure: keep key `PthrustLine` and serial 467, and replace its `q`, `a`, `w` with the `ProcketGravity` text. Don't add `ProcketGravity` separately then.

### D2. Near-duplicates, fine to leave
- `P103` / `P103post1` (direction of the normal force). `P103post1` adds the tangent step for curved surfaces, so the overlap is small.
- `M282` / `M282post1`: `M282post1` asks for the reason that `M282`'s `w` already gives.
- `M15post1` overlaps `M8`, `M15`, `M15a1`.

If you do merge any of them, repurpose the duplicate, don't delete it.

### D3. Small optional changes

```text
key: L98   (EDIT: replace a)   [L87, 07 דטרמיננטות]
a: לא, לכל סדר \(n\ge2\). הדטרמיננטה לינארית בכל שורה בנפרד כשיתר השורות קבועות.
```

```text
key: L90post2   (EDIT: replace a)   [L190, 05 פעולות במטריצות]
a: \(\overline{A}^{\,t}A=I_n\): במקום שחלוף רגיל לוקחים את השחלוף של המטריצה הצמודה (מסמנים אותו גם \(A^*\)).
```


`L98`: for 1×1 matrices the equality holds, so "no" is true only from order 2. `L90post2`: the course's definitions sheet writes unitary as conj(A)^t A = I_n with `A^t`, not `A^*`.

### D4. Optional: English terms on defining cards that never had one
Same rule as A1, but these never had a term, so it's optional. Check that each card really is the defining one and that the term isn't already elsewhere:
P8 displacement, P120 static friction, P155pre1 angular velocity, P326a1 potential energy, P346 elastic collision, P347 inelastic collision, P350post1 coefficient of restitution, P444 phase constant, P459 Lorentz factor, P464 spacetime interval, P394pre1 rolling without slipping, P402a2 precession; M11 cross product, M163 arc length, M168post1 curvature, M168post6 torsion, M188 separable equation, M198a1 integrating factor, M212 characteristic equation, M239 Wronskian, M250 gradient, M265 Hessian, M270a1 Lagrange multiplier, M300 divergence, M301a1 Laplacian, M305 solenoidal, M306 irrotational, M325 circulation, M327 Stokes' theorem, M330 Green's theorem, M336 divergence theorem, M374 inertia tensor.

## E. Technical

### E1. Make note IDs independent of row order (robustness)
In `build.py`, `ids` yields IDs in row order, but genanki's `Package.write_to_db` takes them deck by deck (lesson by lesson). The two orders match only while each lesson's rows are one block. They are now, and `validate.py` would catch a mismatch, but a new card appended at the end of the file would silently shift IDs in the build. Add this check in `build()` right after `rows=...`:

```python
order = []
for n in rows:
    if not order or order[-1] != n['lesson']:
        assert n['lesson'] not in order, f"{course}: lesson {n['lesson']} is split into several blocks"
        order.append(n['lesson'])
```

### E2. Root README
The repo's root `README.md` still describes only the old decks. Update it if and when the Focus decks are published to GitHub.

## F. Already fixed in the 1,443 version: don't redo
P152post1 (pulley geometry), P81 (inertial frame), P104 (normal-force conditions), P201, P17a2, P25, P264 (J vs I), P312, M45 (ε–ε contraction), M174 (dq notation), McurvatureParam (curvature formula added), C35 (no longer duplicates C55post1), L31 (no longer depends on atan2), L12 (now defines "מאפיין", which L11 uses).

## G. Not checked by me
- How the cards look in the Anki apps themselves (iPad, Android, Windows). I only checked that every formula compiles and measured its width.
- The live Anki collection and its scheduling settings.
- Whether every syllabus topic was actually taught. Items marked "only if taught" depend on that.
- Linear algebra lesson 13 (change of basis): the cards use `P_{C←B}`, which is unambiguous. When the lecture defines "מטריצת מעבר מ־B ל־C", check that the Hebrew wording in `L181a2` and `LtransDirect` matches the lecturer's direction.
