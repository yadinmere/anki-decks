import re, sys, json, html
sys.path.insert(0, '.')
import genanki
import importlib
CFG = {'calc_cards': (1735204473, 'Calculus (Q / A / Why)', 'Calculus 1', 2104500000, 'calc1', '/home/claude/Calculus_1.apkg'),
       'la_cards': (1735204474, 'Linear Algebra (Q / A / Why)', 'Linear Algebra 1', 2104600000, 'linalg1', '/home/claude/Linear_Algebra_1.apkg')}
MID, MNAME, ROOT, DBASE, PFX, out = CFG[sys.argv[1]]
cards = importlib.import_module(sys.argv[1]).cards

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
model = genanki.Model(MID, MNAME,
                      fields=[{"name": "Front"}, {"name": "Back"}, {"name": "Why"}],
                      templates=[{"name": "Card 1", "qfmt": QFMT, "afmt": AFMT}], css=CSS)

decks = {}
for c in cards:
    name = f"{ROOT}::{c['sub']}"
    if name not in decks:
        decks[name] = genanki.Deck(DBASE + len(decks), name)
    tag = re.sub(r"[^A-Za-z0-9]+", "_", c['sub']).strip("_")
    tags = [PFX, tag] + (["check_syllabus"] if "check syllabus" in c['sub'] else []) + (["mistake"] if c['mistake'] else []) + c.get('extra_tags', [])
    decks[name].add_note(genanki.Note(model=model, fields=[c['front'], c['back'], c['why']],
                                      guid=genanki.guid_for(PFX, c['sub'], c.get('guid_front', c['front'])), tags=tags))
genanki.Package(list(decks.values())).write_to_file(out)
for k, v in decks.items(): print(f"{len(v.notes):3d}  {k.split('::')[1]}")
print("total", len(cards), "->", out)

# preview page for the render check (same template + CSS, MathJax like Anki)
rows = []
def render_card(front, back, why, deckname):
    # exactly what Anki does: fill QFMT, put it in {{FrontSide}} of AFMT, handle {{#Why}}...{{/Why}}
    q = QFMT.replace('{{Deck}}', html.escape(deckname)).replace('{{Front}}', front)
    a = AFMT.replace('{{FrontSide}}', q).replace('{{Back}}', back)
    a = re.sub(r'\{\{#Why\}\}(.*?)\{\{/Why\}\}', (lambda m: m.group(1).replace('{{Why}}', why)) if why else '', a, flags=re.S)
    return a
for i, c in enumerate(cards):
    # Anki's reviewer: <body class="card card1"> ... <div id="qa" dir="auto"> card </div>   (aqt/reviewer.py)
    rows.append(f'<div class="card card1" id="c{i}" style="width:360px;border:1px solid #ddd;margin:8px;display:inline-block;vertical-align:top">'
                f'<div class="qa" dir="auto">{render_card(c["front"], c["back"], c["why"], f"{ROOT}::{c['sub']}")}</div></div>')
page = f"""<!doctype html><html dir="ltr"><head><meta charset="utf-8"><style>{CSS}</style>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],packages:['base','ams']}},startup:{{typeset:true}}}};</script>
<script src="../mj/node_modules/mathjax-full/es5/tex-chtml.js"></script></head>
<body style="margin:0;background:#f4f4f4">{''.join(rows)}</body></html>"""
open(f'preview_{sys.argv[1]}.html', 'w').write(page)
