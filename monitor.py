import json, hashlib, urllib.request, datetime, pathlib
p=pathlib.Path("report.json")
old=json.loads(p.read_text()) if p.exists() else {"sources":{}}
urls=["https://scholarscup.org/calendar/2027-abu-dhabi/","https://challengeon.atrc.ae/en/challenges/jic2026","https://www.mubarmijalemarat.com/","https://uaesg.com/chess","https://sportscup.adek.ae/en","https://sasmo.sg/","https://kenkenuae.com/championship","https://aurak.ac.ae/iwam-rak-eisc-2027","https://robofestuae.com/","https://beta.scholarscup.org/calendar/","https://codebattle.tech/","https://edustream.ae/steam-champions-uae-2026-2027/","https://www.kangaroouae.org/iksc","https://www.kangaroouae.org/iklc"]
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=4))).isoformat()
out={"checked":now,"sources":{}}
for u in urls:
    prev=old["sources"].get(u,{})
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"YoungAchieversMonitor/1.0"})
        with urllib.request.urlopen(req,timeout=15) as r: data=r.read(3000000)
        h=hashlib.sha256(data).hexdigest()
        state="변경 감지 · 검증 필요" if prev.get("hash") and prev["hash"]!=h else "공고 확인 필요"
        out["sources"][u]={"hash":h,"state":state}
    except Exception:
        out["sources"][u]={**prev,"state":"사이트 점검 실패"}
p.write_text(json.dumps(out,ensure_ascii=False,indent=2))
