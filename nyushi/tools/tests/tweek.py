import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':1000,'height':1800})
        st=open('/tmp/st1219.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,21,15,30).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        localStorage.setItem('sou4-nyushi-2027', %s); window.alert=()=>{};""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(700)
        t=await pg.inner_text('body'); print(t[:300].replace('\n',' / '))
        await pg.evaluate("pickDay('weak')"); await pg.wait_for_timeout(200); print('WEAK', (await pg.inner_text('#blockList'))[:700].replace('\n',' / '))
        for bid in ['n1220-1w','n1220-9b','n1221-0a','n1221-4b','n1222-4b','n1224-0','n1224-1a','n1224-2a']:
            await pg.evaluate(f"startBlock('{bid}')"); await pg.wait_for_timeout(250); print(bid, (await pg.inner_text('#stage'))[:230].replace('\n',' / ')); await pg.evaluate("goHome()")
        # 音読：ブロックから → 新しいセット
        await pg.evaluate("startBlock('n1220-7a')"); await pg.wait_for_timeout(300); print('OND', (await pg.inner_text('#stage'))[:200].replace('\n',' / '))
        await pg.evaluate("ondEnd()"); await pg.wait_for_timeout(200)
        print('blk', await pg.evaluate("JSON.stringify(store.blocks['n1220-7a'])"))
        # 文字なし
        await pg.evaluate("ondStart('o1',0,true)"); await pg.wait_for_timeout(300); print('BLIND', (await pg.inner_text('#stage'))[:200].replace('\n',' / '))
        await pg.evaluate("OND.blind=false; ondShow(false)"); print('SHOW', (await pg.inner_text('#stage'))[:160].replace('\n',' / ')); await pg.evaluate("ondEnd()")
        await pg.evaluate("pickDay('ondoku')"); await pg.wait_for_timeout(300); tt=await pg.inner_text('#blockList'); print('ONDTAB', tt.count('文字なし'), tt[-400:].replace('\n',' / '))
        # 面接
        await pg.evaluate("startBlock('n1222-1a')"); await pg.wait_for_timeout(300); print('IV', (await pg.inner_text('#stage'))[:200].replace('\n',' / ')); await pg.evaluate("goHome()")
        print('IVRULE', await pg.evaluate("ivcPersona().includes('御校')"))
        for d in ['d1221','d1222','d1223','d1224']:
            await pg.evaluate(f"pickDay('{d}')"); await pg.wait_for_timeout(150); print(d, (await pg.inner_text('#blockList'))[:160].replace('\n',' / '))
        print('ERRS',errs); await br.close()
asyncio.run(main())
