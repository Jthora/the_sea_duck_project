# Saved from an AI research session, 2026-12-29 14:57 CST. Not reviewed.
LHV=33.3
for spec in (58,85):
  for e in (10,45,200): print(spec,e,round(e/spec,2),[round(m*spec/e) for m in (10,50,400)])
print("RT flying: 58, FC .5, motor both -> elec/elec", .5*33.3/58, "small-unit 85", .5*33.3/85)
bat=.86
for e in (10,45,200): print(e,"bat",round(e*bat,1),"h2@.29",round(e*.287,1))
# in flight: 100 kW shaft extracted
s=100; g=s*.93; r=g*.97; h=r*LHV/58*1; fc=h*.5; m=fc*.93
print("in flight 100 shaft ->elec",g,"->H2",h,"->fc",fc,"->shaft",m,"; burn in turbine @.24",h*.24)
# best perfect-ish: ely 80% LHV fc .6
print("optimistic", 100*.96*.98*.80*.62*.96)
# boost takeoff H2/O2
P=300
for t in (60,120): 
  E=P/.93*t/3600; h=E/(.5*LHV); print(t,"elec kWh",round(E,1),"H2",round(h,2),"O2",round(h*7.94,1))
# motor+inverter 300kW @3kW/kg est
# extra solar energy: E 7580kg boosted energy vs solar per day: 10 kWh boost
# relative weight 85 yrs
# raft area for 400kg/wk
d=400/7
for s,l in ((60,"gas"),(72*1.0,"LH2")): 
  e=d*s; print(l,"kWh/d",round(e),"kWp @4.0",round(e/4),"m2@210",round(e/4/.21),"ely kW 6h",round(d*55/6), "with battery/CF 24h",round(d*55/24))
print("tank kg for 400 @7.6% cyl", 400/.076,"@5.4% system",400/.054, "at 700 4.4%",400/.044)
print("O2 weekly", 400*7.94)
print("Jet: 1592kg /0.8 =",1592/.8)
print("Batteries only: shaft 4512 kWh/.9 =",4512/.9, "kWh; at 200 Wh/kg", 4512/.9/.2)
print("solar direct for battery flight per week kWh/day",4512/.9/.86/7)
# windmill 3000m at 15% : 9.3 kWh of mission shaft 4512
print(9.3/4512, 9.3/58)
# energy of extra weight: hydrogen kit 85kg+? fuel per kg carried ~ .21*...
print("kit 45kWh/d:",7.5*17.5,"kg ely")
