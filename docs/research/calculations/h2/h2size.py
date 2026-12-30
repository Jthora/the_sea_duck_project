# Saved from an AI research session, 2026-12-29 14:50 CST. Not reviewed.
import sys, math; sys.dont_write_bytecode=True
sys.path.insert(0,'./tools/sizing')
import sea_duck_sizing as s
m=s.Mission(); typ=s.scenarios("turboprop")["Typical"]; LD=typ.lift_drag; LB=s.LB
print("LD",LD)
def ff(miles,n,sfc,ld):
    ground=miles*1.1+100; air=ground*160/150+.75*160
    k=325.9*.82/sfc*ld
    return 1-(1-.01*sfc/.58)**n*math.exp(-air/k)
def fc(eta): return 1/(eta*33.33)*1.644
PW=.18; TP=3.0
cases={ # shaft kW/kg installed, sfc, LD factor, GI, g/L
"kerosene":(TP,.58,1,None,800),
"H2 turbine, liquid 16%":(TP,.58*43/120,1,.16,40),
"H2 turbine, liquid 25%":(TP,.58*43/120,1,.25,40),
"H2 turbine, liquid 35%":(TP,.58*43/120,1,.35,45),
"FC today .47+motor, gas350 5.4%":(1/(1/.47+1/4),fc(.42),.93,.054,17.7),
"FC today .75+motor, gas350 5.4%":(1/(1/.75+1/4),fc(.42),.93,.054,17.7),
"FC likely 1.0+motor, gas 8%":(1/(1/1.0+1/4),fc(.43),.94,.08,20),
"FC likely 1.0+motor, liquid 25%":(1/(1/1.0+1/4),fc(.43),.94,.25,40),
"FC high 1.5+motor, liquid 35%":(1/(1/1.5+1/5),fc(.46),.96,.35,45),
"FC target 2.0+motor, liquid 50%":(1/(1/2.0+1/5),fc(.48),.96,.50,50),
}
for W in (7580,8618):
  print("\nW",W)
  for n,(k,sfc,lf,gi,gl) in cases.items():
    out=[]
    e=s.empty_fraction(W,typ)*W+PW*W*(1/k-1/TP)
    for miles,t in ((100,1),(200,1),(300,1),(500,1),(695,2)):
      f=ff(miles,t,sfc,LD*lf)*W
      tank=0 if gi is None else f*(1/gi-1)
      out.append(f"{W-e-f-tank-200:6.0f} (f{f:4.0f} t{tank:5.0f} {f*1000/gl/1000:4.1f}m3)")
    print(f"{n:36} sh{k:.2f} pt{PW*W/k:5.0f}", *out)
# kero energy per kWh
print("turboprop eff", 1/(.58/1.644*43/3.6))
print("sfc",fc(.42)/1.644,.58*43/120/1.644)
# solve MTOW for 1000 kg at 695
for n,(k,sfc,lf,gi,gl) in cases.items():
  r={}
  for miles,t in ((200,1),(300,1),(695,2)):
    r[miles]=None
    for W in range(2500,50000,20):
      f=ff(miles,t,sfc,LD*lf)*W; tot=f if gi is None else f/gi
      if W-(s.empty_fraction(W,typ)*W+PW*W*(1/k-1/TP))-tot-200>=1000: r[miles]=W;break
  print(n,r)
# solar
for kg in (30,60,100):
  for name,kwh in (("gas",69.6+3),("liquid",69.6+15)):
    print(kg,name,kg*kwh,"kWh/day; PV kW at 5 sun-h*0.8:",kg*kwh/4)
