import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':1000,'height':1800})
        st=open('/tmp/st1219.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,25,8,30).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        localStorage.setItem('sou4-nyushi-2027', %s); window.alert=()=>{};""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(700)
        t=await pg.inner_text('#blockList'); print(t[:500].replace('\n',' / '))
        await pg.evaluate("startBlock('n1225-1')"); await pg.wait_for_timeout(200); s=await pg.inner_text('#stage'); print('E', s[:400].replace('\n',' / '))
        print('btns', await pg.evaluate("document.querySelectorAll('#stage button[onclick^=listenPlay]').length")); await pg.evaluate("goHome()")
        await pg.evaluate("startBlock('n1225-3b')"); await pg.wait_for_timeout(200); print('CHK', (await pg.inner_text('#stage'))[:250].replace('\n',' / ')); await pg.evaluate("goHome()")
        await pg.evaluate("startBlock('n1225-4')"); await pg.wait_for_timeout(200); print('FIX', (await pg.inner_text('#stage'))[:250].replace('\n',' / ')); await pg.evaluate("goHome()")
        print('ERRS',errs); await br.close()
asyncio.run(main())
