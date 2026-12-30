# Saved from an AI research session, 2026-12-29 14:49 CST. Not reviewed.
import sys, math
sys.dont_write_bytecode=True
sys.path.insert(0,'./tools/sizing')
import sea_duck_sizing as s
from statistics import median
W=8618; g=9.81
ld=[s.implied_lift_drag(r) for r in s.REFERENCES if r.range_nm]
print('LD med,max',median(ld),max(ld))
ef=s.empty_fraction(W,s.Design(1)); print('empty frac',ef,'empty',ef*W,'spare after 200kg crew',W*(1-ef)-200)
eta=0.90*0.82
def per_nm(LD): return W*g*1852/(LD*eta)/3.6e6
print('kWh/nm',per_nm(11),per_nm(14),'kW at140',per_nm(11)*140,per_nm(14)*140)
use=0.80*0.90; climb=60; V=140
def rng(pack,mb,LD,res): return (pack*mb/1000*use-climb)/per_nm(LD)-res
r30=V*0.5; r_ifr=100+V*0.75
for nm,efr,LD in (('trend',ef,11),('clean',0.50,14)):
  for cargo in (0,500,1000):
    mb=W*(1-efr)-200-cargo
    print(nm,'cargo',cargo,'batt',round(mb),[ (p,round(p*mb/1000),'still-air total',round(rng(p,mb,LD,0)),'after30min',round(rng(p,mb,LD,r30)),'afterIFR',round(rng(p,mb,LD,r_ifr))) for p in (176,200,260,350,500)])
# required
air=(695*1.1+100)*V/(V-10)+0.75*V
for nm,efr,LD in (('trend',ef,11),('clean',0.50,14)):
  mb=W*(1-efr)-200-1000
  print('required pack for 695nm 1t',nm,(air*per_nm(LD)+climb)/use/mb*1000, 'air',air)
  for d in (100,200):
    print('  required, ',d,'nm + 30 min',((d+r30)*per_nm(LD)+climb)/use/mb*1000)
# NASA curves
f={'C':(9.6,659.1,.0436,2042.5,.7),'N':(0,801.8,.0607,2030.8,.8),'A':(32.5,1009,.0786,2030.6,.9)}
for k,(a,b,c,t,p) in f.items(): print(k,{y:(round(a+b/(1+math.exp(c*(t-y)))),'cell',round((a+b/(1+math.exp(c*(t-y))))/p)) for y in (2026,2030,2032)})
# rates
for a,b,n in ((176,260,6),(176,350,6),(235,500,6),(176,500,6)): print(a,b,n,(b/a)**(1/n)-1)
print('IEA',1.6**.1-1, '176 at 4.8% 6y',176*1.6**.6,'235',235*1.6**.6)
# turboprop + hybrid
sfc=0.58*0.45359/0.7457; print('kg/kWh shaft',sfc,'kWh shaft/kg',1/sfc)
def fuel(nm,W,LD=11):
  m=s.Mission(cruise=V if False else 160); d=s.Design(LD)
  return s.fuel_fraction(nm,1,m,d)*W
for d in (50,100,200,300,500,695):
  print('turboprop',d,'fuel incl reserves',round(fuel(d,W)),'cargo',round(W*(1-ef)-200-fuel(d,W)), 'trip fuel only', round(d*W*g*1852/(11*.82)/3.6e6*sfc))
for mb,eq,p in ((700,300,200),(700,300,260),(700,300,350)):
  E=p*mb/1000*use; fs=E*.9*sfc; pen=1000*g*1852/(11*.82)/3.6e6*sfc
  print('hybrid',p,'usable kWh',E,'fuel displaced kg',fs,'penalty kg/nm',pen,'breakeven nm',fs/pen,'electric cruise min',(E)/(per_nm(11)*V)*60)
# cost
esc=sum(1.025**i for i in range(20))/20
for n in (18,20): print('Beta set $',13e6/n/esc,13e6/n/esc/225)
print('solar', 400/4.5/.75)
print('X57',47/ (860*.45359)*1000,'Beta',45/255*1000,'NIO',150/575*1000)
