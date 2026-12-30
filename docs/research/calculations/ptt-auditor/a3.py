# Saved from an AI research session, 2026-12-29 15:13 CST. Not reviewed.
import math
exec(open('a2.py').read().split("reproduce(7580")[0])
W=8249; O=W*s.empty_fraction(W,D(1))
def case(nm,to,ld,extra,tank,dual,ms=m,emp=0,drag=1.0):
    U=W-O-extra-200-emp*W
    f=W*ff(nm,to,ld/drag,ms); b=W*ff(nm,to,ld/drag,replace(trip,headwind=ms.headwind))
    return round(U-(b*K/tank+(f-b)) if dual else U-f*K/tank), round((b if dual else f)*K)
sh=30+.01*W
for t in(.16,.196,.25,.35):
  print(t,'A 695x2 base',case(695,2,10.68,0,t,0),'B 589',case(589,1,10.68,0,t,0),'C +shape',case(589,1,14.2,sh,t,0),'D +dual',case(589,1,14.2,sh,t,1),'E half shape',case(589,1,12.4,sh,t,1),'F D+4%drag+70kg',case(589,1,14.2,sh+70,t,1,drag=1.04),'G F with +5% empty',case(589,1,14.2,sh+70,t,1,emp=.05,drag=1.04), '300nm F',case(300,1,14.2,sh+70,t,1,drag=1.04),'G',case(300,1,14.2,sh+70,t,1,emp=.05,drag=1.04))
print('kero same F airframe 589', round(W-O-sh-200-W*ff(589,1,14.2)), 'with +5%',round(W-O-sh-200-W*ff(589,1,14.2)-.05*W))
def fc(nm,ld,extra,fckw,eff,tank,size,bp,cd=1.06):
    U=W-O-extra-200; P=.18*W; cr=W*g*82.3/(ld*.82)/1000*cd/.85
    p=P if size=='full' else cr
    return round(U+P/3-p/fckw-P/4-(P-p)/bp-W*ff(nm,1,ld)/.353*cd/(eff*33.3)/tank)
print('FC1.0/25% 300nm: report method',fc(300,10.68,0,1,.43,.25,'full',1),'eff .50 full',fc(300,10.68,0,1,.50,.25,'full',1),'cruise .45 b1',fc(300,10.68,0,1,.45,.25,'c',1),'b2',fc(300,10.68,0,1,.45,.25,'c',2),'shape b2',fc(300,14.2,sh,1,.45,.25,'c',2),'shape b1',fc(300,14.2,sh,1,.45,.25,'c',1))
# heat
for P,eff,V,dT,rho,l in((1485,.43,30,40,1.2,'takeoff'),(760*1.06,.48,82,35,.95,'cruise')):
    Q=P*(1-eff)/eff; md=Q/(1.005*dT); print(l,'heat',round(Q),'air kg/s',round(md,1),'capture m2',round(md/(rho*V),2))
print('cowling frontal each', math.pi/4*(.087*22.9)**2, 'shrunk', math.pi/4*(.062*22.9)**2)
# seawater skin: h 3000-6000, dT 40
print('hull area for 1.97MW', [round(1970/(h*40/1000),1) for h in(2000,4000)])
print('takeoff heat 60 s MJ',1.97*60,'water evap kg',1.97*60/2.4)
print('boost thrust pct')
# bat wear
for pk,wh,pr,cy in((3109,260,1200,1000),(3109,350,500,2000),(3109,200,2000,500)): print('wear $/flight',round(pk*wh/1000*pr/cy))
sh_kwh=(4.21*100+60)*.9; print('kero kg 100nm',sh_kwh*.353,'$',sh_kwh*.353*1.27,'jet $/kg',162/(158.99*.8))
# yearly
for a in(176,235):
  print(a,[round((x/a)**(1/6)-1,3) for x in(260,350,500)])
# cruise power if 10.7 is best-L/D
for ld in(9.5,10.7,14.2): print('cruise kW at 8249',ld,round(W*g*82.3/(ld*.82)/1000))
print('boom vol', 2*math.pi/4*.6**2*4, 2*math.pi/4*.7**2*6)
print('GTL', 150/(150+67))
