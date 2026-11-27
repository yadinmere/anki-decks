# Hebrew layer for the Physics 1 and Math Methods decks (Nov 27, 2026).
# Same idea as he_tools.py (used by Calculus / Linear Algebra): the Hebrew text refers to the VERIFIED English math
# by token (@f0 / @b0 / @w0 = math segments of the English front / back / why; @b0#1 = approved split, see SPLITS),
# so the math on a Hebrew card is byte-for-byte the math the truth checks verified. The English cards in cards.py
# stay the checked source; build.py calls translate() and builds the deck from the Hebrew copy.
#
# Extra for these two decks (Yadin, Nov 27): the English term of a concept appears ONCE in the deck, in brackets,
# on the card that defines it. Written [[momentum]] in the Hebrew text; rendered as an isolated left-to-right span.
#
# Per-deck translation module (he_phys.py / he_mm.py) provides:
#   HE        list, one (front, back, why) per English card, same order as cards.py; None = keep the card as it is (KEEP)
#   NEW_MATH  {card index: [exact new math segments written directly as \( ... \)]}  (reviewed by hand; no Hebrew inside)
#   SPLITS    {card index: {"b0": [part0, part1]}}  parts must join back to the original segment exactly
#   DROP      {card index: ["w1", ...]}  English segments deliberately not shown (must be justified in a comment)
import copy, re
import he_tools

TERM = re.compile(r'\[\[([^\[\]]+)\]\]')
SEG = he_tools.SEG
HEB = re.compile('[\u0590-\u05FF]')
SYMS = '⇒⇐→←↔⇔×≤≥≠±≈∞·√∫∑°−'

def term_html(m):
    return f'(<span dir="ltr" lang="en" style="unicode-bidi:isolate">{m.group(1)}</span>)'

def plain(s):
    s = re.sub(r'<.*?>', '', s)
    return SEG.sub(lambda m: re.sub(r'\\begin\{.*?\}|\\end\{.*?\}|\\[a-zA-Z]+|[{}^_&]', '', m.group(1)), s)

def card_problems(idx, en, he_fields, filled, newmath_allowed):
    """en: (front, back, why) English; he_fields: raw Hebrew with tokens; filled: Hebrew with math filled in (before HTML wrap)."""
    rep = []
    txt = ' '.join(filled)
    for name, e, h in zip(('front', 'back', 'why'), en, filled):
        if bool(e.strip()) != bool(h.strip()): rep.append(f"{name}: English is {'empty' if not e.strip() else 'non-empty'} but Hebrew is not")
        if h.count(r'\(') != h.count(r'\)'): rep.append(f"{name}: unbalanced \\( \\)")
        # English words outside math -> Hebrew words must be there too (a field that is only math may stay only math)
        if re.search(r'[A-Za-z]{2,}', SEG.sub('', re.sub(r'<.*?>', '', e))) and not HEB.search(h):
            rep.append(f"{name}: English has words but the Hebrew has no Hebrew text")
        if e.count('<br>') != h.count('<br>'): rep.append(f"{name}: {e.count('<br>')} line breaks in English, {h.count('<br>')} in Hebrew")
    if any(HEB.search(m) for m in SEG.findall(txt)): rep.append("Hebrew inside math (MathJax renders it backwards)")
    if '@' in txt: rep.append("leftover @ token")
    outside = SEG.sub(' ', re.sub(r'<[^>]*>', '', TERM.sub(' ', txt)))
    if re.search(r'[A-Za-z]', outside): rep.append("Latin letters outside math: " + ' '.join(re.findall(r'[A-Za-z]+', outside)))
    if re.search('[\u0370-\u03FF]', outside): rep.append("Greek letter outside math")
    if any(ch in outside for ch in SYMS): rep.append("math symbol outside math (bidi risk): " + ''.join(ch for ch in outside if ch in SYMS))
    if re.search(r'\d\s*[,.:/]\s*\d', outside): rep.append("number list / decimal outside math (bidi risk)")
    if re.search(r'(?<![\u0590-\u05FF])-\s*\d', outside): rep.append("minus sign before a number outside math (bidi risk)")
    if re.search(r'-\\\(\s*-', txt): rep.append('prefix "ב-/ל-/..." directly before a negative number (reword)')
    if re.search(r'\\\)\s*\)', txt): rep.append("formula at the very end of a parenthesis (renders in the wrong place in RTL; reword)")
    for t in TERM.findall(txt):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 '\-]*[A-Za-z0-9]|[A-Za-z]", t): rep.append(f"bad English term [[{t}]]")
    # math written directly in the translation must be whitelisted exactly
    newm = [s for x in he_fields for s in SEG.findall(x)]
    allowed = list(newmath_allowed)
    if sorted(newm) != sorted(allowed): rep.append(f"new math {newm} differs from NEW_MATH entry {allowed}")
    # card rules (same as verify.py): one-line answer, Why of at most 2 sentences
    if len(plain(filled[1])) > 110: rep.append(f"answer too long ({len(plain(filled[1]))} chars)")
    if len(re.findall(r'[.!?](\s|$)', plain(filled[2]))) > 2: rep.append("why has more than 2 sentences")
    return rep

def fill_card(idx, c, he, SPLITS, DROP):
    src = {'f': he_tools.segs(c['front']), 'b': he_tools.segs(c['back']), 'w': he_tools.segs(c['why'])}
    used = set()
    filled = tuple(he_tools.lt(he_tools.fill(x, src, used, idx, SPLITS.get(idx))) for x in he)
    allseg = {(k, i) for k in 'fbw' for i in range(len(src[k]))}
    dropped = {(t[0], int(t[1:])) for t in DROP.get(idx, ())}
    missing = allseg - used - dropped
    return filled, missing, dropped & used

def translate(cards, mod, strict=True):
    """Return (hebrew_cards, problems). cards is not modified."""
    HE, NEW_MATH = mod.HE, getattr(mod, 'NEW_MATH', {})
    SPLITS, DROP, KEEP = getattr(mod, 'SPLITS', {}), getattr(mod, 'DROP', {}), getattr(mod, 'KEEP', set())
    assert len(HE) == len(cards), f"{len(HE)} translations for {len(cards)} cards"
    out, probs, terms = [], [], {}
    W = lambda x: f'<div dir="rtl">{x}</div>' if x else x    # empty Why stays empty ({{#Why}} must stay false)
    for idx, (c, he) in enumerate(zip(cards, HE)):
        n = copy.copy(c)
        n['en'] = (c['front'], c['back'], c['why'])
        if he is None:
            if idx not in KEEP: probs.append((idx, "no translation (None) but not in KEEP"))
            # kept card (Hebrew term -> English term): question right-to-left, English answer left-to-right
            n['front'] = W(c['front'])
            n['back'] = f'<div dir="ltr">{c["back"]}</div>' if c['back'] else ''
            out.append(n); continue
        if idx in KEEP: probs.append((idx, "in KEEP but has a translation"))
        assert isinstance(he, tuple) and len(he) == 3, f"#{idx}: entry must be a (front, back, why) tuple"
        try:
            filled, missing, dropused = fill_card(idx, c, he, SPLITS, DROP)
        except (AssertionError, KeyError, IndexError) as e:
            probs.append((idx, f"token error: {e}")); out.append(n); continue
        r = card_problems(idx, n['en'], he, filled, NEW_MATH.get(idx, ()))
        if missing: r.append(f"English math not shown on the Hebrew card: {sorted(missing)}")
        if dropused: r.append(f"segment listed in DROP but used: {sorted(dropused)}")
        probs += [(idx, m) for m in r]
        for t in TERM.findall(' '.join(filled)): terms.setdefault(t.lower(), []).append(idx)
        hf, hb, hw = (TERM.sub(term_html, x) for x in filled)
        n['front'], n['back'], n['why'] = W(hf), W(hb), W(hw)
        n['he_plain'] = filled
        out.append(n)
    for t, where in terms.items():
        if len(where) > 1: probs.append((where[0], f"English term [[{t}]] appears on {len(where)} cards {where} (once per deck)"))
    fronts = {}
    for idx, n in enumerate(out):
        key = (n['sub'], n['front'])
        if key in fronts: probs.append((idx, f"same Hebrew front as card #{fronts[key]} in the same subdeck"))
        fronts[key] = idx
    if strict and probs:
        raise AssertionError("Hebrew translation problems:\n" + "\n".join(f"  #{i}: {m}" for i, m in probs))
    return out, probs
