# Saved from an AI research session, 2026-12-29 15:13 CST. Not reviewed.
import sys;sys.path.insert(0,'./tools/sizing')
sys.dont_write_bytecode=True
import sea_duck_sizing as s
from dataclasses import replace
m=s.Mission(cruise=170)
for n,shift,ld in(("good",-.045,12.5),("use",.015,10.5),("poor",.075,8.5)):
    d=s.Design(ld,shift)
    W=s.NORMAL_CATEGORY_KG
    print(n,"empty %.3f"%s.empty_fraction(W,d),[(nm,round(W*(1-s.empty_fraction(W,d)-s.fuel_fraction(nm,1,m,d))-m.people)) for nm in(270,350,540)])
exec(open('calc.py').read().split('print("--- geometry')[0])
import math
for c in(2.0,2.4): print("SD stall",math.sqrt(2*28.9/(.0023769*c))/1.688)
