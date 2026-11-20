# Anki decks: handoff file (state on 20 Nov 2026, after the K&K ch. 4 cards, moved to GitHub)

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

**The private GitHub repository `anki-decks` is the only source of truth.** Every chat starts by cloning it and ends by pushing to it. Don't take decks or source from Drive, old chat attachments or zip files: those are copies and go out of date.

```
src/      all source (cards, Hebrew layer, build and check scripts)
decks/    the five finished .apkg files, always the latest build
cards/    a readable text copy of every card (made by src/tools/export_cards.py; never edit by hand)
HANDOFF.md  this file
```

Workflow for any change:
1. Clone (or pull) the repository.
2. Change the source in `src/` (never the `.apkg` or the `cards/` text).
3. Run all checks in section 4. Build the changed deck(s), copy the new `.apkg` from `/home/claude/` into `decks/`, then run `python3 src/tools/export_cards.py`.
4. Commit with a message that says which cards changed and why, and push.
5. Make a GitHub release with the five `.apkg` files attached, so Yadin can download them from his phone (release name = the date).
6. In the claude.ai project "Anki Cards", replace `claude/ANKI_DECKS_HANDOFF.md` and the changed `claude/cards_<Deck>.md` files with the new versions, so the project stays in step. The project holds only those text files plus the course PDFs; it's for asking questions about cards, not for building.

If two chats work at the same time, pull before pushing; Git will show a conflict instead of silently losing work.

## 1. Who and what

- Yadin, first-year EE + physics double degree, Ben Gurion University. Studies with Anki on Windows desktop, iPad and Android.
- Five decks, all generated from Python source with `genanki`. Never edit cards inside Anki; change the source, rebuild, and import over the existing deck (progress is kept because note IDs don't change).

| Deck | File | Cards | Language | Without "Why" |
|---|---|---|---|---|
| Calculus 1 (חדו"א 1) | `Calculus_1.apkg` | 266 | Hebrew only | 0 |
| Linear Algebra 1 | `Linear_Algebra_1.apkg` | 167 | Hebrew only | 0 |
| Trig Identities | `Trig_Identities.apkg` | 121 | Hebrew only | 0 |
| Physics 1 (Mechanics) | `Physics_1_Mechanics.apkg` | 415 | English | 43 |
| Mathematical Methods in Physics | `Mathematical_Methods_in_Physics.apkg` | 337 | English (Hebrew term in brackets) | 43 |

Total: 1,306 cards. The 86 English cards still without a "Why" are ones where it would add nothing (units, plain definitions, notation).

## 2. Card rules (Yadin's standing preferences)

1. **Being 100% correct matters most.** Every formula is checked in code before delivery.
2. One fact per card. One-line answer. "Why" of at most 2 short sentences, in plain language. Always explain why when it helps.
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
| Physics | `phys/cards.py`, `phys/why_add.py`, `phys/ch4_cards.py` (K&K ch. 4, subdecks 20-21) | `cd phys && python3 verify.py && python3 verify_shown_ch4.py && python3 build.py` |
| Math Methods | `mm/cards.py`, `mm/why_add.py` | `cd mm && python3 verify.py && python3 build.py` |
| Calculus | `la_calc/calc_cards.py` (English source), `he_calc.py` (Hebrew), `calc_new.py` (native Hebrew cards), `calc_why.py` | `cd la_calc && python3 verify.py calc_cards && python3 build.py calc_cards` |
| Linear Algebra | `la_calc/la_cards.py`, `he_la.py`, `la_new.py`, `la_why.py` | same with `la_cards` |
| Trig | `build_trig.py`, `he_trig.py`, `trig_why.py` | `python3 build_trig.py > log` (don't pipe to `head`) |

Builds write to `/home/claude/<Deck>.apkg`; copy them into `decks/` before committing.

### Note IDs (do not break)

- GUID = `genanki.guid_for(prefix, subdeck, ENGLISH front)`. Prefixes: `trig`, `phys1`, `mathmethods`, `calc1`, `linalg1`.
- Hebrew cards keep the English front as the ID key (`guid_front`); the visible text is Hebrew.
- If a front must be reworded, map the new front to the old one (`OLD_FRONTS` in `phys/cards.py`, `GUID_FRONT` in `build_trig.py`).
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
2. `la_calc/mutate.py`, `phys/verify_shown.py`, `phys/verify_shown_tn.py`, `phys/verify_shown_ch4.py`, `la_calc/verify_shown_new.py` (planted errors must be caught; `verify_shown_ch4.py` leaves 5 known uncaught mutations that only touch labels it doesn't parse, \(\vec r_1'\)/\(\vec r_2'\) and \(dM\)/\(dm\): check those by eye).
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
- Nov 20: everything moved into one private GitHub repository (see "Where everything lives" at the top). No card changed in the move.

## 6. Course material used

Math Methods lectures 1–11 (Dr. Evgeny Katz), Physics tutorials weeks 1–3, the five-steps sheet, the Physics formula sheet, and Yadin's handwritten Calculus 1 summary (26 lectures). **No Linear Algebra course material was provided**: that deck follows a standard first course, so check it against the real syllabus.

## 7. Open items

- Subdecks marked "(check syllabus)" or "(ahead of lectures)" were not confirmed against the course.
- Linear Algebra: Hebrew terms follow common usage (e.g. the direction of מטריצת מעבר differs between lecturers); compare with the lecturer's definitions.
- Calculus card on convexity: the names קמורה/קעורה differ between courses; the card says so.
- Math Methods: 6 cards have a formula slightly wider than a 320 px screen (it scrolls sideways; fine at 360 px and up).
- Claude could not open Yadin's Anki folder directly, so the final look inside his own Anki was confirmed only by his screenshots.
