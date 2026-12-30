# Saved from an AI research session, 2026-12-29 15:43 CST. Not reviewed.
# independent concept check. Own polar, own fuel line, step integration.
import math
from rt import rho,thrust
g=9.80665;KT=.514444;RHO=rho(3048);S=61.;ETA=.82
class Air:
    def __init__(s,DA,b,e=.75): s.DA=DA;s.k=1/(math.pi*b*b/S*e)
    def P(s,w,kt,extra=0):       # shaft kW
        V=kt*KT;q=.5*RHO*V*V;CL=w*g/(q*S)
        return (q*(s.DA+extra)+q*S*s.k*CL*CL)*V/ETA/1e3
    def ld(s,w,kt): return w*g*kt*KT/ETA/1e3/s.P(w,kt)
class Eng:
    # fuel = b*(n*a*Pr+(1-a)*P); passes .353 kg/kWh at 400 kW per engine, Pr=626 (architect's rating at height)
    def __init__(s,a,f=1.,rest=False): s.a=a;s.b=.353*f/(a*626/400+1-a);s.rest=rest
    def ff(s,P):
        two=s.b*(2*s.a*626+(1-s.a)*P); one=s.b*(s.a*626+(1-s.a)*P*1.03)
        return min(two,one) if s.rest and P*1.03<.95*626 else two
HK=11.94/33.33; MK=11.94/5.53
def trip(air,eng,w,nm,mult=1.,extra=0,kt=130,hw=10):
    u=.01*w*mult;w-=u;n=max(6,int(nm/40))
    for _ in range(n):
        d=eng.ff(air.P(w,kt,extra))*mult*(nm/n)/(kt-hw);w-=d;u+=d
    return u,w
def reserve(air,eng,w,nm,extra=0,alt=100,kt=130,hw=10):
    d=eng.ff(air.P(w,kt,extra))*(.1*nm+alt)/(kt-hw);w-=d
    return d+.75*eng.ff(air.P(w,110,extra))
def bis(f,lo=0,hi=4000):
    if f(lo)<0:return None
    for _ in range(40):
        m=(lo+hi)/2;lo,hi=(m,hi) if f(m)>=0 else (lo,m)
    return lo
W=8618.;CREW=200.
def cargoA(af,sys,air,eng,nm,w=W,mult=1.,xs=0):
    u,w2=trip(air,eng,w,nm,mult);return w-af-sys-xs-CREW-u-reserve(air,eng,w2,nm)
def cargoD(af,sys,air,eng,nm,vf,hf=1.,half=False):
    best=None
    ex=.2
    for _ in range(12):
        u,w2=trip(air,eng,W,nm,HK*hf,ex);h=u/.95;ex=.23*(h/210)**(2/3)
    fit=150+60*(h/210)**.5; r=reserve(air,eng,w2,nm,ex)
    if half: # hydrogen lost at midpoint: finish on kerosene and hold 45 min
        need=eng.ff(air.P(W-u/2,130,ex))*(nm/2)/120+.75*eng.ff(air.P(W-u,110,ex)); r=max(r,need)
    return W-af-sys-70-fit-h/vf-CREW-r,h,h/(h/vf+fit)
def rangeC(af,air,wh,cargo,alt=100,prop=622,W=W):
    oe=af+prop+250
    def f(r):
        ep=air.P(W,130,.1);ker=((.1*r+alt)/120*ep+.75*air.P(W,110,.1))/.9*(.40 if wh<250 else .36)
        return (W-oe-CREW-cargo-310-ker)*.93*wh/1000*.72-34-r*ep/120/.92
    return bis(f)
def rangeE(af,air,cargo,vf=.55,fc=1.0,pen=0):
    dry=af+pen+280+140+250+700/fc+350+110;h=200
    for _ in range(80):h=(W-dry-CREW-cargo-(150+60*(max(h,1)/210)**.5))*vf
    if h<20:return None,h
    ex=.23*(h/210)**(2/3)
    def f(nm):
        u=90/.93/.47/33.33;w=W-u;n=max(6,int(nm/40));k=1/.93/.47/33.33
        for _ in range(n):
            d=air.P(w,130,ex)*k*(nm/n)/120;w-=d;u+=d
        d=air.P(w,130,ex)*k*(.1*nm+100)/120+.75*air.P(w,110,ex)*k
        return .95*h-u-d
    return bis(f),h
if __name__=="__main__":
    aT=Air(1.78,22.9,.80);aG=Air(1.78,27.06,.80)      # architect-equivalent
    mT=Air(2.25,22.9,.75);mG=Air(2.15,27.06,.75)      # red team
    for n,a in(('arch today',aT),('arch 2032',aG),('RT today',mT),('RT 2032',mG)): print(n,'L/D',[round(a.ld(W,k),1) for k in(110,130,160)],'kW',[round(a.P(W,k)) for k in(110,130,160)])
    print('part-load both/one kg/h at P130 today', [(a,round(Eng(a).ff(mT.P(W*.95,130))),round(Eng(a,1,True).ff(mT.P(W*.95,130)))) for a in(.15,.24)])
    for lab,T,G2,a,afT,afG in(('ARCHITECT INPUTS',aT,aG,.15,4720,4548),('RED TEAM INPUTS',mT,mG,.24,4720,4806),('RED TEAM +5pt',mT,mG,.24,5151,5237)):
        print('\n==',lab)
        for t,air,af,eng,f in((1,T,afT,442,1.),(0,G2,afG,580,.82)):
            s=eng+435;E=Eng(a,f);ER=Eng(a,f,True);n='today' if t else '2032'
            r=lambda fn:bis(fn,0,3000)
            A=lambda c:r(lambda R:cargoA(af,s,air,E,R)-c)
            print(n,'A range500/1000',A(500),A(1000),'cargo300/695',round(cargoA(af,s,air,E,300)),round(cargoA(af,s,air,E,695)))
            full=568 if t else 370
            print(n,'B full range1000',r(lambda R:cargoA(af,s+full,air,ER,R)-1000),'cargo300',round(cargoA(af,s+full,air,ER,300)),'| shaft120 cargo300/695',round(cargoA(af,s+120,air,ER,300)),round(cargoA(af,s+120,air,ER,695)),'shaft180',round(cargoA(af,s+180,air,ER,300)),
               'trip fuel300 A/B',round(trip(air,E,W,300)[0]),round(trip(air,ER,W,300)[0]))
            wh=176 if t else 300
            print(n,'C range 500/1000',rangeC(af,air,wh,500,prop=622 if t else 420),rangeC(af,air,wh,1000,prop=622 if t else 420),'alt50',rangeC(af,air,wh,1000,50,622 if t else 420))
            for nm in(300,695):
                x=cargoD(af,s,air,E,nm,.26 if t else .45,1. if t else .95);y=cargoD(af,s,air,E,nm,.26 if t else .45,1. if t else .95,True)
                print(n,'D',nm,[round(z,2) for z in x],'midpoint rule',round(y[0]))
            print(n,'Methanol trip+kero reserve 300/120',round(cargoA(af,s,air,E,300,mult=MK,xs=100)),round(cargoA(af,s,air,E,120,mult=MK,xs=100)),'with resting engine+shaft',round(cargoA(af,s+120,air,ER,300,mult=MK,xs=100)),'D+shaft 300',round(cargoD(af,s+120,air,ER,300,.26 if t else .45,1. if t else .95)[0]),'fuel',round(trip(air,E,W,300,MK)[0]))
        print('2032 E range500/1000',rangeE(afG,G2,500),rangeE(afG,G2,1000),'FC.6',rangeE(afG,G2,1000,fc=.6),'45%',rangeE(afG,G2,1000,.45))
