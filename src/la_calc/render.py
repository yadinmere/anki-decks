import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 390, "height": 1000})
        await pg.goto("file://" + __import__('os').path.abspath(f"preview_{sys.argv[1]}.html"))
        await pg.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        await pg.evaluate("MathJax.startup.promise")
        res = await pg.evaluate("""() => {
          const out = {errors: [], overflow: [], cards: document.querySelectorAll('.card').length,
                       math: document.querySelectorAll('mjx-container').length,
                       raw: []};
          document.querySelectorAll('mjx-merror, [data-mjx-error]').forEach(e => out.errors.push(e.closest('.card').id));
          document.querySelectorAll('.card').forEach(c => {
            const cr = c.getBoundingClientRect(); const cw = cr.right;
            c.querySelectorAll('mjx-container').forEach(m => { const mr = m.getBoundingClientRect(); if (mr.right > cw + 1 || mr.left < cr.left - 1 || m.scrollWidth > m.clientWidth + 1) out.overflow.push(c.id + ': ' + m.textContent.slice(0,40)); });
            if (c.innerText.includes('\\\\(') || c.innerText.includes('\\\\)')) out.raw.push(c.id);
          });
          return out; }""")
        print(json.dumps(res, indent=1))
        h = await pg.evaluate("document.body.scrollHeight")
        n = 0
        for y in range(0, h, 2600):
            await pg.screenshot(path=f"shot_{sys.argv[1]}_{n:02d}.png", clip={"x": 0, "y": y, "width": 390, "height": min(2600, h - y)}, full_page=True); n += 1
        print("screenshots", n)
        await b.close()
asyncio.run(main())
