import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
        ctx=await br.new_context(viewport={'width':420,'height':900}); await ctx.grant_permissions(["microphone"])
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(400)
        await pg.evaluate("window.apiKey=()=>'k'; window.__n=0; window.callGeminiParts=async(pr,parts)=>{__n++; return {heard:'x',good:['a'],fix:['b'],better:'c',score:50}}; 0")
        await pg.evaluate("pickDay('d1211')"); print((await pg.inner_text('#blockList'))[:500].replace('\n',' | '))
        await pg.evaluate("startBlock('n1211-2b')"); await pg.wait_for_timeout(200); await pg.evaluate("ivQ('yume')")
        await pg.click('#ivRecBtn'); await pg.wait_for_timeout(1200)
        # simulate long recording: shift t0 back 800s
        await pg.evaluate("ivRecSt.t0-=800000; 0"); await pg.wait_for_timeout(1500)
        print('LONG', (await pg.inner_text('#ivHeard'))[:200].replace('\n',' | '), 'gemini calls', await pg.evaluate("__n"))
        await pg.click('#ivRecBtn'); await pg.wait_for_timeout(1500); await pg.click('#ivRecBtn'); await pg.wait_for_timeout(1500)
        print('NORMAL', (await pg.inner_text('#ivRes'))[:120].replace('\n',' | '), await pg.evaluate("__n"))
        print('ERRS',errs); await br.close()
asyncio.run(main())
