import asyncio,sys,os
from playwright.async_api import async_playwright
F='file:///home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'+(sys.argv[1] if len(sys.argv)>1 else 'preview/11-data-classification.html')
# name,w,h, sheet route, find the police sheet yourself, doc actions
RUNS=[r for r in [('wide',1440,900,'clean',True,['rev','all','acc','delc']),('lap',1536,639,'none',False,[]),('lms',878,494,'half',True,['rev','all']),('big',1891,833,'newf',True,['rev','acc']),('lap2',1536,639,'detail',False,['rev','delc']),('ph',390,844,'none',False,[])] if r[0] in os.environ.get('R','wide,lap,lms,big,lap2,ph').split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for t,w,h,route,find,p2 in RUNS:
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(F); await pg.wait_for_timeout(2500)
            fr=pg.frame(name='dlstage') or pg
            await fr.locator('.cv-go').click(); await pg.wait_for_timeout(1500)
            o=[]
            async def snap(n):
                o.append((n, await fr.evaluate('()=>document.documentElement.scrollHeight+"/"+innerHeight+(document.documentElement.scrollWidth>innerWidth?" W!":"")')))
                await pg.screenshot(path=f'c11/{t}-{n}.png', full_page=(t=='ph'))
            async def do(sel,d):
                await fr.locator(sel).first.click(); await fr.locator(f'#sh1 [data-do="{d}"]').first.click()
            await snap('0')
            S='#sh1 [data-win] '
            if route in('clean','half','detail'):
                await fr.locator(S+'[data-t="fri"]').click(); await snap('0-tabmenu')
                await fr.locator('#sh1 [data-do="unhide"]').click(); await snap('0-hr')
                await do(S+'[data-t="s2"]','del:s2')
            if route=='clean':
                await fr.locator(S+'[data-pv]').last.click(); await snap('0-pvmenu')
                await fr.locator('#sh1 [data-do="values"]').click()
                await fr.locator(S+'[data-file]').click(); await fr.locator('#sh1 [data-do="inspect"]').click(); await snap('0-inspect')
                await fr.locator('#sh1 [data-do="closedlg"]').click()
            if route=='detail':
                await fr.locator(S+'[data-pv]').last.click(); await fr.locator('#sh1 [data-do="details"]').click(); await snap('0-detail')
                await fr.locator(S+'[data-t="fri"]').click()
                await fr.locator(S+'[data-pv]').last.click(); await fr.locator('#sh1 [data-do="values"]').click()
            if route=='newf':
                await fr.locator(S+'[data-file]').click(); await snap('0-filemenu'); await fr.locator('#sh1 [data-do="newf"]').click()
            if route=='none':
                await fr.locator(S+'[data-file]').click(); await fr.locator('#sh1 [data-do="inspect"]').click(); await snap('0-inspect')
                await fr.locator('#sh1 [data-do="closedlg"]').click()
            await snap('0-ready')
            await fr.locator(S+'[data-send]').click(); await pg.wait_for_timeout(2300); await snap('0-a')
            v=fr.locator('#sh1 [data-right] .x11-how [data-v="1"]')
            if await v.count(): await v.click(); await snap('0-a2')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('1-q')
            if find:
                await fr.locator('#ps1 [data-t="sum"]').click(); await fr.locator('#ps1 [data-do="unhide"]').click()
            else: await fr.locator('#ps1 [data-showme]').click()
            await pg.wait_for_timeout(2300); await snap('1-a')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('2-q')
            for k in p2:
                sel={'rev':'[data-tab="rev"]','all':'[data-view="all"]','acc':'[data-acc]','delc':'[data-delc]'}[k]
                await fr.locator('#dc1 [data-win] '+sel).click()
                if k=='all': await snap('2-all')
            await fr.locator('#dc1 [data-send]').click(); await pg.wait_for_timeout(2300); await snap('2-a')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(3200); await snap('3-end')
            print(t,o,errs)
        await b.close()
asyncio.run(main())
