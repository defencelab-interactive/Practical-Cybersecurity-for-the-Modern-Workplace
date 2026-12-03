import asyncio,sys,os
from playwright.async_api import async_playwright
F='file:///home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'+(sys.argv[1] if len(sys.argv)>1 else 'preview/11-data-classification.html')
# name,w,h, quotes to delete, find the police sheet yourself, crop
RUNS=[r for r in [('wide',1440,900,['disc','inv'],True,'err'),('lap',1536,639,[],False,'whole'),('lms',878,494,['disc'],True,'win'),('big',1891,833,['carrier','disc','inv'],True,'err'),('lms2',878,494,[],False,'whole'),('ph',390,844,[],False,'win')] if r[0] in os.environ.get('R','wide,lap,lms,big,lms2,ph').split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for t,w,h,rm,find,crop in RUNS:
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(F); await pg.wait_for_timeout(2500)
            fr=pg.frame(name='dlstage') or pg
            await fr.locator('.cv-go').click(); await pg.wait_for_timeout(1500)
            o=[]
            async def snap(n):
                o.append((n, await fr.evaluate('()=>document.documentElement.scrollHeight+"/"+innerHeight+(document.documentElement.scrollWidth>innerWidth?" W!":"")')))
                await pg.screenshot(path=f'c11/{t}-{n}.png', full_page=(t=='ph'))
            async def nxt(): await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600)
            await snap('0')
            await fr.locator('#m0 [data-dots]').click(); await pg.wait_for_timeout(2300); await snap('0-a')
            await nxt(); await snap('1-q')
            await fr.locator('#m1 [data-win] [data-dots]').click(); await snap('1-open')
            for k in rm: await fr.locator(f'#m1 [data-rm="{k}"]').click()
            await fr.locator('#m1 [data-send]').click(); await pg.wait_for_timeout(2300); await snap('1-a')
            await nxt(); await snap('2-q')
            if find:
                await fr.locator('#ps1 [data-t="sum"]').click(); await snap('2-menu'); await fr.locator('#ps1 [data-do="unhide"]').click()
            else: await fr.locator('#ps1 [data-showme]').click()
            await pg.wait_for_timeout(2300); await snap('2-a')
            await nxt(); await snap('3-q')
            await fr.locator(f'#sc1 [data-crop="{crop}"]').click(); await pg.wait_for_timeout(500); await snap('3-crop')
            await fr.locator('#sc1 [data-send]').click(); await pg.wait_for_timeout(2300); await snap('3-a')
            await nxt(); await pg.wait_for_timeout(700); await snap('4-end')
            print(t,o,errs)
        await b.close()
asyncio.run(main())
