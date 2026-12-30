# Saved from an AI research session, 2026-12-29 15:06 CST. Not reviewed.
import sys,re,html
t=open(sys.argv[1],errors='ignore').read()
b=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>','',t);b=html.unescape(re.sub(r'<[^>]+>','\n',b));b=re.sub(r'[ \t]+',' ',b);b=re.sub(r'\n\s*\n+','\n',b)
print(b)
