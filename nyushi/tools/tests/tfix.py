import asyncio, json, sys
from playwright.async_api import async_playwright
HTML='file:///home/claude/sou4/nyushi/nyushi.html'
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':420,'height':900})
        st=open('/tmp/store_1203.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,14,17,5).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        if(!localStorage.getItem('sou4-kimatsu-2026-11')) localStorage.setItem('sou4-kimatsu-2026-11', %s);""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(HTML); await pg.wait_for_timeout(500)
        T=lambda n=300: pg.inner_text('#stage')
        async def show(tag,n=260): print(tag,'|',(await pg.inner_text('#stage'))[:n].replace('\n',' / '))
        print('HOME', (await pg.inner_text('#blockList'))[:900].replace('\n',' | '))
        await pg.evaluate("""window.apiKey=()=>'k'; window.speechSynthesis.speak=()=>{}; window.GQ=[]; window.callGeminiParts=async(pr)=>{ GQ.push(pr); if(pr.includes('家庭教師です。生徒は香川県')){ const solved=pr.includes('生徒：答えはこう'); return {say: solved?'まとめ：よくできました。':'最初の一歩：どの公式を使う？', judge: solved?'ok':'first', solved}; } return {miss:'x',steps:[{t:'a',d:'b'}],point:'p',check:[{q:'q',choices:['1','2','3','4'],ans:0,why:'w'}]}; }; 0""")
        # 1 答え合わせ（数学）: ✕でも解説が出ない
        await pg.evaluate("startBlock('n1214-1')"); await pg.wait_for_timeout(200); await show('ANS-INTRO',200)
        await pg.evaluate("nextItem()"); await pg.wait_for_timeout(200)
        for ok in [False,True,False]:
            await pg.evaluate(f"showResult(curItem(),{{correct:{str(ok).lower()},read:'7'}})"); await pg.wait_for_timeout(150)
            if not ok: print('NEXT disabled?', await pg.evaluate("document.getElementById('nextBtn').disabled"), 'kai?', 'decBox' in await pg.inner_html('#stage') and '解き方の解説を作' in await pg.inner_text('#stage'))
            await pg.evaluate(f"record({str(ok).lower()})"); await pg.wait_for_timeout(100)
        await pg.evaluate("run.idx=11; showItem()"); await pg.evaluate("showResult(curItem(),{correct:false,read:'1/2'})"); await pg.evaluate("record(false)")
        await pg.evaluate("run.t0-=20*60*1000; run.idx=run.items.length; nextItem()"); await pg.wait_for_timeout(200); await show('ANS-FIN',300)
        print('read saved', await pg.evaluate("store.res['m5m-1'].read"))
        # 2 補強（数学）
        await pg.evaluate("goHome(); startBlock('n1214-1f')"); await pg.wait_for_timeout(200); await show('FIX-INTRO',400)
        print('order', await pg.evaluate("run.items.map(x=>x.id+(x.hard?'H':''))"))
        await pg.evaluate("fixNext()"); await pg.wait_for_timeout(300); await show('THINK1',300)
        await pg.fill('#fxIn','わからない'); await pg.evaluate("thinkCall($('fxIn').value)"); await pg.wait_for_timeout(300)
        await pg.evaluate("thinkCall('答えはこう')"); await pg.wait_for_timeout(300); await show('THINK-SOLVED',400)
        await pg.evaluate("thinkDone()"); await pg.wait_for_timeout(200); await show('CONF',250)
        await pg.evaluate("showResult(curItem(),{correct:true,read:'x'})"); await pg.wait_for_timeout(100); await pg.evaluate("record(true)"); await pg.wait_for_timeout(200)
        await show('NEXT-ITEM',200)
        # 時間切れ → 残りは次へ
        await pg.evaluate("FX=null; run.t0-=33*60*1000; fixNext()"); await pg.wait_for_timeout(200); await show('FIX-FIN',500)
        print('fix store', await pg.evaluate("JSON.stringify(store.fix)"))
        print('home fix count', (await pg.evaluate("goHome(); document.getElementById('blockList').innerText")).split('数学の✕の補強')[1][:60].replace('\n',' '))
        # 3 覚える（社会）
        await pg.evaluate("store.res['m5s-1']={ok:false,ts:Date.now(),h:'✕'}; store.res['m5s-5']={ok:false,ts:Date.now(),h:'✕'}; store.moshi['社会']={score:30,max:50,wrong:[],ts:Date.now()}; save()")
        await pg.evaluate("startBlock('n1216-0f')"); await pg.wait_for_timeout(150)
        await pg.evaluate("fixNext()"); await show('MEM-LOOK',300)
        await pg.evaluate("memWrote()"); await show('MEM-HIDE',250)
        for ok in [True,False]: await pg.evaluate(f"FX.st='judge'; memJudge({str(ok).lower()})")
        await show('MEM-AFTER-X',300)
        await pg.evaluate("memWrote()")
        for ok in [True,True,True]: await pg.evaluate(f"FX.st='judge'; memJudge({str(ok).lower()})")
        await pg.wait_for_timeout(150); await show('MEM-CONF',250)
        await pg.evaluate("showResult(curItem(),{correct:true,read:'x'})"); await pg.evaluate("record(true)"); await pg.wait_for_timeout(100)
        await pg.evaluate("memWrote(); for(let i=0;i<3;i++){ FX.st='judge'; memJudge(true); }"); await pg.evaluate("showResult(curItem(),{correct:false,read:'x'})"); await pg.evaluate("record(false)")
        await pg.wait_for_timeout(100); await show('END-INTRO',250)
        await pg.evaluate("fixNext()"); await show('END-ITEM',200)
        await pg.evaluate("showResult(curItem(),{correct:true,read:'x'})"); await pg.evaluate("record(true)"); await pg.wait_for_timeout(100); await show('MEM-FIN',500)
        # 4 翌日のミニテスト
        await pg.evaluate("Object.values(store.fix).forEach(f=>f.ts-=864e5); save()")
        mi=await pg.evaluate("miniItems().map(x=>x.id+'/'+x._subj+(x._fx2?'*':''))"); print('MINI', len(mi), mi)
        # 5 一問一答
        await pg.evaluate("goHome(); startBlock('n1218-1b')"); await pg.wait_for_timeout(150); await show('LOOP-INTRO',300)
        await pg.evaluate("loopNext()"); first=await pg.evaluate("curItem().id"); await show('LOOP1',250)
        await pg.evaluate("showResult(curItem(),{correct:false,read:'x'})"); await pg.evaluate("record(false)")
        for k in range(3): await pg.evaluate("showResult(curItem(),{correct:true,read:'x'}); record(true)")
        print('requeued', first, await pg.evaluate("curItem().id"))
        await pg.evaluate("while(run.lq.length){ record(true); }"); await pg.wait_for_timeout(150); await show('LOOP-FIN',400)
        a=await pg.evaluate("analysisText()")
        for key in ['■✕の補強','■一問一答']:
            i=a.find(key); print(a[i:i+300] if i>=0 else 'MISSING '+key)
        print('ERRS',errs); await br.close()
asyncio.run(main())
