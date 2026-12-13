import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
        ctx=await br.new_context(viewport={'width':420,'height':900}); await ctx.grant_permissions(["microphone"])
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,7,16,5).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append('C:'+m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(500)
        print('TITLE', await pg.title())
        print('TABS', (await pg.inner_text('#tabs')).replace('\n',' | '))
        print('MIG', await pg.evaluate("[!!localStorage.getItem('sou4-nyushi-2027'), Object.keys(store.res).length, store.migratedFrom]"))
        print('LIST', (await pg.inner_text('#blockList'))[:1500].replace('\n',' | '))
        await pg.screenshot(path='/tmp/n0.png',full_page=True)
        await pg.evaluate("startBlock('n1207-0')"); await pg.wait_for_timeout(300)
        print('EIGO', await pg.evaluate("run.items.length"), (await pg.inner_text('#stage'))[:200].replace('\n',' | '))
        await pg.evaluate("go('home')") if await pg.evaluate("typeof go==='function'") else None
        await pg.evaluate("startBlock('n1207-4m')"); await pg.wait_for_timeout(300)
        print('MINI', await pg.evaluate("run.items.length"), (await pg.inner_text('#stage'))[:200].replace('\n',' | '))
        await pg.evaluate("startBlock('n1207-3')"); await pg.wait_for_timeout(300)
        print('MEN', (await pg.inner_text('body'))[:600].replace('\n',' | '))
        await pg.screenshot(path='/tmp/n1.png',full_page=True)
        for d in ['d1208','d1209','d1210','d1211']:
            await pg.evaluate(f"pickDay('{d}')"); print(d,(await pg.inner_text('#blockList'))[:900].replace('\n',' | '))
        a=await pg.evaluate("analysisText()"); print('AN', a[:300].replace('\n',' | '))
        print('ERRS', errs[:5])
        await br.close()
asyncio.run(main())
