# Saved from an AI research session, 2026-12-29 15:16 CST. Not reviewed.
import sys,math;sys.dont_write_bytecode=True
sys.path.insert(0,"./tools/sizing")
import sea_duck_sizing as s
P=dict(s.PLACES);P.update({"Salinas":(-2.205,-80.989),"Manta":(-0.946,-80.679),"Quepos":(9.443,-84.130),"Cocos":(5.55,-87.05),"Genovesa":(0.31,-89.95),"Baltra":(-0.454,-90.266),"Puerto Villamil":(-0.96,-90.97),"Puerto Ayora":(-0.75,-90.31),"Wreck Bay":(-0.90,-89.61)})
def d(a,b):
    la1,lo1,la2,lo2=map(math.radians,(*P[a],*P[b]));h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*3440.065*math.asin(math.sqrt(h))
for a,b in [("Guayaquil","San Cristobal"),("Guayaquil","Floreana"),("Salinas","San Cristobal"),("Manta","San Cristobal"),("Quepos","Cocos"),("Cocos","San Cristobal"),("Cocos","Genovesa"),("Cocos","Baltra"),("San Cristobal","Baltra"),("San Cristobal","Floreana"),("San Cristobal","Puerto Ayora"),("Puerto Ayora","Puerto Villamil"),("Puerto Ayora","Floreana"),("Guayaquil","Salinas")]: print(a,b,round(d(a,b)))
D=s.scenarios("turboprop")["Typical"];print("LD",D.lift_drag)
M=s.Mission()
def sz(nm,n=1,**k):
    m=s.replace(M,**k)
    s.legs_=None
    ff=s.fuel_fraction(nm,n,m,D)
    fixed=m.cargo+m.people
    w=fixed
    while w*(1-s.empty_fraction(w,D)-ff)<fixed:
        w*=1.0005
        if w>50000:return None,ff,None
    return round(w),round(ff,3),round(w*ff)
print("base 695x2",sz(695,2))
print("order swap: Guay-SC 640?",sz(d("Guayaquil","San Cristobal"),1), "alt50",sz(d("Guayaquil","San Cristobal"),1,alternate=50))
print("Salinas-SC alt50",sz(d("Salinas","San Cristobal"),1,alternate=50))
print("Manta-SC alt50",sz(d("Manta","San Cristobal"),1,alternate=50))
print("mid station from Salinas, alt=half",sz(d("Salinas","San Cristobal")/2,1,alternate=d("Salinas","San Cristobal")/2))
print("two stations",sz(d("Salinas","San Cristobal")/3,1,alternate=d("Salinas","San Cristobal")/3))
print("three stations",sz(d("Salinas","San Cristobal")/4,1,alternate=d("Salinas","San Cristobal")/4))
print("Cocos (alt=return 290)",sz(d("Quepos","Cocos"),1,alternate=d("Quepos","Cocos")),"Cocos-SC alt50",sz(d("Cocos","San Cristobal"),1,alternate=50))
for c in(300,500,1000):
    print("crewed",c,sz(695,2,cargo=c),"uncrewed",sz(695,2,cargo=c,people=0))
print("uncrewed 500 hold .5 cont .05",sz(695,2,cargo=500,people=0,hold_hours=.5,contingency=.05))
print("--- air-distance components (nm in air)")
def comp(nm,alt,cont=.1,hold=.75,v=160,hw=10):
    k=v/(v-hw);t=nm*k;c=nm*cont*k;a=alt*k;h=hold*v
    return [round(x) for x in(t,c,a,h,t+c+a+h)]+[round(100*(c+a+h)/(t+c+a+h))]
for nm,alt,h in[(695,100,.75),(511,50,.75),(300,100,.75),(100,100,.75),(50,50,.75),(100,0,.5),(50,0,.5),(100,0,1/3),(50,0,1/3)]:print(nm,alt,h,comp(nm,alt,hold=h,cont=.1 if alt else 0))
E=8000*9.81*1852/(D.lift_drag*.82)/3.6e6;print("shaft kWh/nm @8t",E, "kW@160",E*160)
# fixed airframe
W=8249;emp=W*s.empty_fraction(W,D);print("empty",emp,"cargo+energy",W-emp-200)
B=.260*.72*.9;K=.58*.45359/.7457;H=.21*.45359/.7457
print("bat kWh/kg shaft",B,"kero kg/kWh",K,"H2 kg/kWh",H)
W=8618;emp=W*s.empty_fraction(W,D);room=W-emp-200;e=W*9.81*1852/(D.lift_drag*.82)/3.6e6;print("8618 empty",emp,"room",room,"kWh/nm",e)
TO=60*.9
def row(nm,alt,hold=.75,cont=.1,to=1):
    t,c,a,h,X,_=comp(nm,alt,cont,hold)
    trip=e*t+TO*to;res=e*(c+a+h)
    allk=(trip+res)*K
    h2=(trip+res)*H*4
    h2tripk=trip*H*4+res*K; 
    batt=(trip+res)/B
    battk=trip/B+res*K+250
    return dict(trip_kWh=round(trip),res_kWh=round(res),kero=round(allk),LH2sys25=round(h2),LH2trip_keroRes=round(h2tripk),H2kg=round(trip*H),battAll=round(batt),battTrip_keroRes=round(battk),payload=[round(room-x) for x in(allk,h2,h2tripk,batt,battk)])
print("payload order: kero, LH2 all, LH2 trip+kero reserve, batt all, batt trip+kero res+gen250")
for n,a in {"695 direct":(695,100,.75,.1,2),"589 Gye-SC alt50":(d("Guayaquil","San Cristobal"),50),"Salinas-SC alt50":(d("Salinas","San Cristobal"),50),"mid stn 1":(258,258),"2 stns":(172,172),"3 stns":(129,129),"300 alt100":(300,100),"100 IFR alt50":(100,50),"50 IFR alt50":(50,50),"100 VFR30":(100,0,.5,0),"50 VFR30":(50,0,.5,0),"100 VFR20":(100,0,1/3,0),"50 VFR20":(50,0,1/3,0)}.items(): print(n,row(*a))
print("---polar")
S=61;AR=8.6;osw=.8;rho=.95
def ld(v,W=7500,k=1,cal=[None]):
    q=.5*rho*(v*.5144)**2;CL=W*9.81/(q*S);return CL,(cal[0]+k*CL*CL/(math.pi*AR*osw))
q=.5*rho*(160*.5144)**2;CL=7500*9.81/(q*S);cd0=CL/D.lift_drag-CL*CL/(math.pi*AR*osw);ld.__defaults__[2][0]=cd0;print("cd0",cd0,"CL",CL)
for v in(160,150,140,130,120,110):
    CL,CD=ld(v);L=CL/CD
    for hb in(None,.2,.3,.45):
        k=1 if hb is None else (16*hb)**2/(1+(16*hb)**2)
        CL,CD=ld(v,k=k);L=CL/CD;hw=v/(v-10)/(160/150)
        print(v,hb,"L/D %.1f energy/ground nm vs 160: %.2f shaft kW %.0f"%(L,D.lift_drag/L*hw,7500*9.81*v*.5144/L/.82/1000),end=" | ")
    print()
print("sea level rho 1.22 ground effect");rho=1.22
for v in(160,130,120,110):
    for hb in(None,.2,.3,.45):
        k=1 if hb is None else (16*hb)**2/(1+(16*hb)**2);CL,CD=ld(v,k=k);print(v,hb,"%.1f"%(CL/CD),end=" | ")
    print()
print("climb kWh to1500m shaft",8249*9.81*1500/3.6e6/.82,"KE at 70kt",.5*8249*(70*.5144)**2/3.6e6)
print("=====sizes")
for n,a in {"base":(695,2,100),"Gye-SC":(589,1,50),"Sal-SC":(524,1,50),"1stn":(262,1,262),"2stn":(175,1,175),"3stn":(131,1,262)}.items(): print(n,sz(a[0],a[1],alternate=a[2]))
print("130kt base LD12.98",[ (lambda D2: (lambda ff: ff)(s.fuel_fraction(695,2,s.replace(M,cruise=130),D2)))(s.replace(D,lift_drag=12.98))])
D=s.replace(D,lift_drag=12.98)
print("130kt 695",sz(695,2,cruise=130),"Sal",sz(524,1,alternate=50,cruise=130))
