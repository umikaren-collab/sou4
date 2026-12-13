import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,14,16,5).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(500)
        print((await pg.inner_text('#blockList'))[:700].replace('\n',' | '))
        await pg.evaluate("startBlock('n1214-2')"); await pg.wait_for_timeout(200)
        print('SOLVE', (await pg.inner_text('#stage'))[:400].replace('\n',' | '))
        await pg.evaluate("window.sayEN=async()=>{}; 0"); await pg.click('#ml-A1'); await pg.click('#ml-A1'); print('PLAYDIS', await pg.evaluate("document.getElementById('ml-A1').disabled"))
        await pg.evaluate("""window.apiKey=()=>'k'; window.callGeminiParts=async()=>({miss:'x',steps:[{t:'a',d:'b'}],point:'p',check:[{q:'q',choices:['1','2','3','4'],ans:0,why:'w'}]}); 0""")
        await pg.evaluate("startBlock('n1214-1')"); await pg.wait_for_timeout(300)
        print('CHECK', (await pg.inner_text('#stage'))[:300].replace('\n',' | '))
        await pg.evaluate("document.querySelector('#stage .btn.primary')?.click()"); await pg.wait_for_timeout(300)
        print('ITEM', (await pg.inner_text('#stage'))[:200].replace('\n',' | '))
        # answer first 3 items: ok, wrong(kaisetsu), ok
        for k,ok in enumerate([True,False,True]):
            await pg.evaluate(f"showResult(curItem(),{{correct:{str(ok).lower()},read:'x'}})"); await pg.wait_for_timeout(300)
            if not ok:
                await pg.evaluate("kaiAns(0)"); await pg.wait_for_timeout(100)
            await pg.evaluate(f"record({str(ok).lower()})"); await pg.wait_for_timeout(200)
        print('NOW', (await pg.inner_text('#stage'))[:150].replace('\n',' | '))
        await pg.evaluate("finishBlock(67)"); await pg.wait_for_timeout(300)
        print('FIN', (await pg.inner_text('#stage'))[:500].replace('\n',' | '))
        a=await pg.evaluate("analysisText()"); i=a.find('■模試'); print(a[i:i+200])
        print('ERRS',errs); await br.close()
asyncio.run(main())
