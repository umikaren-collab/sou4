import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/nyushi/nyushi.html'); await pg.wait_for_timeout(400)
        await pg.evaluate("""window.apiKey=()=>'k'; window.callGeminiParts=async(pr)=>({miss:'水だけで割った',steps:[{t:'公式',d:'濃度＝溶質÷水溶液×100'},{t:'水溶液の質量',d:'100+25=125g'},{t:'計算',d:'25÷125×100=20'}],point:'水溶液全体で割る',check:[{q:'水80gに食塩20g。濃度は？',choices:['25%','20%','16%','80%'],ans:1,why:'20÷100×100'},{q:'割る数はどれ？',choices:['水','食塩','水溶液全体','水−食塩'],ans:2,why:'全体で割る'}]}); 0""")
        await pg.evaluate("startBlock('n1213-2')"); await pg.wait_for_timeout(200)
        await pg.evaluate("document.querySelector('#stage .btn.primary')?.click()"); await pg.wait_for_timeout(200)
        await pg.evaluate("showResult(curItem(),{correct:false,read:'25'})"); await pg.wait_for_timeout(400)
        print('DIS', await pg.evaluate("$('nextBtn').disabled"), (await pg.inner_text('#decBox'))[:300].replace('\n',' | '))
        await pg.evaluate("kaiAns(0)"); await pg.evaluate("kaiAns(1)"); await pg.evaluate("kaiAns(2)"); await pg.wait_for_timeout(200)
        print('END', await pg.evaluate("$('nextBtn').disabled"), (await pg.inner_text('#decBox'))[-200:].replace('\n',' | '))
        await pg.evaluate("record(false)")
        a=await pg.evaluate("analysisText()"); i=a.find('■解き方'); print(a[i:i+200])
        print('ERRS',errs); await br.close()
asyncio.run(main())
