# Saved from an AI research session, 2026-12-29 15:50 CST. Not reviewed.
from rt2 import *
from mine import OneProp,mT
class E1(Eng):  # no shaft: remove the 3% shaft loss
    def ff(s,P):
        two=s.b*(2*s.a*626+(1-s.a)*P); one=s.b*(s.a*626+(1-s.a)*P)
        return min(two,one) if s.rest and P<.95*626 else two
for DA in(1.86,2.25):
  for w0 in(8000,8618):
    for kt in(110,115,120):
      r=[]
      for a in(.15,.24):
        x=trip(Air(DA,22.9,.75),E1(a),w0,300,kt=kt)[0];y=trip(OneProp(DA,22.9,.75),E1(a,1,True),w0,300,kt=kt)[0];r.append(round(100*(y/x-1)))
      print('noshaft',DA,w0,kt,'idle .15/.24',r)
# hydrogen D cargo at ME-1A drag 1.86, and MeOH
import more
