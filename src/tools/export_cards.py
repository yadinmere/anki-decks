"""Write a readable text copy of every card: decks/<Deck>.apkg -> cards/cards_<Deck>.md.

Run from the repository root after every build:  python3 src/tools/export_cards.py
The text copies are for reading and searching only; the source in src/ is what builds the decks.
"""
import html
import json
import os
import re
import sqlite3
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DECKS = [
    ('Calculus_1', 'Calculus 1 (חדו״א 1), Hebrew'),
    ('Linear_Algebra_1', 'Linear Algebra 1, Hebrew'),
    ('Trig_Identities', 'Trig Identities, Hebrew'),
    ('Physics_1_Mechanics', 'Physics 1 (Mechanics), English'),
    ('Mathematical_Methods_in_Physics', 'Mathematical Methods in Physics, English'),
]


def clean(s):
    s = re.sub(r'<br\s*/?>', ' / ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()


def export(name, title):
    d = tempfile.mkdtemp()
    zipfile.ZipFile(os.path.join(ROOT, 'decks', f'{name}.apkg')).extract('collection.anki2', d)
    c = sqlite3.connect(os.path.join(d, 'collection.anki2'))
    decks = json.loads(c.execute('select decks from col').fetchone()[0])
    rows = c.execute('select n.id, n.flds, c.did from notes n join cards c on c.nid = n.id order by n.id').fetchall()
    seen, bydeck = set(), {}
    for nid, flds, did in rows:
        if nid in seen:
            continue
        seen.add(nid)
        bydeck.setdefault(decks[str(did)]['name'], []).append(flds.split('\x1f'))
    lines = [f'# {title}: all cards (text copy)', '',
             f'{len(seen)} cards. Read-only copy of `decks/{name}.apkg`, made by `src/tools/export_cards.py`. '
             'Edit the source in `src/`, never this file. Math is in LaTeX; " / " marks a line break on the card.', '']
    i = 0
    for dk in sorted(bydeck):
        lines += [f'## {dk.split("::", 1)[-1]}', '']
        for f in bydeck[dk]:
            i += 1
            lines.append(f'{i}. **Q:** {clean(f[0])}')
            lines.append(f'   **A:** {clean(f[1])}')
            if clean(f[2]):
                lines.append(f'   **Why:** {clean(f[2])}')
            lines.append('')
    out = os.path.join(ROOT, 'cards', f'cards_{name}.md')
    open(out, 'w', encoding='utf8').write('\n'.join(lines))
    return len(seen)


if __name__ == '__main__':
    for name, title in DECKS:
        print(name, export(name, title))
