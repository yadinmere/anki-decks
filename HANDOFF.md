# Anki decks: handoff file (state on 20 Nov 2026, after the K&K work on Physics and the Landesman audit of Calculus, moved to GitHub)

## 0. מכתב לגרסה הבאה שממשיכה את העבודה: קרא את זה קודם

אחרי "ביקורת הבהירות האחרונה" (12 בנובמבר) כתבתי ליאדין, בביטחון, שקראתי את כל 1,226 הכרטיסים ושלא מצאתי אף כרטיס שגוי. זה היה פזיז. חמישה ימים אחר כך, כשהתחיל ללמוד, הוא מצא בעצמו בעיות שהביקורת הייתה אמורה לתפוס:

1. **כרטיס שהתשובה שלו לא אמרה מתי היא נכונה.** חדו"א, "sup של \(\{c\cdot a\}\) עבור \(c \gt 0\)? ועבור \(c \lt 0\)?". התשובה הייתה "\(c\sup A\); עבור \(c \lt 0\) זה \(c\inf A\)". החלק הראשון לא אמר "עבור \(c \gt 0\)". המתמטיקה עצמה נכונה, אבל סטודנט ששונן את הכרטיס עלול לזכור "\(\sup(cA) = c\sup A\)" בלי התנאי, וזה כלל שגוי. בחפיסה שכל המטרה שלה היא לשנן, כרטיס שמלמד כלל לא נכון שקול לכרטיס שגוי. הטעות נמצאה גם במקור באנגלית, כלומר היא הייתה שם מההתחלה ועברה כמה ביקורות.
2. **כרטיס חסר.** כרטיסים השתמשו בסימון \((0,1)\) ו-\([a,b]\), ולא היה שום כרטיס שמסביר מה הם. יאדין נתקע על כרטיס הסופרמום כי לא ידע מה \((0,1)\).
3. **כרטיסים עם שתי שאלות ותשובה "כן; לא"** בלי לציין איזו תשובה שייכת לאיזו שאלה. בעברית מימין לשמאל זה מבלבל עוד יותר.

**למה זה חמור:** הכלל הראשון של יאדין הוא שהכל נכון במאה אחוז, כי שינון של טעות גרוע מלא לדעת. "לא מצאתי טעויות" זו טענה שהוא סומך עליה ולומד לפיה. היא נאמרה כשהביקורת בפועל בדקה בעיקר אם חסר "למה", ולא בדקה באופן שיטתי שכל תשובה עומדת בפני עצמה. גם קודם בשיחה הוא נאלץ לתפוס בעצמו באגים של כיוון מימין לשמאל אחרי שאמרתי שהכל נבדק. זה דפוס, לא מקרה.

**מה תוקן (17 בנובמבר):** ארבעת הכרטיסים נוסחו מחדש כך שכל תשובה כתובה ליד השאלה או התנאי שלה (חדו"א 27, 32, 73; לינארית 51). נוספו שלושה כרטיסי סימון קטעים. נעשתה סריקה אוטומטית של כל חמש החפיסות לתשובות שמציינות תנאי רק לחלק השני, ולכל כרטיס ששואל שתי שאלות. הסריקה לא מצאה מקרים נוספים מהסוג הזה.

**מה לעשות אחרת, תמיד:**
- אל תכתוב "אין טעויות" או "הכל נכון". כתוב בדיוק מה נבדק ואיך (למשל: "בדקתי שהנוסחאות נכונות בקוד; לא בדקתי שכל תשובה מציינת את התנאים שלה"), ומה לא נבדק.
- קרא כל כרטיס כמו סטודנט שרואה רק אותו: האם התשובה לבדה, בלי השאלה, מלמדת משהו נכון? האם כל תנאי כתוב ליד התשובה שלו? האם כל סימון בכרטיס מוסבר בכרטיס אחר?
- תשובה עם כמה חלקים: כל חלק בשורה משלו (`<br>`), עם התווית או התנאי שלו.
- כשיאדין מראה כרטיס ואומר שיש בו טעות, בדוק ברצינות לפני שעונים. אבל אם המתמטיקה נכונה, אמור זאת בכנות, עם דוגמה, ושאל מה הוא רואה. בפעם הזאת הוא צדק לגבי הבהירות, ולא לגבי המתמטיקה.


## Where everything lives (since 20 Nov 2026): the GitHub repository

**The private GitHub repository `yadinmere/anki-decks` is the only source of truth.** Every chat starts by cloning it and ends by pushing to it. Don't take decks or source from Drive, old chat attachments, zip files or the project's text bundle: those are copies and go out of date.

```
src/        all source (cards, Hebrew layer, build and check scripts)
decks/      the five finished .apkg files, always the latest build
cards/      a readable text copy of every card (made by src/tools/export_cards.py; never edit by hand)
HANDOFF.md  this file
```

Workflow for any change:
1. Clone (or pull) the repository.
2. Change the source in `src/` (never the `.apkg` or the `cards/` text).
3. Run all checks in section 4. Build the changed deck(s), copy the new `.apkg` from `/home/claude/` into `decks/`, then run `python3 src/tools/export_cards.py`.
4. Commit with a message that says which cards changed and why, and push. If another chat pushed meanwhile, pull first; Git shows a conflict instead of silently losing work.
5. Yadin downloads the new decks from `decks/` on github.com (open the file, then the download button); this works from his phone. (Claude sessions here are not allowed to create GitHub releases, so don't try.)
6. In the claude.ai project "Anki Cards", replace `claude/ANKI_DECKS_HANDOFF.md` and the changed `claude/cards_<Deck>.md` files with the new versions. The project holds only those text files plus the course PDFs; it is for asking about cards, not for building. (`claude/anki_sources_bundle.txt` is no longer kept up to date; use the repository.)

## 1. Who and what

- Yadin, first-year EE + physics double degree, Ben Gurion University. Studies with Anki on Windows desktop, iPad and Android.
- Five decks, all generated from Python source with `genanki`. Never edit cards inside Anki; change the source, rebuild, and import over the existing deck (progress is kept because note IDs don't change).

| Deck | File | Cards | Language | Without "Why" |
|---|---|---|---|---|
| Calculus 1 (חדו"א 1) | `Calculus_1.apkg` | 307 | Hebrew only | 0 |
| Linear Algebra 1 | `Linear_Algebra_1.apkg` | 171 | Hebrew only | 0 |
| Trig Identities | `Trig_Identities.apkg` | 121 | Hebrew only | 0 |
| Physics 1 (Mechanics) | `Physics_1_Mechanics.apkg` | 457 | English | 43 |
| Mathematical Methods in Physics | `Mathematical_Methods_in_Physics.apkg` | 337 | English (Hebrew term in brackets) | 43 |

Total: 1,393 cards. The 86 English cards still without a "Why" are ones where it would add nothing (units, plain definitions, notation).

## 2. Card rules (Yadin's standing preferences)

1. **Being 100% correct matters most.** Every formula is checked in code before delivery.
2. One fact per card. A card goes in the subdeck of the latest chapter whose ideas it uses (never use an idea before its chapter). One-line answer. "Why" of at most 2 short sentences, in plain language. Always explain why when it helps.
3. No cards whose answer is the final number of one specific problem. Make "how do you get it?" cards instead.
4. Common-mistake cards are wanted.
5. No duplicates inside a deck or between decks.
6. Must render on a phone (checked at 390, 360 and 320 px).
7. Never remove cards. Never change a note ID. Deliver so it imports over the existing decks.
8. Calculus, Linear Algebra and Trig are **Hebrew only** (he studies them in Hebrew and doesn't know the English terms). Physics and Math Methods stay English.
9. Homework: small hints only, unless he asks for the full solution.
10. In chat: write math in real LaTeX (not `x²`), admit mistakes directly, plain language, explain why.
11. Check rendering in Anki's real structure **before** delivering. He was (rightly) annoyed when RTL bugs reached him.

## 3. How the source is organised (`src/` in the repository)

The source is in `src/` of the GitHub repository (see the top of this file). Install first: `pip install genanki sympy numpy scipy antlr4-python3-runtime==4.11 --break-system-packages` (antlr is for `verify_shown_ch4.py`, which parses the LaTeX shown on the cards); for the MathJax check, `npm i mathjax-full@3` inside `mj/`.

Fields of every note: `Front`, `Back`, `Why`.

| Deck | Source | Build command |
|---|---|---|
| Physics | `phys/cards.py`, `phys/why_add.py`, `phys/ch4_cards.py` (K&K ch. 4, subdecks 20-21), `phys/kk_audit.py` (K&K audit, added into existing subdecks) | `cd phys && python3 verify.py && python3 verify_shown_ch4.py && python3 build.py` |
| Math Methods | `mm/cards.py`, `mm/why_add.py` | `cd mm && python3 verify.py && python3 build.py` |
| Calculus | `la_calc/calc_cards.py` (English source), `he_calc.py` (Hebrew), `calc_new.py` (native Hebrew cards), `calc_why.py`, `calc_land.py` (Landesman audit, native Hebrew) | `cd la_calc && python3 verify.py calc_cards && python3 build.py calc_cards` |
| Linear Algebra | `la_calc/la_cards.py`, `he_la.py`, `la_new.py`, `la_why.py`, `la_book.py` (Nov 20, syllabus + Ovadia book) | same with `la_cards` |
| Trig | `build_trig.py`, `he_trig.py`, `trig_why.py` | `python3 build_trig.py > log` (don't pipe to `head`) |

Builds write to `/home/claude/<Deck>.apkg`; copy them into `decks/` before committing.

### Note IDs (do not break)

- GUID = `genanki.guid_for(prefix, subdeck, ENGLISH front)`. Prefixes: `trig`, `phys1`, `mathmethods`, `calc1`, `linalg1`.
- Hebrew cards keep the English front as the ID key (`guid_front`); the visible text is Hebrew.
- If a front must be reworded, map the new front to the old one (`OLD_FRONTS` in `phys/cards.py`, `GUID_FRONT` in `build_trig.py`).
- Physics only: a card can be moved to another subdeck without changing its ID. `MOVED` at the end of `phys/cards.py` sets `guid_sub` (the old subdeck, used for the GUID) and the new `sub`; `build.py` creates the decks in the original first-appearance order, so deck IDs don't move either. Anki does NOT move existing cards on import: moved cards get the tag `moved_20nov` so Yadin can move them once with Browse > Change Deck.
- Model IDs: 1607392319 (trig), 1735204471 (phys), 1735204472 (mm), 1735204473 (calc), 1735204474 (LA).
- Deck IDs = base + order of first appearance of the subdeck: 2104300000 (phys), 2104400000 (mm), 2104500000 (calc), 2104600000 (LA), 2059400110 (trig). So **a new subdeck must be added last**, and new cards are appended at the end of the file.

### Hebrew layer

- Original cards: the English card is the checked source. The Hebrew text in `he_*.py` refers to the English math by token (`@f0`, `@b0`, `@w0` = math pieces of front/back/why; `@b0#1` = an approved split from `SPLITS`). New math must be whitelisted in `NEW_MATH`.
- Cards added on 12 Nov are written directly in Hebrew: `hcard(sub, english_front_for_id, he_front, he_back, he_why, check=...)` in `calc_new.py`, `la_new.py`, `build_trig.py`.
- "Why" texts added in the final audit: `calc_why.py`, `la_why.py`, `trig_why.py` (key = card index in build order, card must have had no Why), and `phys/why_add.py`, `mm/why_add.py` (key = start of the front).

### Right-to-left rules (learned the hard way)

- Anki wraps a card in `<div id="qa" dir="auto">`, and the English deck name makes it left-to-right. So **every Hebrew field is wrapped in `<div dir="rtl">…</div>`** (an empty Why stays empty). The template also has `dir="rtl"`, but templates may not update on import; fields always do.
- Never put Hebrew inside math (`\text{}` renders it backwards).
- No arrows, `≤ ≥ ≠ ×` or bare number lists outside math (they flip). Use words or put them inside math.
- Don't write "ב-" directly before a negative number; reword.
- Long formulas overflow on the **left** in RTL and get cut: split with `<br>`.
- CSS that must stay: `mjx-container{position:relative}` and `mjx-assistive-mml{left:0!important;right:0!important;max-width:100%!important}`.
- The "למה:" label sits on its own line above the explanation (approved).

## 4. Checks to run before every delivery

1. `verify.py` per deck (truth checks with sympy/numpy, answer length, Why ≤ 2 sentences, units for physics).
2. `la_calc/mutate.py`, `phys/verify_shown.py`, `phys/verify_shown_tn.py`, `phys/verify_shown_ch4.py`, `la_calc/verify_shown_new.py`, `la_calc/verify_shown_land.py` (planted errors must be caught; `verify_shown_ch4.py` leaves 5 known uncaught mutations that only touch labels it doesn't parse, \(\vec r_1'\)/\(\vec r_2'\) and \(dM\)/\(dm\): check those by eye).
3. MathJax: copy each `*exprs.json` into `mj/` and run `node check_<deck>.js` (needs `npm i mathjax-full@3` inside `mj/`). Must give 0 errors.
4. `python3 tools/narrow.py <preview.html>`: no overflow at 390/360/320, and every Hebrew block really RTL.
5. Look at screenshots of changed cards: `python3 tools/shot_cards.py <preview.html> out.png 12,45`.
6. Compare with the previous `.apkg`: same set of note IDs, fronts unchanged.

Last run (12 Nov): all truth checks pass, 4,034 MathJax expressions with 0 errors, no overflow at 390 and 360 px in any deck, all Hebrew blocks RTL, note IDs identical to the previous delivery.

## 5. History

- Before Nov 8: five decks built in English.
- Nov 8: physics additions (unit vectors of velocity and acceleration, polar and circular motion, tangential/normal acceleration, firm statements of Newton's laws).
- Nov 12: Calculus, Linear Algebra and Trig converted to Hebrew only; RTL fixed for real Anki.
- Nov 12: audit for missing "basic" cards (logic, meaning, method) against the course material: 189 cards added (110 Calculus incl. a new Series subdeck, 37 Linear Algebra, 12 Trig, 19 Physics, 11 Math Methods).
- Nov 12, final clarity audit: every card read again. No wrong card found. 292 cards got a "Why" they didn't have (56 Calculus, 54 Linear Algebra, 20 Trig, 76 Physics, 86 Math Methods). One Physics Why reworded (\(\vec v_{AB}\) now says which body sees which). Two Math Methods answers split over two lines for narrow phones. No front changed, no card removed.
- Nov 17: 3 Calculus cards added at the end of `calc_new.py` (subdeck 02): interval notation \((a,b)\) vs \([a,b]\), half-open \((a,b]\), and a mistake card (is \((0,1)\) a point or an interval?). Yadin met \((0,1)\) on the sup card with no card explaining it.
- Nov 17: reworded 4 answers so every part sits next to its own question or condition: Calculus 27 (sup of cA), 32, 73; Linear Algebra 51 (det of transpose and inverse). Same note IDs, fronts unchanged. See section 0.
- Nov 17: Physics card "In 1D, what does the area under v(t) give?": the Why wrote \(\Delta x = \int v\,dt\) without limits (an indefinite integral is a function, not a displacement). Now \(\int_{t_1}^{t_2} v\,dt\). Scanned Physics and Math Methods for the same pattern: no other case.
- Nov 19: 3 Calculus cards added at the end of `calc_new.py` (subdeck 01): sum of squares \(\frac{n(n+1)(2n+1)}{6}\), how to sum only the odd squares (all squares minus \(4\times\) the squares up to \(n\)), and the leading term \(\frac{n^3}{3}\) for limits. Yadin needed it for a limit exercise and the deck had no card.
- Nov 20: Physics, Kleppner & Kolenkow chapter 4 (Momentum). Yadin said subdeck 12 was too easy and too thin. 74 cards added in `phys/ch4_cards.py` (loaded at the end of `cards.py`), in two NEW subdecks at the end, split as he asked: **20 Momentum, center of mass, impulse (K&K 4.1-4.6)** (53 cards: internal/external forces, continuous CM integrals and \(dm\), symmetry, composite bodies and cut-outs, standard CMs (semicircular wire and disk, triangle, solid and hollow hemisphere, cone), boat/explosion/recoil methods, CM coordinates, impulse) and **21 Mass flow, rockets, momentum flux (K&K 4.7-4.10)** (21 cards: the \(\vec u_{\text{rel}}\) equation, sand cart, leaking cart, rocket equation, thrust, Tsiolkovsky, gravity, stream force, \(\rho Av^2\), momentum flux). Old subdeck 12 left as it is (no card removed). Written from knowledge of the book; Yadin's own copy was not used. Every formula has an independent check (numeric simulation, brute-force sum or grid integral, or a separate sympy derivation), and `verify_shown_ch4.py` parses 39 formulas as shown on the cards. One planned card (\(K = p^2/2m\)) was dropped as a duplicate of card 205. During the read-through: the collision card no longer lists friction as ignorable (friction from a surface that takes part in the collision can be impulsive too). Old 341 notes byte-identical, old deck IDs unchanged; new deck IDs 2104300020 and 2104300021. Not checked: that the subdeck split matches exactly how BGU's course covers chapter 4.
- Nov 20 (b): whole Physics deck audited against K&K 2nd ed. (chapters 1-3 and 5-14). 42 cards added in `phys/kk_audit.py`, INTO THE EXISTING SUBDECKS (Yadin: no new subdecks except the ch. 4 ones; subdecks no smaller than whole chapters). Added: Newton's law in polar form and the bead on a spinning rod (05); capstan \(e^{\mu\theta}\), hanging heavy rope, gravitation, \(g = GM/R^2\), shell theorem outside/inside, inside a solid sphere, \(g(h)\), quadratic drag (06); moving wedge constraint, Atwood with a massive pulley (07); spheres' \(r\) is center-to-center (09); turning points, allowed region, time from energy, \(-GMm/r\), \(mgh\) as its approximation, escape speed (11); elastic collision in the CM frame, \(90^\circ\) rule, max KE loss \(= K_{int}\), light/heavy limits (13); \(\dot{\vec A} = \vec\omega\times\vec A\), \(\vec v = \vec\omega\times\vec r\) (14); gravity's torque at the CM, angular impulse, \(P = \tau\omega\) (15); \(I = \int r_\perp^2dm\), perpendicular-axis theorem, physical pendulum, \(\vec L\) not always parallel to \(\vec\omega\), gyroscope precession (16); normal modes, two-mass three-spring modes, \(Q\), energy decay \(e^{-bt/m}\) (17); relativistic Doppler, invariant mass, rest mass not additive, \(\vec F = d\vec p/dt\) (18). Left out on purpose because the Math Methods deck already has them: damped/driven oscillator amplitude and frequency, gradient/curl tests for conservative forces, the inertia tensor. Left out: K&K ch. 9 (non-inertial frames) and ch. 10 (central forces): no matching subdeck and no sign they are in the course; ask Yadin. `verify_shown_ch4.py` now parses 61 shown formulas (both batches). One check was wrong, not the card: \(2\pi E/\Delta E_{\text{cycle}}\) equals \(Q + \pi\), so the card says "\(Q \approx\)" and the check now tests the exact relation. Known duplicate across decks, NOT fixed: ch. 4 card "Area element \(dA\) in polar coordinates" repeats Math Methods "Polar coordinates: area element?" (found after the ch. 4 delivery; cards are never removed). Old 415 notes byte-identical, no deck ID changed, no new subdeck.
- Nov 20 (c): Yadin found a Chapter 4 card using kinetic energy (Chapter 5). Whole deck scanned for cards using an idea from a LATER K&K chapter than their subdeck (keyword scan for momentum/energy/rotation/relativity terms + reading every hit). 10 cards moved, same note IDs: to 10 Work, energy and power: internal forces and KE, push-apart KE ratio, force x time vs force x distance, sand-cart power, "does the net force do work" (was 08), KE of a system (was 12); to 11 Potential energy: vertical circle speeds by energy (was 08), \(U_g\) of a system (was 12); to 13 Collisions: ball bouncing from \(h\) to \(h'\) (was 20); to 15 Torque: Atwood with a massive pulley (was 07). Reworded in place: Newton's 2nd law now \(\sum\vec F = m\vec a\) (constant mass) without \(d\vec p/dt\) (momentum is ch. 4); card \(a(x)\) Why no longer mentions the work-energy theorem. Left as is: linear drag cards in 02 (drag is ch. 3, but the card gives \(a(v)\), so nothing from ch. 3 is needed). Rescan afterwards: only false hits. Rule from now on: a card goes in the subdeck of the LATEST chapter whose ideas it uses.
- Nov 20 (d): Calculus audited page by page against Landesman's full-semester summary (169 pages). 41 cards added in `la_calc/calc_land.py` (native Hebrew, appended at the end, existing subdecks only). Biggest gap: the deck had NO cards for the basic derivative rules (product, quotient, chain, inverse function, \((x^\alpha)'\), \((\ln x)'\), \((a^x)'\), \((\tan x)'\)) and none for the Taylor polynomial, Lagrange remainder or the Maclaurin series of \(\sin, \cos, \ln(1+x)\). They had been left out because Math Methods has them in English (the no-duplicates-between-decks rule); Yadin studies calculus in Hebrew, so they are now repeated in Hebrew ON PURPOSE (Yadin told). Also added: sequence ratio test with limit \(\gt 1\) and \(= 1\) (Yadin asked), quotient of polynomials in \(n\), \(a_n^q\), convergence in the broad sense, B-W for unbounded sequences, partial limit by neighbourhoods, \((1 + 1/d_n)^{d_n}\), \(2 \lt e \lt 3\), limsup of an unbounded sequence, liminf formula, proving Cauchy, ratio-comparison test, ratio test for general series with \(q \gt 1\), Cauchy product and Cauchy's theorem, Taylor-order comparison for series like \(\sum(\frac1n - \sin\frac1n)\), arithmetic of function limits, image of an interval, \([x]\) one-sided continuity, \(x\sin\frac1x\) not differentiable, L'Hopital at \(\infty\), \(f'(a)/g'(a)\) form, sin 0.1 approximation method, Euler's formula, \(a^{m/n}\), graph of a function. `verify_shown_land.py` parses 17 shown formulas (0 mismatches; 32 planted errors caught, 2 harmless misses). Three fronts/answers reworded during review because a formula at the end of a parenthesis flipped in RTL (cards with \(n = 0\), \(x \gt 0\), \(a \gt 0\) inside parentheses at the end of a line): avoid that pattern. Old 266 notes byte-identical, no deck ID changed. Subdeck 10 "(check syllabus)": the summary confirms Cauchy sequences, limsup and uniform continuity ARE in the course; the name was left as is (renaming changes note IDs in the calc build).
- Nov 20 (e): BUG FOUND AND FIXED in `anki_sources_bundle.txt`: the versions uploaded earlier on Nov 20 were built by a script that cut the header at the first "===== FILE: " string, which also appears INSIDE the unpack instructions. Result: broken unpack instructions and 4 missing files (`he_tools.py`, `build_trig.py`, `he_trig.py`, `ANKI_DECKS_HANDOFF.md`), so the Hebrew decks could not be rebuilt from the bundle. Fixed: header cut at the first LINE that starts with "===== FILE: ". Tested: unpacked with the bundle's own instructions and rebuilt all five decks; notes, tags and deck assignments identical to the working tree (457 / 337 / 307 / 167 / 121). When regenerating the bundle, always run this round-trip test on all five decks.
- Nov 20 (f): everything moved into the private GitHub repository `yadinmere/anki-decks` (see "Where everything lives" at the top). Built from the project's newest source; all checks re-run (457 / 337 / 307 / 167 / 121, 0 problems; only the known harmless mutation misses). No card changed in the move.
- Nov 20 (g): Calculus subdeck 09 checked against the course. Neither Landesman's summary nor Uri Reuven's typed EE summary (see section 6) covers convexity, inflection points or asymptotes; both end at the first/second/higher-derivative extremum tests. Cards can't be removed, so the 6 cards on those topics (convexity, inflection point, \(f''=0\) ⇒ inflection?, vertical/horizontal/oblique asymptote) now carry the extra tag `not_in_course` (`NOT_IN_COURSE` at the end of `calc_cards.py`; `build.py` adds `c['extra_tags']`). Yadin suspends them in Anki: Browse > search `tag:not_in_course` > select all > Suspend. The checklist card "חקירת פונקציה: מה בודקים?" was reworded to course material only (no asymptotes, no convexity); same English front, so same GUID. The global max/min on \([a,b]\) card stays: it only uses Weierstrass and Fermat, which are in the course. Checks: verify 0 problems, mutate 13/13, verify_shown_new 7/7, verify_shown_land 32 caught + the 2 known harmless misses, MathJax 1,313 expressions 0 errors, no overflow at 390/360/320, 921 Hebrew blocks all RTL, all 307 GUIDs and deck IDs identical, only the 6 tags and the one reworded card changed.
- Nov 20 (h): Linear Algebra checked against the OFFICIAL BGU syllabus of 201.1.9511 "Linear Algebra for EE 1" (math.bgu.ac.il, same text 2020-2025): fields and complex numbers; linear systems; vector spaces, subspaces, independence, basis, dimension; matrix algebra, inverse, determinant, Cramer; linear maps: kernel, image, matrix representation. So subdeck 02 (complex numbers) IS in the course, and subdeck 10 (eigenvalues, diagonalization) is NOT (it is in the second-semester course): its 21 cards got the tag `not_in_course` (`la_cards.py`), to be suspended in Anki like the Calculus ones. Subdeck names were not changed (that would change note IDs). Then checked against Shachar Ovadia's typed summary book (chapters inside that syllabus only; the book also covers inner products, Gram-Schmidt and minimal polynomials, which were NOT used). 4 cards added in `la_calc/la_book.py`: argument of a complex number (02), identity matrix \(I\) (04; the symbol was used on many cards without a card explaining it), \(\det(\operatorname{adj}A) = (\det A)^{n-1}\) with the note that some books call adj "המטריצה הצמודה" (05), Span(S) is the smallest subspace containing S (07). Checks: verify 0 problems (171 cards; a planned card on \(EA\) was dropped before delivery because card 48's Why already says it), mutate 13/13, verify_shown_new 7/7, MathJax 554 expressions 0 errors, no overflow at 390/360/320, 516 Hebrew blocks all RTL, old 167 GUIDs/fields/deck IDs identical (only the 21 tags changed), screenshots of the new cards checked.

## 6. Course material used

Math Methods lectures 1–11 (Dr. Evgeny Katz), Physics tutorials weeks 1–3, the five-steps sheet, the Physics formula sheet, and the Calculus 1 summary by Landesman (26 lectures, 169 handwritten pages; in the project as `Landesman_summary_part1..5`, scanned images with no text layer, so read them as page images). Also found (Nov 20) in the shared Google Drive folder "Electrical Engineering BGU - Michael Grenader" (Year A > Semester A): Uri Reuven's typed 14-page summary of Calculus 1 for EE definitions and theorems (March 2024), and for Linear Algebra a typed 83-page "ספר מסכם" (Shachar Ovadia, 2011) plus topic exercise booklets with solutions. Not yet added to the project. Physics was also audited against Kleppner & Kolenkow 2nd ed. (from knowledge, not the book itself). Linear Algebra: official syllabus of 201.1.9511 (see Nov 20 h) and Shachar Ovadia's book; no lecture notes of this year's course yet (Yadin's own Goodnotes tutorial notebook is in Drive, see the project doc `claude/GOODNOTES_NOTES.md`). Drive file IDs: Uri Reuven's calculus summary `1H3b_E3XWcVa9T6J5ESl1iibhbxz2lDn8`, Ovadia's LA book `1y48QfVwvQLlSdfgzegrXZh7R2kQzdJhz` (read them with the Google Drive connector; PDFs can't be stored in the project from a chat).

## 7. Open items

- Subdecks marked "(check syllabus)" or "(ahead of lectures)" were not confirmed against the course.
- Linear Algebra: Hebrew terms follow common usage (e.g. the direction of מטריצת מעבר differs between lecturers); compare with the lecturer's definitions.
- Calculus convexity/inflection/asymptote cards and Linear Algebra subdeck 10 are tagged `not_in_course` (Nov 20 g, h). If the lecturer does teach them after all, remove them from `NOT_IN_COURSE` in `calc_cards.py`.
- Calculus audit vs Landesman (Nov 20): about 56 cards teach things the summary doesn't state (mostly logic, inequality and limit tools used without being written down). Kept on purpose; only subdeck 09's out-of-course topics were tagged.
- Math Methods: 6 cards have a formula slightly wider than a 320 px screen (it scrolls sideways; fine at 360 px and up).
- Claude could not open Yadin's Anki folder directly, so the final look inside his own Anki was confirmed only by his screenshots.
