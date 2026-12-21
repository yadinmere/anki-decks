"""Build the five self-contained Focus packages from the adjacent card source."""
from pathlib import Path
import genanki, html, json, re, sqlite3, tempfile, time, zipfile

ROOT = Path(__file__).resolve().parent
NAMES = dict(P="Physics_1_Mechanics", C="Calculus_1", L="Linear_Algebra_1",
             T="Trig_Identities", M="Mathematical_Methods_in_Physics")
CSS = """
.card {background:#fafbf9;color:#18282e;font:21px/1.52 Arial,sans-serif;text-align:center;margin:0;padding:0;}
.focus {max-width:34rem;margin:auto;padding:clamp(10px,4vw,25px);direction:rtl;}
.q,.a,.why {overflow-wrap:break-word;direction:rtl;unicode-bidi:isolate;}
.q {font-weight:500;padding:7px 0;}
#answer {border:0;height:1px;background:#cbd6d7;margin:15px auto 18px;width:70%;}
.a {color:#00695e;font-size:1.08em;font-weight:600;}
.why {font-size:.85em;line-height:1.54;color:#475d65;margin:14px auto 0;}
.unit {font-size:13px;color:#667981;margin:22px auto 0;}
.math,mjx-container {direction:ltr!important;unicode-bidi:isolate;position:relative;}
.math {display:inline-block;vertical-align:middle;padding:.15em .08em;overflow:visible!important;white-space:nowrap;}
.math mjx-container {margin:0!important;overflow:visible!important;}
.math,.math mjx-container {scrollbar-width:none;}
.math::-webkit-scrollbar,.math mjx-container::-webkit-scrollbar {display:none!important;width:0;height:0;}
.q,.a,.why {overflow-x:auto;scrollbar-width:none;}
.q::-webkit-scrollbar,.a::-webkit-scrollbar,.why::-webkit-scrollbar {width:0;height:0;}
mjx-assistive-mml {left:0!important;right:0!important;max-width:100%!important;}
.nightMode.card,.night_mode.card {background:#182227;color:#f2f6f5;}
.nightMode .a,.night_mode .a {color:#74e1c3;}
.nightMode .why,.night_mode .why {color:#cad9dd;}
.nightMode .unit,.night_mode .unit {color:#9fb5bd;}
.nightMode #answer,.night_mode #answer {background:#486068;}
@media(max-width:420px){.card{font-size:19px}.focus{padding:11px}.why{font-size:17px}}
"""
Q = '<div class="q" dir="rtl">{{Question}}</div>'
FRONT = '<main class="focus">'+Q+'</main>'
BACK = '''<main class="focus">'''+Q+'''<hr id="answer">
<div class="a" dir="rtl">{{Answer}}</div>
{{#Reason}}<div class="why" dir="rtl">{{Reason}}</div>{{/Reason}}
<div class="unit" dir="rtl">{{Lesson}}</div></main>'''
MODEL=genanki.Model(1864598712,"Focus • Hebrew recall v1",
    fields=[{"name":s} for s in ("Question","Answer","Reason","Lesson","Key")],
    templates=[{"name":"Recall","qfmt":FRONT,"afmt":BACK}],css=CSS)

def render(s):
    parts=re.split(r'(\\\(.*?\\\))',s)
    for i,p in enumerate(parts):
        t=html.escape(p,quote=False)
        if i%2:
            parts[i]='<span class="math" dir="ltr">'+t+'</span>'
        else:
            parts[i]=t.replace(' ~ ','<br>')
    return ''.join(parts)

def build():
    notes=[json.loads(s) for s in (ROOT/'cards.jsonl').read_text(encoding='utf-8').splitlines() if s]
    assert len({n['key'] for n in notes})==len(notes)
    for idx,(course,filename) in enumerate(NAMES.items()):
        rows=[n for n in notes if n['course']==course]
        if not rows: continue
        # Anki writes one deck at a time. A split lesson would assign IDs
        # to the wrong notes because the serial list follows source order.
        seen=set()
        previous=None
        for row in rows:
            lesson=row['lesson']
            if lesson!=previous:
                if lesson in seen:
                    raise ValueError(f"{course}: lesson {lesson} is split into several blocks")
                seen.add(lesson)
                previous=lesson
        decks={}
        for due,n in enumerate(rows,1):
            topic=n['lesson'];num=int(topic.split()[0])
            if topic not in decks:
                decks[topic]=genanki.Deck(1864599000+100*idx+num,
                    'BGU Focus::'+n['title']+'::'+topic)
            fields=[render(n[v]) for v in ('q','a','w')]+[topic,n['key']]
            decks[topic].add_note(genanki.Note(model=MODEL,fields=fields,
                guid=genanki.guid_for('bgu-focus-v1',n['key']),due=due,
                tags=['bgu_focus',f'focus::{filename}::{num:02d}']))
        target=ROOT.parent/(filename+'_Focus.apkg')
        with tempfile.TemporaryDirectory() as tmp:
            db=Path(tmp)/'collection.anki2'
            # Keep IDs independent of a note's position within its lesson.
            serials=[n['serial'] for n in rows]
            assert len(set(serials))==len(rows) and min(serials)>=0 and max(serials)<25000
            ids=(1758234000000+idx*50000+2*j+i for j in serials for i in (0,1))
            with sqlite3.connect(db) as con:
                genanki.Package(list(decks.values())).write_to_db(con.cursor(),time.time()-10+idx*2,ids)
            con.close()
            with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
                z.write(db,db.name)
                z.writestr('media','{}')
        print(target.name,len(rows),'cards in',len(decks),'lessons')
if __name__=='__main__':build()
