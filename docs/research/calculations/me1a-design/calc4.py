# Saved from an AI research session, 2026-12-29 15:15 CST. Not reviewed.
import math
pi=math.pi; e=.8
def rho(h): return .0023769*(1-6.8756e-6*h)**4.2559
KT=1.68781
print("--- geometry, w=hull width ft")
for w in(6.0,6.5,7.0):
    p=w/48.5; b=445*p; S=445*(69+49)/2*p*p
    print(w,"span dn %.1f up %.1f S %.0f AR %.2f len %.1f hull %.1f boomsp %.1f D %.1f-%.1f tailspan %.1f W/S %.1f"%(b,b*579/539,S,b*b/S,376/48.5*w,273.5*p,122.5*p,2*105/160*w*.95,69*p/.95,122*p,19000/S),
     "vol h for 840: %.2f"%(840/(1272/328*w*(w-.5)*.92)))
print("Vh",(122*30*212)/(26250*59.5))
# f benchmarks: f = (D-Dind)/q
def f(V,h,W,b,shp,lapse,eta=.83):
    v=V*KT;q=.5*rho(h)*v*v;D=eta*shp*lapse*550/v;Di=W*W/(q*pi*b*b*e);return (D-Di)/q,D,q
print("--- equivalent drag area sq ft (hp fraction assumed)")
for n,a in {"1900D 280@20k":(280,20000,16000,57.75,2558),"SkyCourier 210@10k":(210,10000,18000,72.25,2220),"Seastar 180@10k":(180,10000,10500,58.2,1300),"G73 187@6k":(187,6000,12750,66.67,1200)}.items():
    ls=(.7,.8) if '1900' in n else (.9,1.0)
    if 'G73' in n: ls=(.9,1.0)
    print(n,["%.1f"%f(*a,l)[0] for l in ls])
print("--- ME-1A speed for f and power, 10,000 ft, W 18000, b 64 up")
def speed(fa,shp,h=10000,W=18000,b=64,eta=.85):
    lo,hi=100,350
    for _ in range(60):
        V=(lo+hi)/2;v=V*KT;q=.5*rho(h)*v*v;D=q*fa+W*W/(q*pi*b*b*e)
        if D*v/550>eta*shp: hi=V
        else: lo=V
    return V
for fa in(13,15,17,19,21): print(fa,["%d:%.0f"%(s,speed(fa,2*s*.92)) for s in(850,1050,1200,1279,1400)])
def need(V,fa,h=10000,W=18000,b=64,eta=.85):
    v=V*KT;q=.5*rho(h)*v*v;D=q*fa+W*W/(q*pi*b*b*e);return D*v/550/eta,W/D
print("shaft hp needed & L/D at 250:",[(fa,"%.0f L/D %.1f"%need(250,fa)) for fa in(13,15,17,19,21)])
print("at 180:",[(fa,"%.0f L/D %.1f"%need(180,fa)) for fa in(13,15,17,19,21)])
print("--- range: solve empty weight")
def oew(nm,pax,fa,V,sfc,paxlb=210,crew=400,alt=0,extra=0):
    W=19000;w=W-0.012*W  # taxi+climb
    d=0
    while d<nm+alt:
        hp,_=need(V,fa,W=w);step=5;w-=hp*sfc*step/V;d+=step
    hp,_=need(150,fa,W=w,h=5000);w-=hp*(sfc+.05)*.75
    fuel=19000-w
    return fuel,19000-fuel-pax*paxlb-crew-extra
for nm,pax in((350,19),(980,10),(1050,6)):
  for V in(180,200,250):
    for fa in(15,18):
      for alt in(0,100):
        fl,o=oew(nm,pax,fa,V,.58,alt=alt);print(nm,pax,V,fa,alt,"fuel %.0f empty %.0f %.1f%%"%(fl,o,o/190))
print("8000 payload,1 pilot 200, 100nm+res:",[ (V,"%.0f %.0f"%oew(100,0,17,V,.58,crew=200,extra=8000)) for V in(180,250)])
print("cargo at 350nm for empty frac:",{ef:round(19000*(1-ef)-400-oew(350,0,17,200,.58,crew=0)[0]) for ef in(.60,.63,.66,.70)})
print("19pax range for empty 58%:")
for ef in(.62,.70):
    lo,hi=0,3500
    for _ in range(40):
        m=(lo+hi)/2
        if oew(m,6,17,190,.58)[1]>ef*19000: lo=m
        else: hi=m
    print("SIX",ef,m)
for ef in(.58,.62,.65,.68,.70):
    lo,hi=0,2500
    for _ in range(40):
        m=(lo+hi)/2
        if oew(m,19,17,200,.58)[1]>ef*19000: lo=m
        else: hi=m
    lo2,hi2=0,3500
    for _ in range(40):
        m2=(lo2+hi2)/2
        if oew(m2,10,17,200,.58)[1]>ef*19000: lo2=m2
        else: hi2=m2
    lo3,hi3=0,2500
    for _ in range(40):
        m3=(lo3+hi3)/2
        if oew(m3,19,17,250,.58)[1]>ef*19000: lo3=m3
        else: hi3=m3
    print(ef,"19pax@200 %.0f  @250 %.0f 10pax@200 %.0f"%(m,m3,m2))
print("2400nm zero payload, best speed 160, f15 empty:",oew(2400,0,15,160,.58,crew=200))
print("--- water: static draft")
WT=19000
def draft(w,trim=0,dr=25,gamma=64):
    # stations along hull from stern(0) to nose(912px); keel heights px above keel ref
    s=w/160
    xs=[0,40,362,362.01,600,711,789,850,912]; # from stern bottom x=400 approx => 0 = x400-ish shifted
    ks=[58,54,16,0,0,6,30,60,98]
    bw=[.9,.97,1,1,.98,.85,.62,.36,.02]
    def itp(x,a):
        for i in range(len(xs)-1):
            if xs[i]<=x<=xs[i+1]: return a[i]+(a[i+1]-a[i])*(x-xs[i])/(xs[i+1]-xs[i])
    def vol(d):
        v=0;n=300;dx=912/n
        for i in range(n):
            x=(i+.5)*dx;k=itp(x,ks)*s;B=itp(x,bw)*w;t=d-k+math.tan(math.radians(trim))*(362-x)*s
            if t<=0: continue
            c=B/2*math.tan(math.radians(dr))
            A= t*t/math.tan(math.radians(dr)) if t<c else B*(t-c/2)
            v+=A*dx*s
        return v
    lo,hi=0,8
    for _ in range(50):
        m=(lo+hi)/2
        if vol(m)*gamma<WT: lo=m
        else: hi=m
    return m
for w in(6.0,6.5,7.0):
    s=w/160
    for tr in(0,2):
        d=draft(w,tr);sternwater=d+math.tan(math.radians(tr))*362*s
        print(w,tr,"draft %.2f stern edge above water %.2f; prop tip %.2f boom %.2f door sill %.2f ; floor(1.6) %.2f"%(d,58*s-sternwater,158*s-d,181*s-d,115*s-d,1.6-d))
print("beam loading C_D0",{w:round(19000/(64*w**3),2) for w in(6,6.5,7)}, "NACA 3.87; Albatross 37500/(64*7.92^3)=",37500/64/7.92**3)
print("--- thrust at 40 kt, momentum*0.80")
def T(shp,D,V=40,k=.80,n=2):
    A=pi*D*D/4;v=V*KT;P=shp*550*k;lo,hi=0,20000
    for _ in range(60):
        t=(lo+hi)/2;vi=(-v+math.sqrt(v*v+2*t/(.0023769*A)))/2
        if t*(v+vi)>P: hi=t
        else: lo=t
    return n*t
for s in(850,1050,1200,1279): print(s,["D%.1f %.0f"%(D,T(s,D)) for D in(8.0,8.75,9.5)], "one eng %.0f"%T(s,8.75,n=1))
print("hump R: .20W %.0f .25W %.0f W/2.9 %.0f"%(3800,4750,19000/2.9))
for WS in(34,40,47): print("Vs WS",WS,[ "%.0f"%(math.sqrt(2*WS/(.0023769*c))/KT) for c in(2.0,2.4,2.8)])
print("fire:",750*8.345,12*240+750*8.345, "power loading",19000/2558,19000/2100)
print("impact ratio (70/60)^2",(70/60)**2)
