# Saved from an AI research session, 2026-12-29 15:10 CST. Not reviewed.
import sys,math
sys.dont_write_bytecode=True
sys.path.insert(0,'./tools/sizing')
import sea_duck_sizing as s
from dataclasses import replace
m=s.Mission(); T=s.scenarios('turboprop')['Typical']
print('slope',s.SLOPE,'int',s.INTERCEPT,'sc',s.SCATTER,'ef 8618',s.empty_fraction(8618,T),'7580',s.empty_fraction(7580,T))
V=s.ROUTES['Via Guayaquil']
for r in s.REFERENCES: 
    if r.range_nm: print(r.name,round(s.implied_lift_drag(r),2), r.engine)
P=s.PLACES
P['Manta']=(-0.946,-80.679);P['Salinas']=(-2.205,-80.989);P['Baltra']=(-0.454,-90.266)
for a,b in [('Guayaquil','Floreana'),('Guayaquil','San Cristobal'),('Floreana','San Cristobal'),('Manta','San Cristobal'),('Salinas','San Cristobal'),('San Cristobal','Baltra')]: print(a,b,round(s.distance(a,b)))
def sz(nm,to,d=T,ms=m):
    # custom stretch
    ff=s.fuel_fraction(nm,to,ms,d); fixed=ms.cargo+ms.people
    lo=fixed
    w=fixed
    while w<60000:
        if w*(1-s.empty_fraction(w,d)-ff)>=fixed: return round(w),round(w*ff)
        w+=1
    return None
base=sz(695,2);print('base',base)
print('1kg growth', [sz(695,2,ms=replace(m,cargo=1000+x)) for x in (100,120,300)])
print('growth 100nm',sz(100,1),sz(100,1,ms=replace(m,cargo=1100)))
for e in (-.03,-.02,-.01,.01,.02,.03,.05): print('empty',e,sz(695,2,replace(T,empty_shift=e)))
for ld in (9,10,11,12,13,13.8,14): print('LD',ld,sz(695,2,replace(T,lift_drag=ld)))
print('589 1to',sz(589,1),'533',sz(533,1),'589 alt50',sz(589,1,ms=replace(m,alternate=50)))
cargo=lambda nm,to,d,W=8618,ms=m: W*(1-s.empty_fraction(W,d)-s.fuel_fraction(nm,to,ms,d))-200
for e in (0,.03,.05,.07): print('cargo@8618 empty shift',e,[round(cargo(n,t,replace(T,empty_shift=e))) for n,t in((100,1),(300,1),(589,1),(695,2))])
