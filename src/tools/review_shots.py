# Two-column review sheets of the real preview page (same template, CSS and MathJax), cards labelled with their index.
import asyncio, sys, os
from playwright.async_api import async_playwright
page, prefix, per = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 390, "height": 1000}, device_scale_factor=2)
        await pg.goto("file://" + os.path.abspath(page)); await pg.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise"); await pg.evaluate("MathJax.startup.promise")
        await pg.evaluate("""() => { document.querySelectorAll('.card').forEach(c => { const t = document.createElement('div'); t.textContent = '#' + c.id.slice(1);
            t.style.cssText = 'direction:ltr;font:bold 12px monospace;color:#c00;text-align:left'; c.prepend(t); }); }""")
        n = await pg.evaluate("document.querySelectorAll('.card').length")
        for start in range(0, n, per):
            await pg.evaluate(f"""() => document.querySelectorAll('.card').forEach((c, i) => c.style.display = (i >= {start} && i < {start + per}) ? 'inline-block' : 'none')""")
            await pg.screenshot(path=f"{prefix}_{start:03d}.png", full_page=True)
        await b.close(); print(n, "cards")
asyncio.run(main())
