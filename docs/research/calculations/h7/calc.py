# Saved from an AI research session, 2026-12-29 14:56 CST. Not reviewed.
LHV=33.3;HHV=39.4
print("kWh/kg Enapter", 4.8/0.0899, "42/2.4kg/kW",42/2.4, "kg/h",500*.0899/1000)
for tot in (58,):
  for e in (10,45,200):
    h=e/tot; print(e,"kWh: H2 %.2f kg/d"%h,"O2 %.1f"%(h*7.94),"water %.1f L"%(h*8.94),[round(m/h) for m in (10,50,400)], "kW over 6h",round(e/6,1))
# round trip
for ely,comp,fc in ((55,3,.5),(60,4,.45),(53.4,2,.55)):
  print("RT",ely,comp,fc, fc*LHV/(ely+comp))
print("battery .95*.97*.95", .95*.95*.95)
for e in (10,45,200): print(e,"batt out",e*.87,"H2 out",e/58*LHV*.5)
# in-flight electrolysis loss: 1 kWh shaft
print("gen.95*rect.97*ely(33.3/55)*fc.5*motor .93", .95*33.3/55*.5*.93, "burn in turbine .24-.30", .95*33.3/55*.25)
# boost
P=300
for t in (30,60,120,300):
  E=P*t/3600; print("boost",t,"s kWh",round(E,1),"batt@2kW/kg&100Wh/kg usable",max(P/2, E/.1),"supercap 3Wh/kg",E/.003, "H2 kg",E/(LHV*.5),"O2",E/(LHV*.5)*7.94)
print("300kW FC air .38 kW/kg",300/.38)
# windmill
m=7580;g=9.81
for h in (1000,3000): 
  pe=m*g*h/3.6e6; print("PE",h,pe, "10-20%",pe*.1,pe*.2, "+ pro: 50%",pe*.5)
# water current
rho=1025
for kt in (1,2,3,4):
  v=kt*.5144; p=.5*rho*v**3*.35; print(kt,"kt W/m2 @.35",round(p), "kWh/day 1 m2",round(p*24/1000,1), "3m2",round(p*3*24/1000,1),"drag N/m2 CT.9",.5*rho*v*v*.9)
# fuel equivalents
jet=7580*.21; shaft=jet*2.20462/ .58*.7457; print("jet kg",jet,"shaft kWh",shaft,"turb eff",3600/(0.58*.4536/.7457*43000)); print("H2 for same shaft @ .5*.93",shaft/(LHV*.5*.93)); print("H2 in turbine same eff",jet*43/120)
# base
for kg,label,liq in ((400,'gas350',0),(400,'LH2',12),(50,'gas350',0),(300,'gas',0)):
  spec=55+(3 if not liq else 0)+liq+2; loss=1.0 if not liq else 1.15
  d=kg/7*loss; e=d*spec; 
  for y in (4.0,):
    kwp=e/y/.9
    print(label,kg,"kg/d",round(d,1),"kWh/d",round(e),"kWp",round(kwp),"m2@210W",round(kwp*1000/210),"ha land ground 2.2x",round(kwp*1000/210*2.2/1e4,2),"ely kW@6h",round(d*55/6),"water L/d",round(d*8.94), "O2 kg/d",round(d*7.94), "raw feed 30L/kg",round(d*30))
# rafts
for A in (30,60,200,1000,5000): print("A",A,"kWh/d @210W,4h*.85",A*.21*4*.85, "kg/d",A*.21*4*.85/58,"kg/wk",A*.21*4*.85/58*7)
# weights: onboard kit
for e in (10,45,200): kw=e/6; print(e,"ely kW",kw,"kg@17.5",kw*17.5)
# hull leak: volume with 1% H2 (25% LFL)
for c in (0.045,0.18,.78*1): 
  n=c/0.0838; print(c,"kg makes flammable 4% volume m3",n/.04, "1% ",n/.01)
print("Vent for 0.045 kg/h full loss to stay <1%: m3/h",.045/.0838/.01,"3.4kg/h",3.4/.0838/.01)
print("energy 10kg TNT-eq LHV MJ",10*120, "tank kg 10@6.7%",10/.0761, "400@7.6%",400/.0761,"5.4%",400/.054)
print("MH 250kg/30t",250/30000)
print("GM liquefier: heat load", )
# LH2 GM: sensible 300->20 ~ 3.95 MJ/kg(incl latent .446) + OP .5
q=4.4; perday=100*86400/1e6/q; print("AL630 kg/d if all heat at 20K",perday,"kWh/kg",12.7*24/perday, "w LN2/2-stage avg 2x",12.7*24/perday/2)
print("O2 rate for medical 10kW d", 10/58*7.94*1000/1.33,"L/d")
print("solar in flight: 40kWp"); 
for kW in (6,12): print(kW,"kW of cruise", kW/ (7580*9.81*82/ (10*.82)/1000))
