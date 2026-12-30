# Saved from an AI research session, 2026-12-29 15:11 CST. Not reviewed.
import sys,re,html,subprocess
u,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 220
r=subprocess.run(["curl","-sL","--compressed","-m","45","-A","Mozilla/5.0",u],capture_output=True).stdout.decode("utf8","ignore")
t=re.sub(r"(?s)<(script|style).*?</\1>"," ",r);t=html.unescape(re.sub(r"<[^>]+>"," ",t));t=re.sub(r"\s+"," ",t)
print("##",u,len(t));last=-999;c=0
for m in re.finditer(k,t,re.I):
    if m.start()<last+n: continue
    last=m.start();c+=1
    if c>9:break
    print(" *",t[max(0,m.start()-n):m.end()+n])
