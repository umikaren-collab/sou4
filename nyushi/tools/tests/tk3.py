import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':1000,'height':900})
        st=open('/tmp/st1218.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,19,9,5).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        localStorage.setItem('sou4-nyushi-2027', %s); window.alert=()=>{};""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(500)
        await pg.evaluate("window.apiKey=()=>''; speechSynthesis.speak=()=>{}; 0")
        for b in ['n1219-0','n1219-1','n1219-2a','n1219-3a','n1219-3b']:
            print(b, await pg.evaluate(f"(()=>{{const B=BLOCKS.find(x=>x.id==='{b}'); return [k3Items(B).length, fixItems(B).map(x=>x.id).join(',')];}})()"))
        await pg.evaluate("startBlock('n1219-0')"); await pg.wait_for_timeout(200)
        print('INTRO', (await pg.inner_text('#stage'))[:260].replace('\n',' / '))
        await pg.evaluate("fixNext()"); await pg.wait_for_timeout(150)
        print('Q1', (await pg.inner_text('#stage'))[:160].replace('\n',' / '))
        n=await pg.evaluate("run.k3n")
        for i in range(n):
            await pg.evaluate(f"record({'false' if i<2 else 'true'})"); await pg.wait_for_timeout(60)
        print('AFTER K3', await pg.evaluate("[run.fq.length, run.fq.map(x=>x.id).join(',')]"), (await pg.inner_text('#stage'))[:120].replace('\n',' / '))
        await pg.evaluate("run.t0-=60*60*1000; fixFinish()"); await pg.wait_for_timeout(100)
        print('FIN', (await pg.inner_text('#stage'))[:300].replace('\n',' / '))
        await pg.evaluate("goHome()"); await pg.wait_for_timeout(100)
        h=await pg.inner_text('#home') if await pg.query_selector('#home') else await pg.inner_text('body')
        print('HOME', h[:500].replace('\n',' / '))
        a=await pg.evaluate("analysisText()"); i=a.find('3回目'); print('REPORT', a[i-80:i+80].replace('\n',' / '))
        print('ERRS',errs); await br.close()
asyncio.run(main())
