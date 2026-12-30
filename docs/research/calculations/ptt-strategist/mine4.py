# Saved from an AI research session, 2026-12-29 15:51 CST. Not reviewed.
from rt2 import *
from mine2 import E1
from mine import OneProp
def pr(l,*a):print('Z',l,*a)
for DA in(1.86,2.25):
  a=Air(DA,22.9,.75);o=OneProp(DA,22.9,.75)
  for kt in(115,120):
   for idle in(.15,.24):
    def c(air,E,R,x=0,af=4720):
        u,w=trip(air,E,W,R,kt=kt);return W-af-877-x-CREW-u-reserve(a,Eng(idle),w,R,kt=kt),u
    b=c(a,Eng(idle),300);n=c(o,E1(idle,1,True),300);s=c(a,Eng(idle,1,True),300,150)
    rr=[round(bis(lambda R:c(*z[:2],R,z[2])[0]-1000,0,3000)) for z in((a,Eng(idle),0),(o,E1(idle,1,True),0),(a,Eng(idle,1,True),150))]
    pr((DA,kt,idle),'300nm cargo/fuel A',[round(x) for x in b],'noshaft',[round(x) for x in n],'shaft150',[round(x) for x in s],'range1000',rr)
