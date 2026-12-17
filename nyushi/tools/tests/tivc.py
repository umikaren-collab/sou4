import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); ctx=await br.new_context(viewport={'width':1100,'height':1100})
        st=open('/tmp/st1215.json').read()
        await ctx.add_init_script("""(()=>{const o=Date.now;const off=new Date(2026,11,18,21,30).getTime()-o();const N=Date;window.Date=class extends N{constructor(...a){super(...(a.length?a:[o()+off]))} static now(){return o()+off}};})();
        localStorage.setItem('sou4-nyushi-2027', %s); window.alert=()=>{};""" % json.dumps(st))
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/sou4/nyushi/nyushi.html'); await pg.wait_for_timeout(500)
        await pg.evaluate("""window.apiKey=()=>'k'; speechSynthesis.speak=()=>{}; window.srEnsure=()=>{}; window.srStop=()=>{};
          let turn=0, live=0;
          window.callGeminiParts=async(pr,parts)=>{
            if(pr.includes('<材料>')){ turn++; return turn<3?{say:'いいね！その話、もう少し聞かせて。そのとき何を工夫した？',done:false}:{say:'いい材料がそろった！紙に書いてみよう。ぼくは部活の話が一番伝わると思う。',done:true,memo:['部活でキャプテン','声かけを工夫','大会で3位'],plan:{ketsuron:'私の長所は人をまとめる力です',riyu:'キャプテンとして',rei:'大会前の声かけ',matome:'高校でも'}}; }
            if(pr.includes('<内容だけ>')) return {text:'私の長所は…',good:['結論が最初にある'],fix:'具体的な場面が少ない',why:'場面があると面接官が想像できるから',rewrite:'大会の前日、［ここに自分の経験］',sec:45};
            if(pr.includes('<話し方>')){ live++; return {heard:'えー、私の長所は、えー、人をまとめる力です',fillers:live===1?4:1,emph:[{word:'人をまとめる力',ok:live>1},{word:'キャプテン',ok:true}],good:'最初の「私の長所は」がはっきり聞こえた',fix:'結論の後で声が小さくなる',why:'一番伝えたい所だから',next:'結論を少し大きく',score:62}; }
            return {};
          };
          window.recStart=async()=>({chunks:[],text:'',interim:'',t0:Date.now(),ac:{sampleRate:16000}});
          window.recStop=async(st)=>{ const sr=16000; const mk=(sec,amp)=>{ const a=new Float32Array(sr*sec); for(let i=0;i<a.length;i++) a[i]=amp*Math.sin(i/5)*(amp>0.001?1:0)+(Math.random()-0.5)*0.002; return a; };
            const quietAmp = window.__q||0.03;
            st.chunks=[mk(3,0.3),mk(2,quietAmp),mk(2,0.0),mk(4,0.3)]; st.peak=30; st.sec=11; st.wavB64='AA'; st.blob=new Blob([new Uint8Array(10)],{type:'audio/wav'}); return st; }; 0""")
        S=lambda: pg.inner_text('#stage')
        await pg.evaluate("startBlock('n1218-2b')"); await pg.wait_for_timeout(200)
        print('LIST', (await S())[:300].replace('\n',' / '))
        await pg.evaluate("ivcOpen('pr')"); await pg.wait_for_timeout(300)
        await pg.evaluate("ivcChat('部活でキャプテンをしています')"); await pg.wait_for_timeout(200)
        await pg.evaluate("ivcChat('声かけを工夫した')"); await pg.wait_for_timeout(200)
        print('STEP1', (await S())[-420:].replace('\n',' / '))
        await pg.evaluate("ivcOpen('pr',1)"); print('STEP2', (await S())[150:500].replace('\n',' / '))
        await pg.evaluate("ivcOpen('pr',2)"); await pg.evaluate("ivcRecord('draft')"); await pg.wait_for_timeout(100); await pg.evaluate("ivcRecord('draft')"); await pg.wait_for_timeout(300)
        print('STEP3', (await pg.inner_text('#ivcOut'))[:300].replace('\n',' / '))
        await pg.evaluate("ivcOpen('pr',3)"); await pg.evaluate("ivcRecord('live')"); await pg.wait_for_timeout(100); await pg.evaluate("ivcRecord('live')"); await pg.wait_for_timeout(400)
        print('LIVE1', (await pg.inner_text('#ivcOut'))[:500].replace('\n',' / '))
        await pg.evaluate("window.__q=0.25; ivcRecord('live')"); await pg.wait_for_timeout(100); await pg.evaluate("ivcRecord('live')"); await pg.wait_for_timeout(400)
        print('LIVE2', (await pg.inner_text('#ivcOut'))[:300].replace('\n',' / '))
        await pg.screenshot(path='/home/claude/work/ivc.png', full_page=True)
        a=await pg.evaluate("analysisText()"); i=a.find('■面接（'); print(a[i:i+500])
        print('ERRS',errs); await br.close()
asyncio.run(main())
