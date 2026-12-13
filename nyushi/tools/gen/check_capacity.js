// 使い方: node check_capacity.js data.js 分析.txt d1214 d1215 ...
// 分析レポートの記録（解いた問題）をもとに、予定の弱点コマごとに「新しい問題」が足りるかを順番に確かめる
const fs=require('fs');
const [,,dataPath,recPath,...days]=process.argv;
eval(fs.readFileSync(dataPath,'utf8').replace(/^const /gm,'var '));
const t=fs.readFileSync(recPath,'utf8'); const j=JSON.parse(t.split('----- データ（Claude読み取り用） -----')[1].trim());
const done=new Set(j.items.map(x=>x.id));
const pool={}; BLOCKS.filter(b=>b.day==='bank').forEach(b=>{ pool[b.subj]=(pool[b.subj]||[]).concat(b.items.filter(i=>!done.has(i.id)).map(i=>i.id)); });
const refUsed=new Set(); let bad=0;
for(const d of days){ const bl=BLOCKS.filter(b=>b.day===d).sort((a,b)=>a.slot-b.slot);
  for(const b of bl){
    if(b.type==='loop'){ const p=pool[b.subj]||[]; const want=b.timed?Math.ceil(b.min*6*0.6):(b.n||30); const take=Math.min(want,p.length); pool[b.subj]=p.slice(take);
      console.log(`${take>=want?'OK ':'注意'} ${d} ${b.id} ${b.subj} 一問一答${b.timed?`（${b.min}分・時間制）`:` ${b.n}問`} 新しい問題の見込み ${want}問 → ${take}問${take>=want?'':'（足りない分は前にやった問題）'}`); continue; }
    if(b.type==='fix'){ const need=Math.ceil((b.min||50)/2.5); const p=pool[b.subj]||[]; const take=Math.min(need,p.length);
      console.log(`${take>=need?'OK ':'注意'} ${d} ${b.id} ${b.subj} ✕の補強 ${b.min}分（✕がなくなったときの予備：新しい問題 ${take}/${need}${take>=need?'':'・足りない分は総復習で補充'}）`); pool[b.subj]=p.slice(take); continue; }
    if(b.type==='weak-plus'&&b.subj!=='all'){ const need=Math.ceil((b.min||50)/2.5); const p=pool[b.subj]||[]; const take=Math.min(need,p.length);
      pool[b.subj]=p.slice(take); const ok=take>=need; if(!ok) bad++;
      console.log(`${ok?'OK ':'不足'} ${d} ${b.id} ${b.subj} ${b.min}分 必要${need} 新しい問題${take}${ok?'':' → 総復習で補充（新しい問題を追加すること）'}`); }
    else if(b.type==='drill'&&b.items){ const n=b.items.filter(i=>!done.has(i.id)&&!refUsed.has(i.id)).length; b.items.forEach(i=>refUsed.add(i.id)); if(b.ref&&pool[b.subj]) pool[b.subj]=pool[b.subj].filter(id=>!b.items.some(i=>i.id===id));
      const need=Math.ceil((b.min||50)/2.5); const ok=n>=need*0.6; if(!ok) bad++; console.log(`${ok?'OK ':'不足'} ${d} ${b.id} drill ${b.min}分 未解答${n}`); }
  } }
console.log(bad?`⚠ 不足 ${bad}コマ`:'✔ すべてのコマで問題は足りています');
for(const s in pool) console.log('残り',s,pool[s].length);
