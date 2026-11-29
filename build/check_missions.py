# 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요). 직접 조작하기 전에는 미션이 판정되지 않아야 하고, 조작하면 판정돼야 한다.
import asyncio
from playwright.async_api import async_playwright
async def setr(page, sc, name, v):
    await page.evaluate("([sc,n,v])=>{const e=document.querySelector('#'+sc+' [name=\"'+n+'\"]');if(e.type==='checkbox'){e.checked=v;}else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}", [sc, name, v])
async def done(page, sc): return await page.evaluate("sc=>[...document.querySelectorAll('#'+sc+' .missions li')].map(l=>l.classList.contains('done'))", sc)
FIX = {"sia": [1, 2, 3], "haru": [0, 1, 2], "moa": [0, 1, 2]}
async def main():
    ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = await b.new_page(); await page.route('**/fonts.g*/**', lambda r: r.abort())
        errs = []; page.on("pageerror", lambda e: errs.append(str(e)))
        await page.goto("http://localhost:8765/practice/index.html#sort"); await page.wait_for_timeout(800)
        r0 = await done(page, 'sort'); print('sort before', r0); ok &= not any(r0)
        for n, v in dict(c1x=0.14, c1y=0.30, c2x=0.55, c2y=0.74, c3x=0.82, c3y=0.44).items(): await setr(page, 'sort', n, v)
        r = await done(page, 'sort'); print('sort after', r); ok &= all(r)
        await page.click('.tabs button[data-t=press]')
        r0 = await done(page, 'press'); print('press before', r0); ok &= not any(r0)
        await setr(page, 'press', 'method', 'uniform'); await setr(page, 'press', 'n', 30)
        await setr(page, 'press', 'method', 'smart'); await setr(page, 'press', 'budget', '12'); await setr(page, 'press', 'n', 12)
        await setr(page, 'press', 'budget', '8'); await setr(page, 'press', 'n', 8)
        r = await done(page, 'press'); print('press after', r); ok &= all(r)
        await page.click('.tabs button[data-t=fix]')
        r0 = await done(page, 'fix'); print('fix before', r0); ok &= not any(r0)
        for who, sel in FIX.items():
            await setr(page, 'fix', 'who', who)
            for j in range(8): await setr(page, 'fix', f'c{j}', j in sel)
        r = await done(page, 'fix'); print('fix after', r); ok &= all(r)
        await page.click('.tabs button[data-t=hire]')
        r0 = await done(page, 'hire'); print('hire before', r0); ok &= not any(r0)
        await setr(page, 'hire', 'hue', 'copper'); await setr(page, 'hire', 'extra', 'hoop')
        await setr(page, 'hire', 'x', 0.62); await setr(page, 'hire', 'y', 0.12)
        await setr(page, 'hire', 'x', 0.30); await setr(page, 'hire', 'y', 0.80)
        r = await done(page, 'hire'); print('hire after', r); ok &= all(r)
        pre = await page.text_content('#hire .g2pre'); good = 'copper-orange' in pre and 'RIGHT ear' in pre; print('hire prompt', good, pre[:80]); ok &= good
        print('errors', errs); ok &= not errs
        await b.close()
    print('미션 점검 통과' if ok else '미션 점검 실패')
asyncio.run(main())
