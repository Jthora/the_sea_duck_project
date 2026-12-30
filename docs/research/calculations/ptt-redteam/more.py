# Saved from an AI research session, 2026-12-29 15:45 CST. Not reviewed.
from rt2 import *
import rt2
mT=Air(2.25,22.9,.75);mG=Air(2.15,27.06,.75);aT=Air(1.78,22.9,.8);aG=Air(1.78,27.06,.8)
def cA(af,s,air,E,nm,kt,mult=1.,xs=0):
    u,w=trip(air,E,W,nm,mult,kt=kt);return W-af-s-xs-CREW-u-reserve(air,E,w,nm,kt=kt),u
print('cargo@300/695 & trip fuel, 120 kt')
for lab,air,af,eng,f in(('RT today',mT,4720,442,1.),('RT 2032',mG,4806,580,.82)):
    s=eng+435
    for nm in(300,695):
        a=cA(af,s,air,Eng(.24,f),nm,120);b=cA(af,s+120,air,Eng(.24,f,True),nm,120);c=cA(af,s+180,air,Eng(.24,f,True),nm,120)
        m=cA(af,s,air,Eng(.24,f),nm,120,MK,100);ms=cA(af,s+150,air,Eng(.24,f,True),nm,120,MK,100)
        print(lab,nm,'A %.0f/%.0f'%a,'shaft120 %.0f/%.0f'%b,'shaft180 %.0f'%c[0],'MeOH %.0f/%.0f'%m,'MeOH+shaft150 %.0f/%.0f'%ms)
# sensitivity: one at a time on A today 1000 kg range
b=lambda air,a,af:bis(lambda R:cargoA(af,877,air,Eng(a),R)-1000,0,3000)
print('A today range1000: arch',b(aT,.15,4720),'drag only',b(mT,.15,4720),'idle only',b(aT,.24,4720),'both',b(mT,.24,4720))
g2=lambda air,a,af:bis(lambda R:cargoA(af,1015,air,Eng(a,.82),R)-1000,0,3000)
print('A 2032: arch',g2(aG,.15,4548),'no 3pt',g2(aG,.15,4806),'drag',g2(mG,.15,4548),'idle',g2(aG,.24,4548),'all',g2(mG,.24,4806))
# E sens
print('E: arch',rangeE(4548,aG,1000)[0],'no 3pt',rangeE(4806,aG,1000)[0],'drag',rangeE(4548,mG,1000)[0],'both',rangeE(4806,mG,1000)[0])
# D hydrogen range with fixed 210 kg
def dr(air,E,hf,vf,af,eng):
    fit=210;ex=.23
    return bis(lambda R:.95*210-trip(air,E,W,R,HK*hf,ex)[0],0,3000)
print('D fixed-tank H2 range today/2032 RT',dr(mT,Eng(.24),1,.26,0,0),dr(mG,Eng(.24,.82),.95,.45,0,0),'arch',dr(aT,Eng(.15),1,.26,0,0),dr(aG,Eng(.15,.82),.95,.45,0,0))
# thrust arch FoM
for P in(1400e3,1566e3,1866e3):
    T=thrust(P,3.3,2,15,.75,1.17);print(P/1e3,round(T/1e3,1),[round(T/(8618*g/k)-1,2) for k in(4,3.5,2.9)])
# OEI
for DA,b,k in((1.78,22.9,.8),(2.25,22.9,.75),(2.15,27.06,.75)):
    v=1.2*math.sqrt(2*W*g/(1.17*61*2));q=.5*1.17*v*v;CL=W*g/(q*61);d=q*(DA+.037*61)+q*61*CL*CL/(math.pi*b*b/61*k)
    print('OEI 2%% kW',round((d+.02*W*g)*v/.75/1e3),'level',round(d*v/.75/1e3),round(v/KT))
# C pack needed 50 nm alt50
for lab,air,af in(('arch',aG,4548),('RT',mG,4806),('RT+5',mG,5237)):
    for nm in(50,120):
        x=bis(lambda wh:nm*-1+0 if False else (nm-(rangeC(af,air,max(wh,251),1000,50,420) or 0)),0,3000) if (rangeC(af,air,251,1000,50,420) or 0)<nm else '<251'
        print('C pack',lab,nm,x)
# GTL buckling, solid laminate outer shell
R=.3556;L=1.0
for E in(50e9,70e9):
    t=R*(1.5*101325*(L/R)/(.92*E))**.4;print('GTL shell t mm %.1f kg %.1f'%(t*1e3,t*1580*(2*math.pi*R*L+2*1.38*math.pi*R*R/1.0)))
import math as m
def gc(a,b):
    la1,lo1,la2,lo2=map(m.radians,(*a,*b));h=m.sin((la2-la1)/2)**2+m.cos(la1)*m.cos(la2)*m.sin((lo2-lo1)/2)**2
    return 2*3440.065*m.asin(m.sqrt(h))
print('Salinas-SCY',gc((-2.205,-80.989),(-.91,-89.617)),'GYE-SCY',gc((-2.157,-79.884),(-.91,-89.617)))
# flood
print('free surface GM loss 2.5 m bay',.8*2.5*3.5**3/12/(8.618/1.025),'pod KG .23')
