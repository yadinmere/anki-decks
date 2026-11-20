import sys, os, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import he_tools
def hebrew(cards, modname):
    m = importlib.import_module(modname)
    def get(c): return (c['sub'], c['front'], c['back'], c['why'])
    def put(c, f, b, w, en_front):
        c['en'] = (c['front'], c['back'], c['why'])
        c['guid_front'] = en_front          # note ID stays the English one -> progress kept
        # right-to-left set inside the card text itself, so it works even if Anki keeps an older note type template
        W = lambda x: f'<div dir="rtl">{x}</div>' if x else x   # empty Why stays empty ({{#Why}} must stay false)
        S = lambda x: f'<span dir="rtl">{x}</span>' if x else x  # Why: inline, so it stays on the same line as "למה:"
        c['front'], c['back'], c['why'] = W(f), W(b), W(w)
    old = [c for c in cards if 'he' not in c]          # original cards: Hebrew text comes from the token file
    native = [c for c in cards if 'he' in c]           # cards written directly in Hebrew (front in English only for the note ID)
    rep = he_tools.apply(old, m.HE, m.NEW_MATH, get, put, m.DROP, getattr(m, "SPLITS", None))
    for c in native:
        f, b, w = (he_tools.lt(x) for x in c['he'])
        rep += he_tools.native_check(c['front'], (f, b, w))
        put(c, f, b, w, c['front'])
    # final clarity audit (Nov 12): Why texts for cards that had none, from calc_why.py / la_why.py (key = card index)
    try: wm = importlib.import_module(modname.replace('he_', '') + '_why').WHY
    except ModuleNotFoundError: wm = {}
    for i, w in wm.items():
        c = cards[i]
        if c['why']: rep.append((i, "why file: card already has a Why")); continue
        w = he_tools.lt(w)
        rep += he_tools.native_check(f"why[{i}]", (w,))
        c['why'] = f'<div dir="rtl">{w}</div>'
    if rep: raise AssertionError("Hebrew translation problems:\n" + "\n".join(f"  #{i}: {msg}" for i, msg in rep))
