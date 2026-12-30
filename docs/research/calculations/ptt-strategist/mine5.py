# Saved from an AI research session, 2026-12-29 15:53 CST. Not reviewed.
from rt2 import *
from more import cA
a=Air(2.25,22.9,.75);g2=Air(2.15,27.06,.75)
for l,air,af,s,f in(('today',a,4720,877,1),('2032',g2,4806,1015,.82),('today+5',a,5151,877,1),('2032+5',g2,5237,1015,.82)):
    print('Z F',l,'range1000',bis(lambda R:cA(af,s,air,Eng(.24,f),R,120,MK,100)[0]-1000,0,3000),'300nm',round(cA(af,s,air,Eng(.24,f),300,120,MK,100)[0]))
