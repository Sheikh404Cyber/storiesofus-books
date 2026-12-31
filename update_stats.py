import json, subprocess, sys
ids=["H6ffrOPl5Vs","7iWxFQYRcA4","yP0Cz0886YM","iyeJm9hiH48","r0OJuM2tnT0","Rk75ZARwhIU"]
out={"videos":{}}
for vid in ids:
    try:
        r=subprocess.run([sys.executable,"-m","yt_dlp","--skip-download","--print","%(view_count)s|%(comment_count)s","https://www.youtube.com/watch?v="+vid],capture_output=True,text=True,timeout=120)
        line=r.stdout.strip().splitlines()[-1]
        v,c=line.split("|")
        out["videos"][vid]={"views":int(v or 0),"comments":int(c or 0) if c not in ("NA","None","") else 0}
    except Exception as e:
        print(vid,"failed",e)
if out["videos"]:
    open("stats.json","w").write(json.dumps(out))
    print(out)
