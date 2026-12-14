import json,re,sys
src,dst=sys.argv[1],sys.argv[2]
out=["# 指示書づくりの会話の記録(2026-12-04〜)","","依頼者の発言と窓口の返答の本文。道具の呼び出しと結果は省いた。2026-12-04 より前は、要約が docs/CURRENT.md にある。指示書の完成物には含めない。",""]
def clean(s):
    s=re.sub(r"<system-reminder>.*?</system-reminder>","",s,flags=re.S)
    s=re.sub(r"<[a-z_-]+-reminder>.*?</[a-z_-]+-reminder>","",s,flags=re.S)
    return s.strip()
last=None
for line in open(src):
    try:o=json.loads(line)
    except: continue
    t=o.get("type"); m=o.get("message") or {}
    c=m.get("content"); ts=(o.get("timestamp") or "")[:16].replace("T"," ")
    if t=="user":
        txt=c if isinstance(c,str) else "\n".join(b.get("text","") for b in c if isinstance(b,dict) and b.get("type")=="text")
        txt=clean(txt)
        if not txt or txt.startswith("This session is being continued") or "Request interrupted" in txt and len(txt)<60: continue
        if "worker process was restarted" in txt: continue
        out+=[f"## 依頼者({ts} UTC)","",txt,""]; last="u"
    elif t=="assistant" and isinstance(c,list):
        txt="\n".join(b.get("text","") for b in c if b.get("type")=="text").strip()
        txt=re.sub(r"^(#{1,3}) ",lambda m:"#"*(len(m.group(1))+2)+" ",txt,flags=re.M)
        if not txt or txt=="No response requested.": continue
        if last=="a": out+=[txt,""]
        else: out+=[f"## 窓口({ts} UTC)","",txt,""]
        last="a"
open(dst,"w").write("\n".join(out))
