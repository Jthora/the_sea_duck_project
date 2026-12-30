# Saved from an AI research session, 2026-12-29 15:13 CST. Not reviewed.
import sys;sys.path.insert(0,'./tools/sizing')
sys.dont_write_bytecode=True
import sea_duck_sizing as s, math
for w in(8618,): print("trend empty",s.empty_fraction(w,s.Design(1)),s.SCATTER)
from statistics import median
print("L/D eff",[ (r.name,round(s.implied_lift_drag(r),1)) for r in s.REFERENCES if r.range_nm])
exec(open('calc.py').read().split('print("--- geometry')[0])
exec("def need(V,fa,h=10000,W=18000,b=64,eta=.85):\n v=V*KT;q=.5*rho(h)*v*v;D=q*fa+W*W/(q*pi*b*b*e);return D*v/550/eta,W/D")
for b,l in((64,'ME'),(75,'SD 75ft')):
  for V in(125,160,180): print(l,V,[(f,"%.0fhp %.1f"%need(V,f,b=b,W=17500)) for f in(15,18,20,24)])
w=6.5;L=273.5*w/48.5
cg=(139-.5)/273.5;print("cg frac",cg,"hold centre arm ft",(1928-782)/1873*L-cg*L,"shift ft",8000*((1928-782)/1873-cg)*L/19000,"MAC",59.5*w/48.5)
arm=(0.559-cg)*L;st=(1-.559)*L;print("gear aft of cg",arm,"stern aft of gear",st,"tip load",11900*arm/st)
for c in(.45,.5,.53):print("cg",c,11900*(.559-c)*L/st)
# light draft
print("NACA beam at 19000",(19000/(63*3.87))**(1/3), "SD C",19000/(63*12.6**3), "ME",19000/(63*6.5**3))
print("leak",[ .6*6*(g/12)*math.sqrt(64.4*.6)*448.8 for g in(.05,.1)],"gpm")
print("G-73 draft check? fuel 720gal",720*6.7)
I=.6*6.5*33**3/12;V=11900/64;tr=2000*18/(11900*(I/V-4));print("trim deg",math.degrees(tr),"stern sinks",18*tr+2000/(64*6.5*33*.75))
print("180% vol",1.8*19000/62.4)
