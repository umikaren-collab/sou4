import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,15,22,45).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        const FSR=class{ start(){ window.LASTREC=this; } abort(){} }; Object.defineProperty(window,'webkitSpeechRecognition',{value:FSR,configurable:true,writable:true}); Object.defineProperty(window,'SpeechRecognition',{value:FSR,configurable:true,writable:true});
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(400)
        await pg.evaluate("window.apiKey=()=>''; speechSynthesis.speak=()=>{}; 0")
        S=lambda: pg.inner_text('#stage')
        await pg.evaluate("startBlock('n1215-3s')"); await pg.wait_for_timeout(150); print('INTRO', (await S())[:260].replace('\n',' / '))
        await pg.evaluate("loopNext()")
        say="LASTREC.onresult({resultIndex:0,results:[Object.assign([{transcript:VO.it.a[0]}],{isFinal:true})]})"
        for k in range(5): await pg.evaluate(say); await pg.wait_for_timeout(1050)
        # wrong once → oral (pause)
        await pg.evaluate("VO.t0-=9000"); await pg.wait_for_timeout(300); await pg.evaluate("voNext(false)")
        t0a=await pg.evaluate("run.t0"); await pg.wait_for_timeout(1500); paused=await pg.evaluate("!!run.lpz")
        await pg.evaluate("oralDone()"); t0b=await pg.evaluate("run.t0")
        print('PAUSED', paused, 'shift ms', t0b-t0a)
        print('BAR', await pg.inner_text('#rCount'))
        # jump time over
        await pg.evaluate("run.t0-=11*60*1000"); await pg.evaluate(say); await pg.wait_for_timeout(1100)
        print('FIN', (await S())[:400].replace('\n',' / '))
        print('left', await pg.evaluate("JSON.stringify(store.loopLeft)"), 'best', await pg.evaluate("JSON.stringify(store.loopBest)"), 'score', await pg.evaluate("store.blocks['n1215-3s'].score"))
        await pg.evaluate("goHome(); startBlock('n1215-3s')"); await pg.wait_for_timeout(100); print('INTRO2', (await S())[:200].replace('\n',' / '))
        print('first item is leftover', await pg.evaluate("run.items[0].id"), )
        a=await pg.evaluate("analysisText()"); i=a.find('■一問一答'); print(a[i:i+200])
        print('ERRS',errs); await br.close()
asyncio.run(main())
