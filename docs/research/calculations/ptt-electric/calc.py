# Saved from an AI research session, 2026-12-29 15:15 CST. Not reviewed.
from math import *
g=9.81;W=8618;kt=.5144
# --- drag polar calibrated to L/D 10.7 @160kt, 8249kg, S=61.3, AR8.6, 5000ft
S=61.3;rho=1.056;e=.78
def cdi(CL,AR,e=e):return CL*CL/(pi*AR*e)
q=.5*rho*(160*kt)**2;CL=8249*g/(q*S);CD0=CL/10.7-cdi(CL,8.6)
print("CL",CL,"CD0",CD0,"CDtot",CL/10.7)
CD=CL/10.7
CD0n=CD0-CD*(.085+.076)
for name,c0,AR in [("today",CD0,8.6),("shape AR12",CD0n,12),("shape AR14",CD0n,14)]:
  for v in (110,120,130,140,160):
    q=.5*rho*(v*kt)**2;cl=W*g/(q*S);print(name,v,round(cl,2),"L/D",round(cl/(c0+cdi(cl,AR)),1),end=" | ")
  print()
# ---- model
eta=.74
def kwhnm(LD):return W*g*1852/(LD*eta*3.6e6)
print("kWh/nm",[(l,round(kwhnm(l),2)) for l in (11,14,16)])
AF={"Trend 63%/11":(.632,11),"Rep2 stretch 50%/14":(.5,14),"Born-electric 50%/16":(.5,16),"Aggressive 46%/16":(.46,16)}
def bat(emp,pay,extra=0):return W*(1-emp)-200-pay-extra
def old(b,sp,LD):return (b*sp*.72/1000-60)/kwhnm(LD)-70
def new(b,sp,LD,resfrac=.10,resnm=None):
    # trip: .8*.9, extra 10 of the held 20 counted to reserve; climb 48 refunded 75% => 24 allowance; reserve 30min at 110kt=55nm at same kWh/nm
    E=b*sp/1000*.9
    return (E*(.8+resfrac)-24)/kwhnm(LD)-(55 if resnm is None else resnm)
for pay in (1000,500):
  print("PAY",pay)
  for n,(em,ld) in AF.items():
    b=bat(em,pay); print(f"{n:24} batt {b:.0f}",*[f"{sp}: old {max(0,old(b,sp,ld)):.0f} new {max(0,new(b,sp,ld)):.0f}" for sp in (176,260,350,450)],sep=" | ")
# correction walk
b=bat(.5,1000);sp=260;ld=14;k=kwhnm(ld)
print("walk",(b*sp*.72/1000-60)/k-70,(b*sp*.72/1000-24)/k-70,(b*sp*.72/1000-24)/k-55,(b*sp*.9*.9/1000-24)/k-55, new(b,sp,16) )
b=bat(.5,1000);print("then L/D16",new(b,sp,16),"then46%",new(bat(.46,1000),sp,16))
# reserve turbogen: 250kg + fuel 205nm IFR (report2 approach); fuel at .28*.93 *11.9kWh/kg *prop.82
def fuelres(LD,nm=205):return W*g*1852*nm/(LD*.82*.28*.93*43e6)
print("resfuel",[(l,round(fuelres(l))) for l in (11,14,16)])
def rng_tg(em,ld,pay,sp):
    b=bat(em,pay,250+fuelres(ld)); return b,(b*sp/1000*.72-24)/kwhnm(ld)
print("TURBOGEN reserve")
for pay in (1000,500):
  for n,(em,ld) in AF.items():
    print(pay,n,round(rng_tg(em,ld,pay,1)[0]),[(sp,round(rng_tg(em,ld,pay,sp)[1])) for sp in (176,260,350,450,700)])
print("NEEDED Wh/kg; 10% routing")
for d in (120,300,695):
  for pay in (1000,500):
    row=[]
    for n,(em,ld) in AF.items():
      k=kwhnm(ld);dd=d*1.0
      bv=bat(em,pay);bt=bat(em,pay,250+fuelres(ld))
      sv=((dd+55)*k+24)/(.9*.9*bv)*1000; st=(dd*k+24)/(.72*bt)*1000
      row.append(f"{n}: VFR {sv:.0f} TG {st:.0f}")
    print(d,pay,*row,sep=" | ")
# reserve pack options, 45min & 30 min at 110kt LD16, electrical kW
for ld in (14,16):
  P=W*g*110*kt/ld/.82/.9/1000;print("reserve elec kW",ld,P,"30min",P/2,"45",P*.75)
E30=W*g*110*kt/16/.82/.9/1000*.5
print("trip pack 260*.72",E30/(.26*.72),"low-cycle 315*.86",E30/(.315*.86),"CFx cell350*.7*.95",E30/(.35*.7*.95),"700*.95",E30/(.7*.95),"TG",250+E30/(.28*.93*11.94))
# breakeven of battery on 695
for ld in (10.7,16):
  carry=.2e-3*10.7/ld
  for sp in (176,260,350,450): 
    save=sp/1000*.72*.9/2.83/1.0
    print("breakeven nm",ld,sp,round(save/carry),end="; ")
print()
# hump disc area
def P(T,A,V,fm=.75):
  v=(-V+sqrt(V*V+2*T/(1.225*A)))/2;return T*(V+v)/fm/1000
T=W*g/2.9
for n,D in ((2,2.6),(6,2.0),(8,1.8),(10,1.6)):
  A=n*pi*D*D/4;print(n,D,round(A,1),"kW hump",round(P(T,A,10)), "span used",n*D)
print("T",T)
for CL in (1.8,2.5,3.5):
  v=sqrt(2*W*g/(1.225*S*CL));print("CL",CL,"kt",v/kt,"KE kWh",.5*W*v*v/3.6e6)
# parked wind
for A in (10.6,20.4):
  for cp in (.10,.25):
    for v in (10,15):print("wind",A,cp,v,"kt W",round(.5*1.225*A*(v*kt)**3*cp),"kWh/d",round(.5*1.225*A*(v*kt)**3*cp*24/1000*.85,1),end="; ")
print()
print("descent refund",W*g*1500/3.6e6, W*g*1500/3.6e6/.74)
# boost packs
for n,k in (("Velis",.41),("ACCEL",.89),("EcoPulse",1.0),("cell3.3*.6",2.0),("5C300",1.5)):print(n,round(300/.95/k))
print("SA88 W/kg",102*3.2/.0965, "10C at 3.45", 102*3.45/.0965)
