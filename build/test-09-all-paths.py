import asyncio, json, sys
from playwright.async_api import async_playwright
F='file:///home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/preview/09-online-presence.html'
PATHS=[]
for s2 in (0,1):
    for s3 in (0,1,2): PATHS.append(('laura',[0,s2,s3]))
PATHS.append(('friend',[1,'open',0]))
for x in (0,1,2): PATHS.append(('friend',[1,'open',1,x]))
for y in (0,1,2): PATHS.append(('back',[1,'open',2,y]))
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (1536,639)
async def run(b,idx,track,path):
    pg=await b.new_page(viewport={'width':W,'height':H}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.clock.install()
    await pg.goto(F); await pg.clock.run_for(4000)
    fr=pg.frame(name='dlstage') or pg
    over=[]
    async def chk(n):
        v=await fr.evaluate('()=>[document.documentElement.scrollHeight,innerHeight,document.documentElement.scrollWidth>innerWidth]')
        if v[0]>v[1]+1 or v[2]: over.append((n,v[0],v[1]))
    async def tick(ms=16000):
        await pg.clock.run_for(ms); await pg.wait_for_timeout(120)
    await fr.locator('.cv-go').click(); await tick(8000)
    for st in path:
        if st=='open': await fr.locator('.ntf button').click()
        else: await fr.locator('#reps .rep').nth(st).click()
        await tick()
    await chk('chat')
    fb0=await fr.locator('#g-pay .fb').inner_text()
    async def nxt(): 
        await fr.locator('.go-on:visible').first.click(); await tick(6000)
    await nxt(); await chk('greet'); await nxt()
    await fr.locator('.dec[data-k="s1"] .opt').nth(idx%4).click(); await tick(6000)
    for _ in range(3):
        m=fr.locator('.spkon:visible')
        if await m.count(): await m.first.click(); await tick(4000)
    await chk('poll'); await nxt()
    who=await fr.locator('#chat2 .chat-h b').inner_text(); lede=await fr.locator('.dec[data-k="chk"] .lede').inner_text()
    for _ in range(3):
        await fr.locator('#reps2 .rep').first.click(); await tick(8000)
    await chk('ask'); fb3=await fr.locator('.dec[data-k="chk"] .fb').inner_text()
    await nxt(); await tick(8000); await chk('end')
    await pg.screenshot(path=f'c9/end-{idx+1}.png')
    rows=await fr.evaluate('()=>[...document.querySelectorAll("#yours .yrow")].map(r=>r.querySelector(".yl").textContent+" :: "+r.querySelector(".yv").textContent)')
    import os
    rs=None
    if os.environ.get('RESTART'):
        await fr.locator('#restart').click(); await tick(9000)
        fr=pg.frame(name='dlstage') or pg
        rs=await fr.evaluate('()=>({cover:!!document.getElementById("cover"), msgs:document.querySelectorAll("#msgs .msg").length, reps:document.querySelectorAll("#reps .rep").length, gateDone:document.getElementById("gate").classList.contains("done"), gateOn:document.getElementById("gate").classList.contains("on"), team:document.getElementById("chat").classList.contains("team")})')
        print('RESTART',rs,flush=True)
    await pg.close()
    return dict(n=idx+1,track=track,path=path,poll=idx%4,step3=who,lede=lede,fb0=fb0,fb3=fb3[:60],rows=rows,over=over,errs=errs)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); out=[]
        import os
        ONLY=[int(x) for x in os.environ.get('ONLY','').split(',') if x]
        for i,(t,pa) in enumerate(PATHS):
            if ONLY and (i+1) not in ONLY: continue
            try: out.append(await run(b,i,t,pa)); print("done",i+1,flush=True)
            except Exception as e: out.append(dict(n=i+1,track=t,path=pa,FAIL=str(e)[:300])); print("FAIL",i+1,str(e)[:300],flush=True)
        json.dump(out,open(f'all9-{W}.json','w'),indent=1,ensure_ascii=False)
        for r in out: print(r['n'],r['track'],r['path'], 'FAIL '+r['FAIL'] if 'FAIL' in r else ('ok step3='+r['step3']+' over='+str(r['over'])+' errs='+str(r['errs'])))
        await b.close()
asyncio.run(main())
