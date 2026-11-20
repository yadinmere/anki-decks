import asyncio, os, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w in (390, 360, 320):
            pg=await b.new_page(viewport={"width":w,"height":1000}); await pg.goto("file://"+os.path.abspath(sys.argv[1])); await pg.evaluate("MathJax.startup.promise")
            await pg.evaluate("document.querySelectorAll('.card').forEach(c=>c.style.width=(%d-30)+'px')" % w)
            print(w, await pg.evaluate("""()=>{let bad=[];document.querySelectorAll('.card').forEach(c=>{const cr=c.getBoundingClientRect();c.querySelectorAll('mjx-container').forEach(m=>{const r=m.getBoundingClientRect(); if(r.left<cr.left-1||r.right>cr.right+1) bad.push(c.id)})});
              return {pageWidth: document.documentElement.scrollWidth, overflow: [...new Set(bad)], mathErrors: document.querySelectorAll('mjx-merror').length}}"""))
        await b.close()
asyncio.run(main())
# every question / answer / why block must really be right-to-left in Anki's structure
async def dircheck():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":390,"height":1000})
        await pg.goto("file://"+os.path.abspath(sys.argv[1])); await pg.evaluate("MathJax.startup.promise")
        r=await pg.evaluate("""()=>{const bad=[];let n=0;document.querySelectorAll('.qa').forEach((qa,i)=>{if(getComputedStyle(qa).direction!=='ltr')bad.push('qa-not-auto-ltr '+i);
           qa.querySelectorAll('.q,.answer,.why').forEach(e=>{n++; if(getComputedStyle(e).direction!=='rtl') bad.push(e.className+' in card '+i)})});return {blocksChecked:n, notRTL:bad.slice(0,10), notRTLcount:bad.length}}""")
        print('direction', r); await b.close()
asyncio.run(dircheck())
