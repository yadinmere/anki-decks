import asyncio, os, sys
from playwright.async_api import async_playwright
page, out, ids = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":390,"height":1000}, device_scale_factor=2)
        await pg.goto("file://"+os.path.abspath(page)); await pg.evaluate("MathJax.startup.promise")
        await pg.evaluate("ids=>document.querySelectorAll('.card').forEach(c=>{if(!ids.includes(c.id.slice(1)))c.style.display='none'})", ids)
        await pg.screenshot(path=out, full_page=True); await b.close()
asyncio.run(main())
