import asyncio,sys,os
from playwright.async_api import async_playwright
F='file:///home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'+(sys.argv[1] if len(sys.argv)>1 else 'preview/12-file-sharing.html')
# name,w,h, what,who,until, pick at stop 1, pick at stop 2, ms choice
RUNS=[r for r in [('wide',1440,900,'file','named','date','ask','keep','new'),('lap',1536,639,'folder','any','none',None,None,'extend'),('lms',878,494,'folder','named','none','loosen',None,'extend'),('big',1891,833,'file','named','none','ask','give','new'),('lms2',878,494,'folder','named','date','ask','give','new'),('ph',390,844,'file','any','none',None,None,'extend')] if r[0] in os.environ.get('R','wide,lap,lms,big,lms2,ph').split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for t,w,h,what,who,until,p1,p2,mc in RUNS:
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(F); await pg.wait_for_timeout(2500)
            fr=pg.frame(name='dlstage') or pg
            await fr.locator('.cv-go').click(); await pg.wait_for_timeout(1500)
            o=[]
            async def snap(n):
                o.append((n, await fr.evaluate('()=>document.documentElement.scrollHeight+"/"+innerHeight+(document.documentElement.scrollWidth>innerWidth?" W!":"")')))
                await pg.screenshot(path=f'c12/{t}-{n}.png', full_page=(t=='ph'))
            await snap('0')
            for k,v in (('what',what),('who',who),('until',until)): await fr.locator(f'#sim [data-set="{k}:{v}"]').click()
            await snap('0-set'); await fr.locator('#sim [data-share]').click(); await snap('s1')
            if p1 and who=='named': await fr.locator(f'#sim [data-pick="{p1}"]').click(); await snap('s1-b')
            await fr.locator('#sim [data-next]').click(); await snap('s2')
            if p2 and await fr.locator(f'#sim [data-pick="{p2}"]').count(): await fr.locator(f'#sim [data-pick="{p2}"]').click(); await snap('s2-b')
            await fr.locator('#sim [data-next]').click(); await snap('s3')
            await fr.locator('#sim [data-next]').click(); await snap('s4')
            await fr.locator('#sim [data-next]').click(); await pg.wait_for_timeout(2300); await snap('0-a')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(2600); await snap('m0')
            await fr.locator('#ms1 [data-next]').click(); await snap('m1')
            await fr.locator(f'#ms1 [data-c="{mc}"]').click(); await snap('m1-b')
            await fr.locator('#ms1 [data-next]').click(); await snap('m2')
            await fr.locator('#ms1 [data-next]').click(); await pg.wait_for_timeout(2300); await snap('m3')
            await fr.locator('.go-on:visible').first.click(); await pg.wait_for_timeout(3200); await snap('end')
            print(t,o,errs)
        await b.close()
asyncio.run(main())
