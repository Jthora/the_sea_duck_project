# Saved from an AI research session, 2026-12-29 15:11 CST. Not reviewed.
import sys,math
sys.dont_write_bytecode=True
sys.path.insert(0,'./tools/sizing')
import sea_duck_sizing as s
from dataclasses import replace
m=s.Mission(); g=9.81
def D(ld): return s.Design(ld)
def ff(nm,to,ld,ms=m): return s.fuel_fraction(nm,to,ms,D(ld))
trip=replace(m,contingency=0,alternate=0,hold_hours=0)
K=.374 # H2 kg per kg kerosene, back-solved from report 1 (340/909)
def reproduce(W,OEW,label,ld=10.68,ms=m,extra=0):
    print('\n',label,'W',W,'OEW',round(OEW+extra))
    legs=[(100,1),(200,1),(300,1),(589,1),(695,2)]
    U=W-OEW-extra-200
    F=[W*ff(n,t,ld,ms) for n,t in legs]
    Tp=[W*ff(n,t,ld,replace(trip,headwind=ms.headwind,cruise=ms.cruise)) for n,t in legs]
    print('fuel',[round(x) for x in F],'trip',[round(x) for x in Tp],'reserve share',[round(1-b/a,2) for a,b in zip(F,Tp)])
    print('kerosene',[round(U-f) for f in F])
    for t in(.16,.25,.35):
        print('H2 tank',t,[round(U-f*K/t) for f in F],' +kero reserve',[round(U-b*K/t-(a-b)) for a,b in zip(F,Tp)], 'H2kg trip',[round(b*K) for b in Tp])
    P=.18*W
    for fc,mot,t,eff,cd in((1.0,4,.25,.43,1.06),(1.0,4,.25,.50,1.06),(1.5,5,.35,.46,1.04)):
        o=U+P/3-P/fc-P/mot
        print('FC full',fc,t,eff,[round(o-f/.353*cd/(eff*33.3)/t) for f in F])
        cr=W*g*82.3/(ld*.82)/1000*cd/.85
        for bp in(1,2):
            o=U+P/3-cr/fc-P/mot-max(0,P-cr)/bp
            print('  FC cruise',round(cr),'kW batt kW/kg',bp,[round(o-f/.353*cd/(eff*33.3)/t) for f in F])
        print('  FC cruise, kero reserve? n/a')
reproduce(7580,4811,'REPORT1 check')
W=8249; O=W*s.empty_fraction(W,D(1))
reproduce(W,O,'CURRENT baseline')
reproduce(W,O,'CURRENT + report3 shape L/D 14.2',14.2,m,30+.01*W)
print('\nBATTERY 8618')
for lab,emp,ld in(('rep2 trend',.6317,11),('new trend',.646,11),('new trend+shape',.646+.01+30/8618,14.2),('70% empty+shape',.70,14.2),('58%+shape',.58,14.2),('stretch',.50,14)):
    for c in(1000,500):
        B=8618*(1-emp)-200-c; e=8618*g*1852/(ld*.74*3.6e6)
        r=[]
        for wh in(176,235,260,350,500):
            old=(B*wh*.72/1000-60)/e-70
            new=(B*wh*.95*.9/1000-60)/e+ .8*1500*ld/1852 -70
            r.append((wh,round(old),round(new)))
        print(lab,c,'batt',round(B),'kWh/nm',round(e,2),r)
print('\nTHRUST two props, FM .82, speeds 0,15 m/s')
def T(P,Dm,V,k):
    A=math.pi*Dm**2/4; lo,hi=1,1e5
    P=P*k
    for _ in range(80):
        t=(lo+hi)/2
        if t*(V/2+math.sqrt(V*V/4+t/(2*1.225*A)))>P: hi=t
        else: lo=t
    return t
k=.82**1.5
for hp in(750,950,1050):
  for Dm in(2.6,3.3,3.9):
    P=hp*745.7; print(hp,Dm,[round(2*T(P,Dm,V,k)/1000,1) for V in(0,15)],'+150kW each',[round(2*T(P+150e3,Dm,V,k)/1000,1) for V in(0,15)])
print('need',[round(w*g/2.9/1000,1) for w in(7580,8249,8618)],'1/4',[round(w*g/4/1000,1) for w in(8249,)])
