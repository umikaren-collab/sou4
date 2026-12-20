# 毎晩の分析ファイル（入試_分析_*.txt）から テスト用ストアを作る：python3 mkstore.py 入試_分析_xxx.txt /tmp/st1220.json
import json,sys
t=open(sys.argv[1]).read(); j=json.loads(t.split('----- データ（Claude読み取り用） -----')[1].strip())
res={}
for x in j['items']:
    r={k:x[k] for k in ('ok','h','ts','day','subj','tries') if k in x}
    for k in ('wrong1','rc','untried','fixed','read'):
        if x.get(k) is not None: r[k]=x[k]
    res[x['id']]=r
json.dump({'res':res,'blocks':j['blocks'],'fix':j['fix'],'iv2':j.get('iv2',{})},open(sys.argv[2],'w'),ensure_ascii=False)
print(len(res))
