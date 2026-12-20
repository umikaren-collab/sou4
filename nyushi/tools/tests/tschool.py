import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':1000,'height':1800})
        st=open('/tmp/st1220.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,21,16,0).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        localStorage.setItem('sou4-nyushi-2027', %s); window.alert=()=>{};""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(700)
        await pg.evaluate("startBlock('n1221-0b')"); await pg.wait_for_timeout(300); print('IV', (await pg.inner_text('#stage'))[:400].replace('\n',' / '))
        await pg.evaluate("ivcOpen('tc-shibo')"); await pg.wait_for_timeout(300); print('TC', (await pg.inner_text('#stage'))[:250].replace('\n',' / '))
        print('persona', await pg.evaluate("ivcPersona().includes('高松中央高校 商業科')"), await pg.evaluate("JSON.stringify(store.iv2['tc-shibo'].memo)"))
        await pg.evaluate("startBlock('n1223-1')"); await pg.wait_for_timeout(300); print('EM', (await pg.inner_text('#stage'))[:300].replace('\n',' / '))
        await pg.evaluate("ivcOpen('em-shibo',1)"); await pg.wait_for_timeout(200); print('persona em', await pg.evaluate("ivcPersona().includes('英明高校 総合コース')"))
        print('rep', [l for l in (await pg.evaluate("ivcReport()")).split('\n') if '【' in l][:3])
        print('ERRS',errs); await br.close()
asyncio.run(main())
