# Saved from an AI research session, 2026-12-29 15:35 CST. Not reviewed.
#!/usr/bin/env python3
"""Screening model for five Sea Duck energy concepts. Standard library only."""
import math
G=9.81; NM=1852.; KT=.514444; MTOW=8618.; CREW=200.
KERO=11.94; H2=33.33            # kWh/kg lower heating value
RHO=.905; S=61.                 # 10,000 ft; wing area m2
QTR=.5*RHO*(160*KT)**2
CL0=MTOW*G/(QTR*S); K86=1/(math.pi*.8*8.6); K12=1/(math.pi*.8*12)
CDT=CL0/10.7                    # calculator L/D 10.7 taken at 160 kt
CD0_BASE=CDT-K86*CL0**2
CD0_FL=CD0_BASE-.085*CDT        # retracting floats
def drag(w,kt,sh,dA=0,rho=RHO):
    cd0,k=sh; q=.5*rho*(kt*KT)**2; cl=w*G/(q*S)
    return q*(cd0*S+dA)+q*S*k*cl*cl
TODAY=(CD0_FL,K86); GOOD=(CD0_FL,K12); OLD=(CD0_BASE,K86)
def ld(w,kt,sh,dA=0): return w*G/drag(w,kt,sh,dA)
def shaft(w,kt,sh,dA=0,eta=.82): return drag(w,kt,sh,dA)*kt*KT/eta/1000
# turbine: fuel flow = b*(.15*Pr+.85*P) per engine; passes .353 kg/kWh at 400 kW each
PR=626.; B=.353/(.15*PR/400+.85)
def kero_flow(P,n=2,f=1.): return n*f*B*(.15*PR+.85*P/n)
class C:
    def __init__(s,**k): s.__dict__.update(dict(dA=0,kt=145,mode='turb',f=1.,rest=False,to=.01,hf=1.),**k)
def flow(c,w,kt,fuel):
    P=shaft(w,kt,c.sh,c.dA)
    if c.mode=='fc': return P/.93/.47/H2
    a=kero_flow(P,2,c.f)
    if c.rest:
        P1=P*1.03
        if P1<=.95*PR: a=min(a,kero_flow(P1,1,c.f))
    return a if fuel=='k' else a*KERO/H2*c.hf
def fly(c,w,nm,fuel,hw=10,kt=None):
    kt=kt or c.kt; n=max(4,int(nm/60)); used=0
    for _ in range(n):
        d=flow(c,w,kt,fuel)*(nm/n)/(kt-hw); w-=d; used+=d
    return used,w
def need(c,w0,nm,trip='k',res='k',alt=100,cont=.1,hold=.75):
    t0=c.to*w0*(1. if trip=='k' else KERO/H2*c.hf)
    if c.mode=='fc': t0=90/.93/.47/H2
    u,w=fly(c,w0-t0,nm,trip); u+=t0
    r,w=fly(c,w,cont*nm+alt,res); r+=flow(c,w,110,res)*hold
    return u,r
def solve(f,lo=0,hi=4000):
    if f(lo)<0: return None
    for _ in range(24):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(m)>=0 else (lo,m)
    return lo
# ---- airframe groups, kg (anchored to calculator trend 5,567 kg with turboprops)
AIR=[('Wing',880),('Hull',1150),('Booms and tail',560),('Tip floats, retracting',150),('Landing gear',420),
     ('Ramp, doors, cargo floor',300),('Nacelles',200),('Controls and hydraulics',220),('Electrics and avionics',360),
     ('Furnishing, paint, marine gear',380),('Margin',100)]
A_T=sum(v for _,v in AIR); A_G=A_T-.03*MTOW+.01*MTOW
def turb(eng): return eng+190+125+90+30
def show(x): return ' none' if x is None else f'{x:5.0f}'
if __name__=='__main__':
    print('CD0 base %.4f floats %.4f'%(CD0_BASE,CD0_FL),'airframe today %.0f good %.0f'%(A_T,A_G))
    for n,sh in(('old',OLD),('today',TODAY),('good',GOOD)):
        print(n,'L/D',[round(ld(MTOW,k,sh),1) for k in(110,130,145,160)],'kW',[round(shaft(MTOW,k,sh)) for k in(110,130,145,160)])
    c=C(sh=OLD,kt=160); oe=5567; 
    print('CHECK old shape 160kt cargo 695nm:',MTOW-oe-CREW-sum(need(c,MTOW,695)),'(calculator 1,067; ours holds at 110 kt)')
    E=lambda t,x=0:(A_T if t else A_G)+x
    for pen in(0,.05*MTOW):
        print('\n===== empty penalty',round(pen))
        for t in(1,0):
            nm_='TODAY' if t else 'GOOD'
            sh=TODAY if t else GOOD; f=1. if t else .82
            # C1
            oe=E(t,pen)+turb(442 if t else 580)
            for kt in(130,145,160):
                c=C(sh=sh,kt=kt,f=f)
                print(nm_,'C1',kt,'OE%.0f'%oe,[show(solve(lambda r:MTOW-oe-CREW-p-sum(need(c,MTOW,r)))) for p in(500,1000,1500)],
                      'TOW for 1000kg @300,695:',[round(solve(lambda w:-(0 if w<4000 else 1)*(w*.0)+ (sum(need(c,w,R))+oe+CREW+1000-w),4000,20000)) for R in(300,695)],
                      'fuel300 %.0f %.0f'%need(c,MTOW,300))
            # C2
            ex=(176+180+315+25) if t else (120+120+160+20); oe=E(t,pen)+turb(442 if t else 580)+ex
            for kt in(120,130,145):
                c=C(sh=sh,kt=kt,f=f,rest=True); c0=C(sh=sh,kt=kt,f=f)
                print(nm_,'C2',kt,'OE%.0f'%oe,[show(solve(lambda r:MTOW-oe-CREW-p-sum(need(c,MTOW,r)))) for p in(500,1000)],'trip300 rest %.0f both %.0f'%(need(c,MTOW,300)[0],need(c0,MTOW,300)[0]))
            # C3
            wh=176 if t else 300; prop=(412+210+190+60) if t else (280+140+190+60)
            oe=E(t,pen)+prop
            for kt in(120,130):
              for p in(500,1000):
                e=shaft(MTOW,kt,sh)/(kt-10)/.92; 
                bat=MTOW-oe-CREW-p
                kwh=bat*.93*wh/1000
                hold=shaft(MTOW,110,sh)/.92*.5
                v=(kwh*.81-34-hold)/e/1.1
                # IFR: generator pod + kerosene, 100 and 50 nm alternates
                out=[]
                for alt in(100,50):
                    ep=shaft(MTOW,kt,sh,.10)
                    def spare(r):
                        ker=((.1*r+alt)/(kt-10)*ep+.75*shaft(MTOW,110,sh,.1))/.90*(.40 if t else .36)
                        b=bat-310-ker
                        return b*.93*wh/1000*.72-34-r*ep/(kt-10)/.92
                    r=solve(spare); 
                    if r is not None:
                        ker=((.1*r+alt)/(kt-10)*ep+.75*shaft(MTOW,110,sh,.1))/.90*(.40 if t else .36)
                        out.append('%.0f nm (ker %.0f bat %.0f)'%(r,ker,bat-310-ker))
                    else: out.append('none')
                print(nm_,'C3',kt,'OE%.0f'%oe,'cargo',p,'bat %.0f kWh %.0f'%(bat,kwh),'VFR',show(v),'IFR100/50',out)
            # C4 LH2 and gas pods
            for name,ld_h,frac,fit,dA in(('LH2',210,(.26 if t else .45),210,.23),('GAS',90,(.054 if t else .10),150,.30)):
                oe=E(t,pen)+turb(442 if t else 580)+70+fit+ld_h/frac-ld_h
                for kt in(130,145):
                    c=C(sh=sh,kt=kt,f=f,dA=dA,hf=1. if (t or name=='GAS') else .95)
                    us=.95*ld_h
                    row=[]
                    rh=solve(lambda r:us-need(c,MTOW,r,'h','k')[0])
                    for p in(500,1000):
                        kav=MTOW-oe-CREW-p-ld_h
                        if rh is None: row.append('h2<0'); continue
                        # all-hydrogen trip limited by kerosene for reserve; extra kerosene extends
                        r2=solve(lambda r:kav-need(c,MTOW,r,'h','k')[1])
                        if r2 is None: row.append('none(%.0f)'%kav); continue
                        if r2<rh: row.append('%.0f all-H2(res lim)'%r2); continue
                        def sp(r):
                            t_,rr=need(c,MTOW,r,'h','k'); short=max(0,t_-us)*H2/KERO/c.hf
                            return kav-rr-short
                        row.append('%.0f H2 / %.0f mixed, reserve %.0f'%(rh,solve(sp),need(c,MTOW,rh,'h','k')[1]))
                    print(nm_,'C4',name,kt,'OE%.0f'%oe,row)
            # C5 fuel cell, and turbine with the same tank
            for tag,vf,kwkg in(('asis',.26 if t else .45,.6 if t else 1.0),('named tank',.55,.6 if t else 1.0),('tank+FC1.5',.55,1.5)):
                fc=700/kwkg; prop=(412 if t else 280)+140+190+60+fc+350+(30+80)
                for kt in(130,145):
                    c=C(sh=sh,kt=kt,mode='fc',dA=.23); 
                    r=[]
                    for p in(500,1000):
                        av=(MTOW-E(t,pen)-prop-CREW-p-210)*vf
                        x=solve(lambda q:av*.95-sum(need(c,MTOW,q,'h','h'))) if av>0 else None
                        r.append((show(x),'H2 %.0f'%av))
                    print(nm_,'C5',tag,kt,'OE-dry%.0f'%(E(t,pen)+prop+210),r)
            c=C(sh=sh,kt=145,f=f,dA=.23,hf=.95)
            for vf in(.45,.55):
                r=[]
                for p in(500,1000):
                    av=(MTOW-E(t,pen)-turb(442 if t else 580)-CREW-p-210)*vf
                    r.append((show(solve(lambda q:av*.95-sum(need(c,MTOW,q,'h','h')))),'H2 %.0f'%av))
                print(nm_,'C5 turbine alternative, all H2',vf,r)
