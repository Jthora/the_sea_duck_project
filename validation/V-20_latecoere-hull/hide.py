"""Print a tank report without its answers. python3 -I hide.py file.pdf [first last]. No pages: one line per page (words, share of digits, captions)."""
import re,subprocess,sys
pdf=sys.argv[1]; a=list(map(int,sys.argv[2:4])); HIDE=re.compile(r"resist|R/|best trim|hump|maximum|minimum|increas|decreas|greater|less than|higher|lower|conclu|porpois|compar|C_?R|trimming mom|superior|inferior|agree|excess|result|favou?r|good|poor|better|spray|load[- ]resistance|\bratio of load",re.I)
t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\f")
for i,p in enumerate(t,1):
    if a and not a[0]<=i<=a[1]: continue
    L=[l for l in p.splitlines() if l.strip()]; d=sum(c.isdigit() for c in p)/max(1,len(re.sub(r"\s","",p)))
    if not a:
        print(i,len(p.split()),f"{d:.2f}",[re.sub(r"\s+"," ",l)[:110] for l in L if re.search(r"\b(table|figure|fig\.)\s*[\dIVX]+",l,re.I)][:4]); continue
    print(f"--- page {i}"); [print("[hidden]" if HIDE.search(l) or sum(c.isdigit() for c in l)>25 else l[:150]) for l in L]
