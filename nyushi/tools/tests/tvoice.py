import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,15,22,45).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        const FSR=class{ start(){ window.LASTREC=this; } abort(){} stop(){} }; Object.defineProperty(window,'webkitSpeechRecognition',{value:FSR,configurable:true,writable:true}); Object.defineProperty(window,'SpeechRecognition',{value:FSR,configurable:true,writable:true});
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(500)
        await pg.evaluate("window.apiKey=()=>'k'; window.speechSynthesis.speak=()=>{}; window.callGeminiParts=async(pr)=>({correct:pr.includes('ニジュウイチ'),comment:'同じ読み'}); 0")
        S=lambda: pg.inner_text('#stage')
        await pg.evaluate("startBlock('n1215-3s')"); await pg.wait_for_timeout(200)
        print('N', await pg.evaluate("run.items.length"), 'maxlen', await pg.evaluate("Math.max(...run.items.map(x=>voAnsList(x)[0].length))"))
        await pg.evaluate("loopNext()"); await pg.wait_for_timeout(100)
        it=await pg.evaluate("({q:stripTags(curItem().q),a:curItem().a[0]})"); print('Q',it)
        # 正しく言う（final result）
        await pg.evaluate("""(()=>{ const a=curItem().a[0]; const ev={resultIndex:0,results:[Object.assign([{transcript:a+'です'}],{isFinal:true})]}; LASTREC.onresult(ev); })()""")
        await pg.wait_for_timeout(1300); print('AFTER OK', (await S())[:120].replace('\n',' / '))
        # 時間切れ ✕ ×3 → 書いて覚える
        for k in range(3):
            cur=await pg.evaluate("curItem().id")
            await pg.evaluate("VO.t0-=9000"); await pg.wait_for_timeout(400)
            print('TIMEOUT', k, cur, (await pg.inner_text('#voRes'))[:60].replace('\n',' '))
            await pg.evaluate("voNext(false)"); await pg.wait_for_timeout(100)
            scr=(await S())[:90].replace('\n',' / '); print('  AFTER-X', k, scr)
            if k==0:
                await pg.evaluate("""(()=>{ const a=run.queue[0]?run.queue[0].a[0]:''; })()""")
                await pg.evaluate("""LASTREC.onresult({results:[Object.assign([{transcript:'答えは'+ORAL.it.a[0]}],{isFinal:true})]})"""); await pg.wait_for_timeout(1200)
            elif k==1:
                await pg.evaluate("document.querySelector('#stage .btn.primary').click()"); await pg.evaluate("document.querySelector('#stage .btn.primary').click()"); await pg.evaluate("document.querySelector('#stage .btn.ok').click()"); await pg.wait_for_timeout(100)
            # skip others with correct until same item comes back
            for _ in range(5):
                if await pg.evaluate(f"!!VO && curItem().id==='{cur}'") : break
                if await pg.evaluate("!VO"): break
                await pg.evaluate("voNext(true)"); await pg.wait_for_timeout(60)
            if await pg.evaluate("!VO"): break
        print('MEM?', (await S())[:200].replace('\n',' / '))
        await pg.evaluate("memWrote(); for(let i=0;i<3;i++){ FX.st='judge'; memJudge(true); }"); await pg.wait_for_timeout(150)
        print('BACK', (await S())[:120].replace('\n',' / '), await pg.evaluate("run.lwrite"))
        # AI判定（同じ読み）
        await pg.evaluate("""(()=>{ LASTREC.onresult({resultIndex:0,results:[Object.assign([{transcript:'ニジュウイチ'}],{isFinal:true})]}); })()"""); await pg.wait_for_timeout(300)
        print('AI', (await pg.inner_text('#voRes'))[:80].replace('\n',' '))
        print('local', await pg.evaluate("voLocal(['製造物責任法です'],{a:['製造物責任法（PL法）']})"), await pg.evaluate("voLocal(['PL法'],{a:['製造物責任法（PL法）']})"), await pg.evaluate("voLocal(['製造'],{a:['製造物責任法（PL法）']})"))
        await pg.evaluate("goHome()"); print('ERRS',errs); await br.close()
asyncio.run(main())
