import asyncio, json
from playwright.async_api import async_playwright
async def run(deny):
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"] if not deny else ["--deny-permission-prompts"])
        ctx=await br.new_context(viewport={'width':420,'height':900})
        if not deny: await ctx.grant_permissions(["microphone"])
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,7,21,5).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(400)
        print('TABS', (await pg.inner_text('#tabs')).replace('\n',' | ')[-80:])
        await pg.evaluate("""window.apiKey=()=>'k'; window.callGeminiParts=async(pr,parts)=>({heard:'',good:['結論から言えている'],fix:['具体例を入れる'],better:'私は［部活名］で…',score:parts.length?70:65}); 0""")
        await pg.evaluate("startBlock('n1207-3')"); await pg.wait_for_timeout(200); await pg.evaluate("ivQ('shibo')")
        await pg.click('#ivRecBtn'); await pg.wait_for_timeout(1500)
        print('REC', (await pg.inner_text('#ivHeard')).replace('\n',' | ')[:300])
        if not deny:
            await pg.click('#ivRecBtn'); await pg.wait_for_timeout(1500)
            print('RES', (await pg.inner_text('#ivRes')).replace('\n',' | ')[:200])
        await pg.evaluate("document.querySelector('details').open=true"); await pg.fill('#ivText','私は貴校の部活動に魅力を感じたので志望しました。'); await pg.evaluate("ivJudgeText()"); await pg.wait_for_timeout(300)
        await pg.evaluate("ivQ('shibo')"); print('HIST',(await pg.inner_text('#stage')).replace('\n',' | ')[:500]); print('TXT', (await pg.inner_text('#ivRes')).replace('\n',' | ')[:200])
        print('ERRS',errs[:3]); await br.close()
asyncio.run(run(False)); asyncio.run(run(True))
