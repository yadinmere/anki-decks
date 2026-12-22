# Focus card source

Each UTF-8 line in `cards.jsonl` contains one note. Fields are `course`, `title`, `lesson`, `key`, `serial`, `q` (question), `a` (short answer) and `w` (explanation). Use inline Anki MathJax and a spaced tilde for a deliberate line break.

Keep the existing global key and course-specific serial number when editing a note. Assign a fresh key and an unused integer serial from 0 through 24999 in that course to each new question. Keep course order in `NAMES` and lesson number prefixes stable to preserve numeric identifiers. File order within each course sets the initial study order. Updated collections keep their existing schedules and may show new cards at the end of the queue.

Run `python -m pip install genanki==0.13.1` and then `python build.py` in this directory. The build writes the five Focus packages one level up. The original decks are neither read nor written.

## Figures and optional questions

`figures.py` generates 20 inline SVG diagrams keyed by note ID. The builder adds them to the Reason field on the answer side. The drawings use no network resources or separate media files. The renderer keeps Hebrew prefixes and adjacent punctuation attached to formulas in paragraphs.

The four earlier rocket subquestions are identified in `OPTIONAL_STEPS`. Their package cards are suspended and carry the tag `focus_rocket_steps`. Importing without scheduling can leave these cards active. Search for `tag:focus_rocket_steps -is:suspended` to find them. The combined question `P287a3post2` remains active.

For a release, build all five packages together. Test a clean import and a repeated import over a previous version in temporary collections. Check note and card IDs, GUIDs, lesson assignments, review history, both sides of the cards, and MathJax rendering at narrow widths. Keep one contiguous block per lesson.
