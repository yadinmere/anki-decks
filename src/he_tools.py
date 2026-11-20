# Hebrew translation layer.
# Translations reference the verified English math by token instead of retyping it:
#   @f0, @f1 ... = the math segments \( ... \) of the English FRONT, in order
#   @b0 ...      = segments of the English BACK,  @w0 ... = segments of the English WHY
# So the math on a Hebrew card is byte-for-byte the math that the truth checks verified.
# Any new math written directly as \( ... \) in a translation must be listed in NEW_MATH (and is reviewed separately).
import re
SEG = re.compile(r'\\\((.*?)\\\)', re.S)
TOK = re.compile(r'@([fbw])(\d+)(?:#(\d+))?')
def segs(s): return SEG.findall(s)
def templ(s, p):
    i = iter(range(1000))
    return SEG.sub(lambda m: f'@{p}{next(i)}', s)
def lt(s): return SEG.sub(lambda mm: '\\(' + mm.group(1).replace('<', r'\lt ').replace('>', r'\gt ') + '\\)', s)
def fill(he, src, used, key, splits=None):
    # @b0#1 = part 1 of English segment b0, split for narrow phones (SPLITS); the parts must join back to the original exactly
    def rep(m):
        k, i = m.group(1), int(m.group(2))
        if i >= len(src[k]): raise AssertionError(f"{key}: token @{k}{i} does not exist")
        used.add((k, i))
        if m.group(3) is None: return '\\(' + src[k][i] + '\\)'
        parts = (splits or {})[f"{k}{i}"]
        if re.sub(r'\s|\\ ', '', ''.join(parts)) != re.sub(r'\s|\\ ', '', src[k][i]):
            raise AssertionError(f"{key}: split of @{k}{i} does not join back to the original: {parts} vs {src[k][i]}")
        return '\\(' + parts[int(m.group(3))] + '\\)'
    return TOK.sub(rep, he)
def apply(cards, HE, NEW_MATH=(), get=None, put=None, DROP=None, SPLITS=None, SAFE=()):
    # SAFE: trivial new math allowed anywhere (single letters / function names), listed per deck
    DROP = DROP or {}; SPLITS = SPLITS or {}
    """cards: list; get(c)->(sub, front, back, why); put(c, front, back, why, en_front)."""
    assert len(HE) == len(cards), f"{len(HE)} translations for {len(cards)} cards"
    report = []
    for idx, (c, he) in enumerate(zip(cards, HE)):
        sub, f, b, w = get(c)
        src = {'f': segs(f), 'b': segs(b), 'w': segs(w)}
        used = set()
        hf, hb, hw = (lt(fill(x, src, used, idx, SPLITS.get(idx))) for x in he)
        allseg = {(k, i) for k in 'fbw' for i in range(len(src[k]))}
        # every English formula must appear somewhere on the Hebrew card (nothing silently dropped)
        missing = allseg - used - {(t[0], int(t[1:])) for t in DROP.get(idx, ())}
        newm = [s for x in he for s in segs(x)]
        if missing: report.append((idx, f"unused English math: {sorted(missing)}"))
        if any(re.search('[\u0590-\u05FF]', m_) for m_ in segs(hf + hb + hw)): report.append((idx, "Hebrew inside math (MathJax renders it backwards)"))
        newm = [m_ for m_ in newm if m_ not in SAFE]
        if newm and idx not in NEW_MATH: report.append((idx, f"new math not whitelisted: {newm}"))
        if '@' in hf + hb + hw: report.append((idx, "leftover @ token"))
        outside = SEG.sub('', re.sub(r'<[^>]*>', '', hf + hb + hw))
        if re.search(r'[A-Za-z]', outside): report.append((idx, "Latin letters outside math: " + ' '.join(re.findall(r'[A-Za-z]+', outside))))
        if re.search('[⇒⇐→←↔⇔×≤≥≠]', outside): report.append((idx, "arrow/symbol outside math (bidi risk): " + ''.join(re.findall('[⇒⇐→←↔⇔×≤≥≠]', outside))))
        if re.search(r'\d\s*[,.]\s*\d', outside): report.append((idx, "number list outside math (bidi risk)"))
        put(c, hf, hb, hw, f)
    return report
def view(cards, get):
    out = []
    for idx, c in enumerate(cards):
        sub, f, b, w = get(c)
        out.append(f"#{idx} [{sub}]\n F: {templ(f, 'f')}\n   {segs(f)}\n B: {templ(b, 'b')}\n   {segs(b)}\n W: {templ(w, 'w')}\n   {segs(w)}")
    return '\n'.join(out)

def native_check(key, fields):
    """Checks for cards written directly in Hebrew (no English source text): same layout rules as apply()."""
    rep = []
    txt = ''.join(fields)
    for x in fields:
        if x.count(r'\(') != x.count(r'\)'): rep.append((key, "unbalanced \\( \\)"))
    if any(re.search('[֐-׿]', m_) for m_ in segs(txt)): rep.append((key, "Hebrew inside math (MathJax renders it backwards)"))
    outside = SEG.sub('', re.sub(r'<[^>]*>', '', txt))
    if re.search(r'[A-Za-z]', outside): rep.append((key, "Latin letters outside math: " + ' '.join(re.findall(r'[A-Za-z]+', outside))))
    if re.search('[⇒⇐→←↔⇔×≤≥≠]', outside): rep.append((key, "arrow/symbol outside math (bidi risk)"))
    if re.search(r'\d\s*[,.]\s*\d', outside): rep.append((key, "number list outside math (bidi risk)"))
    if '@' in txt: rep.append((key, "stray @"))
    return rep
