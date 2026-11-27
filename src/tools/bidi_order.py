# Checks the VISUAL order of right-to-left Hebrew cards in a preview page (Nov 27, 2026).
# In every question / answer / why block, the pieces are taken in reading (logical) order: Hebrew words, whole numbers,
# formulas (mjx-container), isolated left-to-right spans (an English term) and the punctuation ( ) , : ; . ? .
# On one line, each piece must appear to the LEFT of the piece before it (right-to-left reading). A formula at the end of a
# parenthesis that pushes the ")" to the wrong side, two formulas that swap places, a comma on the wrong side: all break this.
# A left-to-right <div> (the English answers of the formula-sheet vocabulary cards) is skipped.
# usage: python3 bidi_order.py preview.html [width]
import asyncio, os, sys, json
from playwright.async_api import async_playwright
JS = r"""() => {
  const bad = []; let pieces = 0;
  const atomsOf = (root) => {
    const out = [];
    const walk = (n) => {
      if (n.nodeType === 3) {
        const re = /[֐-׿׳״"'\-]+|\d+|[(),:;.?!]/g; let m;
        while ((m = re.exec(n.data))) {
          const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
          const rects = [...r.getClientRects()].filter(x => x.width > 0);
          if (rects.length === 1) out.push({t: m[0], r: rects[0]});      // a word broken over two lines is skipped
        }
      } else if (n.nodeType === 1) {
        if (n.matches('mjx-container')) { out.push({t: '<math:' + n.textContent.slice(0, 25) + '>', r: n.getBoundingClientRect()}); return; }
        if (n.matches('span[dir="ltr"]')) { const rs = [...n.getClientRects()]; if (rs.length === 1) out.push({t: '<ltr:' + n.textContent.slice(0, 25) + '>', r: rs[0]}); return; }
        if (n.matches('mjx-assistive-mml, script, style')) return;
        if (n.matches('div[dir="ltr"]')) return;      // a whole left-to-right block (English vocabulary answer): not RTL text
        n.childNodes.forEach(walk);
      }
    };
    walk(root); return out;
  };
  document.querySelectorAll('.card').forEach(card => {
    card.querySelectorAll('.q, .answer, .why').forEach(block => {
      if (getComputedStyle(block).direction !== 'rtl') return;
      const a = atomsOf(block); pieces += a.length;
      for (let i = 1; i < a.length; i++) {
        const p = a[i - 1].r, c = a[i].r;
        const sameLine = Math.min(p.bottom, c.bottom) - Math.max(p.top, c.top) > 0.5 * Math.min(p.height, c.height);
        if (sameLine && c.left > p.left + 1 && c.right > p.right + 1)
          bad.push(card.id + ' ' + block.className + ': "' + a[i - 1].t + '" then "' + a[i].t + '"');
      }
    });
  });
  return {pieces, bad};
}"""
async def main():
    w = int(sys.argv[2]) if len(sys.argv) > 2 else 390
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": w, "height": 1000})
        await pg.goto("file://" + os.path.abspath(sys.argv[1])); await pg.evaluate("MathJax.startup.promise")
        await pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.style.width=(%d-30)+'px')" % w)
        r = await pg.evaluate(JS)
        print(f"width {w}: {r['pieces']} pieces checked, {len(r['bad'])} out of right-to-left order")
        for x in r['bad']: print('  ', x)
        await b.close()
asyncio.run(main())
