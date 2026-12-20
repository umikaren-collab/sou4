"""過去問アプリのビルド
exams/*.json（問題・正解・配点・単元・類似問題）と marks/*.json（答案の採点）から data.js を作り、
_style.css と合わせて 1ファイルの kakomon.html にする。
使い方：python3 tools/build.py [出力先]
"""
import json, glob, os, sys, datetime
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=lambda o: json.dumps(o, ensure_ascii=False)
YEARS=[(2026,"R8","令和8年度（2026年3月）"),(2025,"R7","令和7年度（2025年3月）"),(2024,"R6","令和6年度（2024年3月）"),(2023,"R5","令和5年度（2023年3月）"),(2022,"R4","令和4年度（2022年3月）")]
SJ=["kokugo","sugaku","eigo","shakai","rika"]
def main():
    ex={}
    for f in sorted(glob.glob(os.path.join(D,"exams","*.json"))):
        o=json.load(open(f)); ex[o["id"]]=o
    exams=[]
    for y,short,label in YEARS:
        eid=f"k{y}"; e=ex.pop(eid, {"id":eid})
        e.setdefault("short",short); e.setdefault("label",label); e.setdefault("school","香川県公立")
        P=e.setdefault("papers",{})
        for sj in SJ: P.setdefault(sj,{"min":50,"full":50,"items":[]})
        exams.append(e)
    exams += list(ex.values())   # 追加の年度など
    marks={}
    for f in sorted(glob.glob(os.path.join(D,"marks","*.json"))):
        o=json.load(open(f)); marks[o["paper"]]={k:v for k,v in o.items() if k!="paper"}
    # 点検：配点・正解・id の重複
    ids=set(); probs=[]
    for e in exams:
        for sj,p in e["papers"].items():
            its=p.get("items",[])
            if its and sum(i.get("sc",0) for i in its)!=p.get("full",50): probs.append(f"{e['id']}-{sj} 配点合計 {sum(i.get('sc',0) for i in its)} ≠ {p.get('full',50)}")
            for i in its:
                if i["id"] in ids: probs.append("id重複 "+i["id"])
                ids.add(i["id"])
                if not i.get("a"): probs.append("正解なし "+i["id"])
                if not i["id"].startswith("kk"): probs.append("id は kk で始める（ほかのアプリと共有するため） "+i["id"])
                if i.get("k") not in ("mem","think"): probs.append("k（mem/think）がない "+i["id"])
    for pid,m in marks.items():
        for iid in m.get("items",{}):
            if iid not in ids: probs.append(f"採点に知らない問題 {pid} {iid}")
    if probs: print("⚠ 点検:\n  "+"\n  ".join(probs))
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    at=f"{now.month}/{now.day} {now.hour}:{now.minute:02d}"
    note=open(os.path.join(D,"NOTE.txt")).read().strip() if os.path.exists(os.path.join(D,"NOTE.txt")) else ""
    data=("const DATAVER="+J({"at":at,"note":note})+";\n"
          "const SUBJ={kokugo:\"国語\",sugaku:\"数学\",eigo:\"英語\",shakai:\"社会\",rika:\"理科\"};\n"
          "const TARGET={kokugo:25,sugaku:25,eigo:25,shakai:40,rika:25};\n"
          "const EXAMS="+J(exams)+";\n"
          "const MARKS="+J(marks)+";\n")
    open(os.path.join(D,"data.js"),"w").write(data)
    app=open(os.path.join(D,"app.html")).read()
    style=open(os.path.join(D,"_style.css")).read()
    html=app.replace("/*STYLE*/",style).replace('<script src="data.js"></script>',"<script>\n"+data+"</script>")
    out=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,"kakomon.html")
    open(out,"w").write(html)
    print("built",out,len(html),"bytes  版",at, " 問題",len(ids),"問  採点",len(marks),"回")
main()
