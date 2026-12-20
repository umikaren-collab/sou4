# 本番形式①の解答用紙（印刷用）。python3 honban1_answer.py OUTDIR
import sys, os, importlib.util
spec=importlib.util.spec_from_file_location("hb", os.path.join(os.path.dirname(__file__),"honban1.py"))
sys.argv=[sys.argv[0],"none"]+sys.argv[1:]; hb=importlib.util.module_from_spec(spec); spec.loader.exec_module(hb)
out=sys.argv[2]
CSS="""<style>@page{size:A4;margin:12mm}
body{font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif;font-size:11pt;color:#111}
h1{font-size:15pt;margin:0 0 3mm}
.top{display:flex;gap:6mm;margin-bottom:3mm;font-size:11pt}.top div{border:1px solid #333;padding:2mm 4mm}
table{border-collapse:collapse;width:100%}td{border:1px solid #333;padding:0.6mm 2mm;vertical-align:top}
td.n{width:30mm;font-size:10pt;white-space:nowrap}td.p{width:12mm;font-size:9pt;text-align:center;color:#444}td.ok{width:10mm}
tr{break-inside:avoid}</style>"""
def H(L):
    long=lambda a,rule: len(a.split("|")[0])
    rows=""
    for ref,q,a,rule,exp,sc,k in L:
        n=long(a,rule); h= 32 if "英作文" in q else (18 if n>=24 else (12 if n>=10 else 8.5))
        rows+=f"<tr><td class=n>{ref.replace('問題','')}</td><td><div style='height:{h}mm'></div></td><td class=p>{sc}点</td><td class=ok></td></tr>"
    return rows
for nm,L in (("国語",hb.K),("英語",hb.E),("社会",hb.S),("数学",hb.M)):
    h=f"<!DOCTYPE html><html lang='ja'><head><meta charset='utf-8'><title>解答用紙 {nm}</title>{CSS}</head><body><h1>本番形式① {nm}　解答用紙</h1><div class=top><div>12月25日</div><div>時間 50分</div><div style='flex:1'>得点　　　　／ 50点</div></div><table><tr><td class=n>番号</td><td>答え</td><td class=p>配点</td><td class=ok>〇✕</td></tr>{H(L)}</table></body></html>"
    open(os.path.join(out,f"解答用紙1_{nm}.html"),"w").write(h)
print("ok")
