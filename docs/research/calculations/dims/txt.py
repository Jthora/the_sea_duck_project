# Saved from an AI research session, 2026-12-29 14:36 CST. Not reviewed.
import sys,re,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
for m in list(re.finditer(sys.argv[2],t))[:25]: print('  ..',t[max(0,m.start()-120):m.end()+120])
