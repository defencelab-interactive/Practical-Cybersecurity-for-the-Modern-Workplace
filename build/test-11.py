import asyncio,sys,os
from playwright.async_api import async_playwright
F='file:///home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'+(sys.argv[1] if len(sys.argv)>1 else 'preview/11-data-classification.html')
# name,w,h, parts tapped in prompt 1, poll, parts tapped in prompt 2
# name,w,h, sheet actions, poll, doc actions
RUNS=[r for r in [('wide',1440,900,['del:mobile','del:addr','del:dob','del:s2'],2,['rev','all','acc','delc']),('lap',1536,639,[],0,[]),('lms',878,494,['hid:mobile','hid:addr','hid:dob','hid:s2','del:name'],1,['rev','all']),('big',1891,833,['hid:mobile','del:addr','view:s2','del:s2'],3,['rev','acc']),('ph',390,844,['del:mobile'],1,[])] if r[0] in os.environ.get('R','wide,lap,lms,big,ph').split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for t,w,h,p1,pi,p2 in RUNS:
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(F); await pg.wait_for_timeout(3000)
            fr=pg.frame(name='dlstage') or pg
            await pg.screenshot(path=f'c11/{t}-cover.png')
            await fr.locator('.cv-go').click(); await pg.wait_for_timeout(1600)
            o=[]
            async def snap(n):
                o.append((n, await fr.evaluate('()=>document.documentElement.scrollHeight+"/"+innerHeight+(document.documentElement.scrollWidth>innerWidth?" W!":"")')))
                await pg.screenshot(path=f'c11/{t}-{n}.png', full_page=(t=='ph'))
            await snap('0')
            for k in p1:
                act,key=k.split(':')
                if act=='view': await fr.locator('#sh1 [data-t="s2"]').click(); await snap('0-staff'); continue
                if key=='s2': await fr.locator('#sh1 [data-sheet="s2"]').click()
                else: await fr.locator(f'#sh1 [data-col="{key}"]').click()
                if k==p1[0]: await snap('0-menu')
                await fr.locator(f'#sh1 [data-do="{k}"]').click()
            await snap('0-tap')
            await fr.locator('#sh1 [data-send]').click(); await pg.wait_for_timeout(2300); await snap('0-a')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('1-greet')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('2-q')
            await fr.locator('.dec[data-k="s1"] .opt').nth(pi).click(); await pg.wait_for_timeout(2800)
            for k in range(3):
                more=fr.locator('.spkon:visible')
                if await more.count(): await more.first.click(); await pg.wait_for_timeout(1800)
            await snap('2-edda')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('3-q')
            for k in p2:
                sel={'rev':'[data-tab="rev"]','all':'[data-view="all"]','acc':'[data-acc]','delc':'[data-delc]'}[k]
                await fr.locator('#dc1 '+sel).click()
                if k=='all': await snap('3-all')
            await fr.locator('#dc1 [data-send]').click(); await pg.wait_for_timeout(2300); await snap('3-a')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(3200); await snap('4-end')
            print(t,o,errs)
        await b.close()
asyncio.run(main())
