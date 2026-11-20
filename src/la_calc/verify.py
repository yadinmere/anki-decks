import re, sys, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, '.')
import importlib; cards = importlib.import_module(sys.argv[1]).cards
problems = []
def prob(c, msg): problems.append(f"[{c['sub']}] {re.sub('<.*?>', '', c['front'])[:70]} :: {msg}")
checked = 0
for c in cards:
    if c['check'] is None: continue
    try:
        ok = c['check']()
        if ok is False: prob(c, "CHECK returned False")
        checked += 1
    except Exception as e:
        prob(c, "CHECK FAILED: " + (str(e) or repr(e))[:220])
def plain(s):
    s = re.sub(r'<.*?>', '', s)
    s = re.sub(r'\\\((.*?)\\\)', lambda m: re.sub(r'\\begin\{.*?\}|\\end\{.*?\}|\\[a-zA-Z]+|[{}^_&]', '', m.group(1)), s)
    return s
seen = set()
for c in cards:
    key = (c['sub'], c['front'])
    if key in seen: prob(c, "duplicate front")
    seen.add(key)
    for fld in ('front', 'back', 'why'):
        s = c[fld]
        if '\\"' in s: prob(c, f"stray backslash-quote in {fld}")
        if s.count(r'\(') != s.count(r'\)'): prob(c, f"unbalanced \\( \\) in {fld}")
        for seg in re.findall(r'\\\((.*?)\\\)', s):
            if seg.count('{') != seg.count('}'): prob(c, f"unbalanced braces in {fld}: {seg}")
            if '<' in seg or '>' in seg: prob(c, f"raw < or > in math in {fld}")
    L = len(plain(c['back']))
    if L > 110: prob(c, f"answer too long ({L}): {plain(c['back'])}")
    if len(re.findall(r'[.!?](\s|$)', plain(c['why']))) > 2: prob(c, "why has more than 2 sentences")
print(f"{len(cards)} cards | {checked} truth-checked | {sum(c['mistake'] for c in cards)} mistake cards | {len(problems)} problems")
for p in problems: print("  -", p)
json.dump([e for c in cards for f in ('front','back','why') for e in re.findall(r'\\\((.*?)\\\)', c[f])], open(sys.argv[1] + '_exprs.json', 'w'))
from collections import Counter
print(dict(Counter(c['sub'] for c in cards)))
