import re, sys, json, html
sys.path.insert(0, '.')
import genanki
from cards import cards, OLD_FRONTS
import re as _re
def _norm(f):  # same transforms card() applies
    f = f.replace('\\"', '"')
    return _re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '\\)', f)
GUID_FRONT = {_norm(k): _norm(v) for k, v in OLD_FRONTS.items()}
assert all(k in {c['front'] for c in cards} for k in GUID_FRONT), [k for k in GUID_FRONT if k not in {c['front'] for c in cards}]

# Nov 27: the deck is Hebrew. cards.py keeps the verified English cards; he_sci.translate() makes the Hebrew copy
# (math by token, byte-identical to the English), and the note ID still comes from the ENGLISH front (c['en'][0]).
sys.path.insert(0, '..')
import he_sci, he_phys
cards, _ = he_sci.translate(cards, he_phys)
json.dump([he_sci.SEG.findall(c[f]) for c in cards for f in ('front', 'back', 'why')], open('he_exprs.json', 'w'))

CSS = """
.card { font-family: -apple-system, 'Segoe UI', Roboto, 'Arial Hebrew', sans-serif; font-size: 22px; text-align: center;
        color: #1d1d1f; background: #ffffff; line-height: 1.5; padding: 12px; direction: rtl; }
.nightMode.card, .night_mode .card { color: #f2f2f2; background: #1e1e1e; }
.deck { font-size: 13px; color: #8a8a8a; margin-bottom: 18px; letter-spacing: .02em; direction: ltr; }
.answer { font-size: 24px; margin-top: 6px; }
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
QFMT = '<div class="deck">{{Deck}}</div><div class="q" dir="rtl">{{Front}}</div>'
AFMT = ('{{FrontSide}}<hr id="answer"><div class="answer" dir="rtl">{{Back}}</div>'
        '{{#Why}}<div class="why" dir="rtl"><span class="why-label">למה:</span> {{Why}}</div>{{/Why}}')
model = genanki.Model(1735204471, "Physics (Q / A / Why)",
                      fields=[{"name": "Front"}, {"name": "Back"}, {"name": "Why"}],
                      templates=[{"name": "Card 1", "qfmt": QFMT, "afmt": AFMT}], css=CSS)

ROOT = "Physics 1 - Mechanics"
from cards import RENAME
_ids = {}
for c in cards:   # deck IDs follow the ORIGINAL first-appearance order (moved cards count at their old subdeck)
    _ids.setdefault(c['guid_sub'], 2104300000 + len(_ids))
decks = {}        # the deck keeps its ID; its name is the renamed one (Nov 21 book order)
for _old, _id in _ids.items():
    name = f"{ROOT}::{RENAME.get(_old, _old)}"
    assert name not in decks, name
    decks[name] = genanki.Deck(_id, name)
for c in cards:
    name = f"{ROOT}::{c['sub']}"
    assert name in decks, name
    tag = re.sub(r"[^A-Za-z0-9]+", "_", c['sub']).strip("_")
    tags = ["physics1", tag] + (["ahead_of_lectures"] if "ahead of lectures" in c['sub'] else []) + (["moved_20nov"] if c.get('moved') else [])
    decks[name].add_note(genanki.Note(model=model, fields=[c['front'], c['back'], c['why']],
                                      guid=genanki.guid_for("phys1", c['guid_sub'], GUID_FRONT.get(c['en'][0], c['en'][0])), tags=tags))
out = "/home/claude/Physics_1_Mechanics.apkg"
genanki.Package(list(decks.values())).write_to_file(out)
for k, v in decks.items(): print(f"{len(v.notes):3d}  {k.split('::')[1]}")
print("total", len(cards), "->", out)

# preview page for the render check (same template + CSS, MathJax like Anki)
def render_card(front, back, why, deckname):
    # exactly what Anki does: fill QFMT, put it in {{FrontSide}} of AFMT, handle {{#Why}}...{{/Why}}
    q = QFMT.replace('{{Deck}}', html.escape(deckname)).replace('{{Front}}', front)
    a = AFMT.replace('{{FrontSide}}', q).replace('{{Back}}', back)
    a = re.sub(r'\{\{#Why\}\}(.*?)\{\{/Why\}\}', (lambda m: m.group(1).replace('{{Why}}', why)) if why else '', a, flags=re.S)
    return a
rows = []
for i, c in enumerate(cards):
    # Anki's reviewer: <body class="card card1"> ... <div id="qa" dir="auto"> card </div>   (aqt/reviewer.py)
    rows.append(f'<div class="card card1" id="c{i}" style="width:360px;border:1px solid #ddd;margin:8px;display:inline-block;vertical-align:top">'
                f'<div class="qa" dir="auto">{render_card(c["front"], c["back"], c["why"], f"{ROOT}::{c['sub']}")}</div></div>')
page = f"""<!doctype html><html dir="ltr"><head><meta charset="utf-8"><style>{CSS}</style>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],packages:['base','ams']}},startup:{{typeset:true}}}};</script>
<script src="../mj/node_modules/mathjax-full/es5/tex-chtml.js"></script></head>
<body style="margin:0;background:#f4f4f4">{''.join(rows)}</body></html>"""
open('preview.html', 'w').write(page)
