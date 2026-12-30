# Saved from an AI research session, 2026-12-29 15:35 CST. Not reviewed.
import math,sys
sys.path.insert(0,'./ptt-architect')
from concepts import *
def pod(h): return .23*(h/210)**(2/3)
def fit(h): return 90+60+60*(h/210)**.5     # fittings, points+crash mounts, shell
# ---- sensitivities
def rng(kind,t,cargo,pen=0,dr=1.,tank=None,fckw=None,wh=None,W=MTOW,alt=100,gas=False,h2=210,kt=None):
    sh=TODAY if t else GOOD; sh=(sh[0]*dr,sh[1]*dr); f=1. if t else .82
    af=(A_T if t else A_G)+pen; eng=442 if t else 580; kt=kt or 130
    if kind=='C1':
        oe=af+turb(eng); c=C(sh=sh,kt=kt,f=f)
        return solve(lambda r:W-oe-CREW-cargo-sum(need(c,W,r,alt=alt)))
    if kind=='C2':
        oe=af+turb(eng)+(568 if t else 370); c=C(sh=sh,kt=kt,f=f,rest=True)
        return solve(lambda r:W-oe-CREW-cargo-sum(need(c,W,r,alt=alt)))
    if kind=='C3':
        oe=af+((412+210) if t else (280+140))+250; wh=wh or(176 if t else 300)
        ep=shaft(W,kt,sh,.10)
        def sp(r):
            ker=((.1*r+alt)/(kt-10)*ep+.75*shaft(W,110,sh,.1))/.90*(.40 if t else .36)
            return (W-oe-CREW-cargo-310-ker)*.93*wh/1000*.72-34-r*ep/(kt-10)/.92
        return solve(sp)
    if kind=='C4':
        vf=tank or(.26 if t else .45); oe=af+turb(eng)+70+fit(h2)+h2/vf-h2
        c=C(sh=sh,kt=kt,f=f,dA=pod(h2),hf=1. if t else .95)
        kav=W-oe-CREW-cargo-h2
        rh=solve(lambda r:.95*h2-need(c,W,r,'h','k',alt=alt)[0])
        rk=solve(lambda r:kav-need(c,W,r,'h','k',alt=alt)[1])
        return None if rk is None or rh is None else min(rh,rk)
    if kind=='C5':
        vf=tank or(.26 if t else .55); fk=fckw or(.6 if t else 1.)
        dry=af+((412+140) if t else (280+140))+250+700/fk+(700 if t else 350)+110
        av=200.
        for _ in range(60): av=(W-dry-CREW-cargo-fit(max(av,1)))*vf; 
        if av<=5: return None
        c=C(sh=sh,kt=kt,mode='fc',dA=pod(av))
        return solve(lambda r:.95*av-sum(need(c,W,r,'h','h',alt=alt)))
s=lambda x:'none' if x is None else '%d'%x
print('range nm: concept, today 500/1000, good 500/1000 | good 1000 +5pt empty, +12%% drag, both | 7,938 kg start')
for k in('C1','C2','C3','C4','C5'):
    print(k,[s(rng(k,1,p)) for p in(500,1000)],[s(rng(k,0,p)) for p in(500,1000)],'|',s(rng(k,0,1000,431)),s(rng(k,0,1000,0,1.12)),s(rng(k,0,1000,431,1.12)),'|',s(rng(k,0,1000,W=7938)),s(rng(k,1,1000,431)))
print('C3 50nm alt:',[s(rng('C3',t,p,alt=50)) for t in(1,0) for p in(500,1000)],'no wheels -300kg good',[s(rng('C3',0,p,-300,alt=50)) for p in(500,1000)])
for R in(50,120,300):
    print('C3 pack needed for',R,'nm 1000kg alt50:', [round(solve(lambda w:R-(rng('C3',0,1000,pn,wh=w,alt=50) or 0),50,4000)) for pn in(0,431)])
print('C4 cargo at 120,300 with min pods:')
def cargo4(t,R,pen=0,vf=None):
    best=None
    for h in range(40,420,5):
        c=solve(lambda p:(rng('C4',t,p,pen,h2=h,tank=vf) or 0)-R,0,3000)
        if c is not None and (best is None or c>best[0]): best=(c,h)
    return best
for t in(1,0): print('today' if t else 'good',[(R,cargo4(t,R)) for R in(120,300)],'pen',[(R,cargo4(t,R,431)) for R in(120,300)])
print('C5 tank fraction needed 695nm,1000kg: FC1.0,1.5 and +5pt:',[round(solve(lambda v:695-(rng('C5',0,1000,pn,tank=v,fckw=k) or 0),.12,.95),2) for pn in(0,431) for k in(1.0,1.5)])
print('C5 no tank breakthrough (.26 vessel) good else', s(rng('C5',0,1000,tank=.26)), 'tank .45',s(rng('C5',0,1000,tank=.45)),'FC .6 with .55 tank',s(rng('C5',0,1000,fckw=.6)), 'FC1.5',s(rng('C5',0,1000,fckw=1.5)))
print('takeoff weight for 1000 kg at 300 / 695:')
for k in('C1','C2','C4','C5'):
    o=[]
    for t in(1,0):
        for R in(300,695):
            w=solve(lambda w:R-(rng(k,t,1000,W=w,h2=(210 if R==300 else 420)) or 0),5500,30000)
            o.append(round(w))
    print(k,o)
# ---- climb after one failure, sea level warm
def oei(w,cd0,k,kw_eta=.75,grad=.02):
    v=1.2*math.sqrt(2*w*G/(1.17*S*2.0)); q=.5*1.17*v*v; cl=w*G/(q*S)
    d=q*S*(cd0+.037+k*cl*cl); return (d+grad*w*G)*v/kw_eta/1000, d*v/kw_eta/1000, v/KT
for n,sh in(('today',TODAY),('good',GOOD)): print('one-failure shaft kW for 2%% / level / kt',n,[round(x) for x in oei(MTOW,*sh)])
# ---- thrust
def thrust(kw,D,V,n=2,fom=.75,rho=1.17):
    A=n*math.pi*D*D/4; lo,hi=0,100
    for _ in range(60):
        vi=(lo+hi)/2; T=2*rho*A*(V+vi)*vi
        if T*(V+vi)<fom*kw*1000: lo=vi
        else: hi=vi
    return T
def run(w,kw,D,hump=3.5):
    vlo=1.1*math.sqrt(2*w*G/(1.17*S*2.0)); v=x=t=0; mn=9e9
    while v<vlo:
        rw=(math.sin(math.pi/2*v/15)**2/hump) if v<15 else max(.16,1/hump-(v-15)*.012)
        R=rw*w*G*(1-(v/vlo)**2)+.5*1.17*v*v*S*.075
        a=(thrust(kw,D,v)-R)/w; mn=min(mn,a)
        if a<.05: return None
        v+=a*.05; x+=v*.05; t+=.05
    return round(x),round(t),round(vlo/KT)
print('thrust check 1566 kW 2.6 m,3.3 m at 15 m/s kN',round(thrust(1566,2.6,15)/1e3,1),round(thrust(1566,3.3,15)/1e3,1))
for n,kw in(('C1,C4',1566),('C2',1866),('C3,C5',1400),('C2 small engines',1119+300)):
    T=thrust(kw,3.3,15)/1e3
    print(n,kw,'T15 %.1f kN'%T,'margin over W/4 %.0f%% W/3.5 %.0f%% W/2.9 %.0f%%'%tuple(100*(T/(MTOW*G/h/1e3)-1) for h in(4,3.5,2.9)),'run m,s,kt',[run(MTOW,kw,3.3,h) for h in(4,3.5,2.9)])
# ---- balance. x metres aft of the 28% chord point, z metres above keel
ch={'today':61/22.9,'good':61/27.06}
zO=2.15
def cg(items):
    m=sum(i[0] for i in items); return m,sum(i[0]*i[1] for i in items)/m,sum(i[0]*i[2] for i in items)/m
H=(('cargo',.20,1.6),)
def bal(name,op,parts,c):
    base=(op,0,zO)
    print(name)
    for lab,sel in parts:
        m,x,z=cg([base]+sel); BM=.55*9.5*2.75**3/12/(m/1025); GM=.45+BM-z
        print('  %-26s %5.0f kg  CG %4.1f%% chord  KG %.2f m  GM %.2f m  heel moment at 8deg %.1f kNm'%(lab,m,28+100*x/c,z,GM,-m*G*GM*math.sin(math.radians(8))/1000))
g=ch['good']
CA=(1000,.20,1.6)
bal('C1',5763,[('empty',[]),('cargo, fuel full',[CA,(1855,.15,3.1)]),('cargo, reserve only',[CA,(260,.15,3.1)]),('no cargo, full fuel',[(1855,.15,3.1)])],g)
bal('C2',6183,[('empty',[]),('cargo, fuel full',[CA,(1435,.15,3.1)]),('cargo, reserve',[CA,(260,.15,3.1)])],g)
P=(310,-.05,4.0); 
bal('C3',5418,[('empty, no packs',[]),('nacelle packs only',[(800,-.6,3.3)]),('packs+pod+cargo',[(800,-.6,3.3),(819,.45,1.4),(310,-.05,4.0),(273,-.05,4.0),CA]),('packs+pod, no cargo',[(800,-.6,3.3),(819,.45,1.4),(583,-.05,4.0)]),('hold packs out, cargo in',[(800,-.6,3.3),(583,-.05,4.0),CA])],g)
vt=210/.45-210+210
bal('C4 good (pod in empty)',6299,[('empty pod',[]),('H2+kero+cargo',[(210,-.05,4.1),(900,.15,3.1),CA]),('landing: reserve+cargo',[(10,-.05,4.1),(287,.15,3.1),CA])],g)
# pod effect on heel
print('C4 today pod raises KG by',round(1018*(4.1-2.15)/8618,2),'m')
# C5 numbers
af=A_G; dry=af+420+250+700+350+110
av=200.
for _ in range(60): av=(MTOW-dry-1200-fit(av))*.55
print('C5 dry',round(dry),'fit',round(fit(av)),'H2 %.0f vessel %.0f vol %.1f m3 podA %.2f'%(av,av/.55-av,av/40,pod(av)),'sum',round(dry+fit(av)+av/.55+1200))
bal('C5',dry+200+fit(av)+av/.55-av,[('empty tank',[]),('full+cargo',[(av,-.05,4.2),CA]),('landing+cargo',[(av*.25,-.05,4.2),CA]),('full, no cargo',[(av,-.05,4.2)])],g)
P5=shaft(MTOW,130,GOOD,pod(av)); el=P5/.93
print('C5 cruise shaft %.0f elec %.0f heat %.0f H2 kg/h %.1f water kg/h %.0f'%(P5,el,el/.47-el,el/.47/33.33,el/.47/33.33*8.94),'takeoff heat',round(700/.45-700),'kW, 2 min water kg',round((700/.45-700)/30/.67))
print('C2 rest-mode one engine kW at 130:',round(shaft(MTOW,130,TODAY)*1.03),'limit',.95*PR)
for t,h,v in((1,210,.26),(0,210,.45)): print('C4 pod full mass',round(h/v+fit(h)),'complete fraction %.2f'%(h/(h/v+fit(h))),'18g load kN',round((h/v+fit(h))*18*G/1000))
print('C5 complete fraction %.2f'%(av/(av/.55+fit(av))))
