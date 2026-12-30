# Saved from an AI research session, 2026-12-29 15:50 CST. Not reviewed.
from rt2 import *
from more import cA
from d2 import D
m2=Air(1.86,22.9,.75)
E=Eng(.24);R=Eng(.24,1,True)
print("DRAG 1.86 today, 120 kt")
for nm in(120,300,524,695):
    print(nm,'A',[round(x) for x in cA(4720,877,m2,E,nm,120)],'rest+150',[round(x) for x in cA(4720,877+150,m2,R,nm,120)],'F',[round(x) for x in cA(4720,877,m2,E,nm,120,MK,100)],'D',D(4720,877,m2,E,nm,.26,1,120),'mid',D(4720,877,m2,E,nm,.26,1,120,0,True)[0])
print("DRAG 2.25 today")
for nm in(60,120,300,524):
    print(nm,'A',[round(x) for x in cA(4720,877,Air(2.25,22.9,.75),E,nm,120)],'F',[round(x) for x in cA(4720,877,Air(2.25,22.9,.75),E,nm,120,MK,100)],'F+5pt',round(cA(5151,877,Air(2.25,22.9,.75),E,nm,120,MK,100)[0]),'D+5',D(5151,877,Air(2.25,22.9,.75),E,nm,.26,1,120)[0])
