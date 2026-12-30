# Saved from an AI research session, 2026-12-29 15:49 CST. Not reviewed.
from rt2 import *
mT=Air(2.25,22.9,.75);aT=Air(1.78,22.9,.80)
for lab,air in(('arch drag',aT),('RT drag',mT)):
  for a in(.15,.24):
    for kt in(110,115,120,130):
        o=[]
        for R in(300,695):
            x=trip(air,Eng(a),8000,R,kt=kt)[0];y=trip(air,Eng(a,1,True),8000,R,kt=kt)[0];o.append(f'{R}: {x:.0f}->{y:.0f} {100*(y/x-1):.0f}%')
        print(lab,a,kt,'P %.0f kW'%air.P(8000,kt),o)
# asymmetric single-engine cruise without shaft: 5% more drag
class Asym(Air):
    def P(s,w,kt,extra=0): return super().P(w,kt,extra)*1.05
for a in(.15,.24):
    x=trip(mT,Eng(a),8000,300,kt=115)[0]
    e=Eng(a,1,True); y=trip(Asym(2.25,22.9,.75),e,8000,300,kt=115)[0]
    print('no shaft, +5% power',a,round(x),round(y),round(100*(y/x-1)))
