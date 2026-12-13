import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,9,13,0).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(400)
        await pg.evaluate("pickDay('d1209')"); print((await pg.inner_text('#blockList'))[:900].replace('\n',' | '))
        print(await pg.evaluate("['eigo','sugaku','kokugo','shakai','rika'].map(s=>s+plusLeft(s))"))
        await pg.evaluate("startBlock('n1209-1a')"); await pg.wait_for_timeout(200)
        print(await pg.evaluate("run.items.map(i=>i.id).join(',')"), (await pg.inner_text('#stage'))[:200])
        print('ERRS',errs); await br.close()
asyncio.run(main())
