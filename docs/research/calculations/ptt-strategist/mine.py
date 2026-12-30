# Saved from an AI research session, 2026-12-29 15:49 CST. Not reviewed.
from rt2 import *
import math
mT=Air(2.25,22.9,.75);mG=Air(2.15,27.06,.75);mid=Air(1.86,22.9,.75)
A1=math.pi*3.3**2/4
def pe(P,kt,n):  # ideal prop efficiency
    V=kt*KT;q=.5*RHO*V*V;T=P*1e3*ETA/V/n
    return 2/(1+math.sqrt(1+T/(q*A1)))
print("ME-1A drag area 1.86 L/D",[round(mid.ld(W,k),1) for k in(120,130,160)])
class OneProp(Air):  # feathered engine: 5% trim drag + loss from loading one disc
    asym=1.05
    def P(s,w,kt,extra=0):
        p=super().P(w,kt,extra)*s.asym
        return p*pe(p,kt,2)/pe(p,kt,1)
def run(air0,DA,b,a,kt,R,w0,f=1.):
    x=trip(air0,Eng(a,f),w0,R,kt=kt)[0]
    y=trip(OneProp(DA,b,.75),Eng(a,f,True),w0,R,kt=kt)[0]
    return x,y,100*(y/x-1)
for DA in(1.86,2.25):
  a0=Air(DA,22.9,.75);o=OneProp(DA,22.9,.75)
  for w0 in(7500,8000,8618):
    for kt in(110,115,120):
      p=a0.P(w0,kt); 
      print(DA,w0,kt,'P two %.0f one %.0f (limit 577)'%(p,o.P(w0,kt)),'prop loss %.1f%%'%(100*(pe(p*1.05,kt,2)/pe(p*1.05,kt,1)-1)),*['idle%.2f: %.0f->%.0f %.0f%%'%((a,)+run(a0,DA,22.9,a,kt,300,w0)) for a in(.15,.24)])
# shaft version same conditions
for w0 in(8000,8618):
  x=trip(mT,Eng(.24),w0,300,kt=115)[0];y=trip(mT,Eng(.24,1,True),w0,300,kt=115)[0];print('shaft 115',w0,round(x),round(y),round(100*(y/x-1)))
# gas pod: H2 trip, kerosene reserve, 50 nm alt, tank fraction vf bare, fittings 150
def gas(air,E,af,s,nm,vf,alt=50,kt=120,hf=1):
    ex=.2
    for _ in range(15):
        u,w2=trip(air,E,W,nm,HK*hf,ex,kt=kt);h=u/.95;ex=.23*(h/210*70/24*1.3)**(2/3)
    r=reserve(air,E,w2,nm,ex,alt=alt,kt=kt)
    return round(W-af-s-70-150-h/vf-CREW-r),round(u),round(h/vf+150),round(ex,2)
for nm in(60,120):
    for vf in(.054,.09,.12): print('gas pod',nm,vf,gas(mT,Eng(.24),4720,877,nm,vf))
# battery hops at lighter loads, generator reserve, 50 nm alternate
for wh in(176,235,260,300,350):
    print('C 2032 airframe',wh,{c:round(rangeC(4806,mG,wh,c,50,420) or 0) for c in(0,300,500,1000)},'today frame',{c:round(rangeC(4720,mT,wh,c,50,622) or 0) for c in(300,500,1000)})
# methanol quantities
for lab,air,af,s,f in(('today',mT,4720,877,1),('2032',mG,4806,1015,.82)):
    for nm in (120,300):
        for r,x in((False,0),(True,150)):
            E=Eng(.24,f,r);u,w=trip(air,E,W,nm,MK,kt=120);rr=reserve(air,E,w,nm,kt=120)
            print('MeOH',lab,nm,r,'burn',round(u),'cargo',round(W-af-s-x-100-CREW-u-rr),'H2 to make',round(u*6.048/32.04),'CO2',round(u*44.01/32.04))
        uk,_=trip(air,Eng(.24,f),W,nm,kt=120);print('  kero',round(uk),'CO2',round(uk*3.16))
