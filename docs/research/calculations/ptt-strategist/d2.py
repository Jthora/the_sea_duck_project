# Saved from an AI research session, 2026-12-29 15:49 CST. Not reviewed.
from rt2 import *
import rt2
mT=Air(2.25,22.9,.75);mG=Air(2.15,27.06,.75)
def D(af,s,air,E,nm,vf,hf,kt,xs=0,half=False):
    ex=.2
    for _ in range(12):
        u,w2=trip(air,E,W,nm,HK*hf,ex,kt=kt);h=u/.95;ex=.23*(h/210)**(2/3)
    fit=150+60*(h/210)**.5;r=reserve(air,E,w2,nm,ex,kt=kt)
    if half: r=max(r,E.ff(air.P(W-u/2,kt,ex))*(nm/2)/(kt-10)+.75*E.ff(air.P(W-u,110,ex)))
    return round(W-af-s-xs-70-fit-h/vf-CREW-r),round(u),round(h),round(r)
for lab,af,s,air,f,vf,hf in(('today',4720,877,mT,1,.26,1),('2032',4806,1015,mG,.82,.45,.95),('2032 air, Shuttle tank',4806,1015,mG,.82,.26,.95)):
    for nm in(120,300,695):
        print(lab,nm,'D',D(af,s,air,Eng(.24,f),nm,vf,hf,120),'D+shaft150',D(af,s,air,Eng(.24,f,True),nm,vf,hf,120,150),'mid',D(af,s,air,Eng(.24,f),nm,vf,hf,120,0,True))
# fuel cell vs turbine hydrogen per 300 nm, RT inputs
air=mG;E=Eng(.24,.82)
u,_=trip(air,E,W,300,HK*.95,.25);us,_=trip(air,Eng(.24,.82,True),W,300,HK*.95,.25,kt=120)
w=W;v=90/.93/.47/33.33
for _ in range(20):v+=air.P(W-v,130,.25)/.93/.47/33.33*15/120
print('H2/300nm turbine two engines %.0f, resting %.0f, fuel cell %.0f'%(u,us,v))
print('524 today',D(4720,877,mT,Eng(.24),524,.26,1,120),D(4720,877,mT,Eng(.24,1,True),524,.26,1,120,150),D(4720,877,mT,Eng(.24),524,.26,1,120,0,True),'2032',D(4806,1015,mG,Eng(.24,.82),524,.45,.95,120))
for lab,air,af,s,f in(('today',mT,4720,877,1),('2032',mG,4806,1015,.82)):
  for r,x in((False,0),(True,150)):
    print(lab,r,'A range1000 @120', bis(lambda R:W-af-s-x-1200-(lambda uw:uw[0]+reserve(air,Eng(.24,f,r),uw[1],R,kt=120))(trip(air,Eng(.24,f,r),W,R,kt=120)),0,3000))
