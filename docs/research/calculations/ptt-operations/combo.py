# Saved from an AI research session, 2026-12-29 15:15 CST. Not reviewed.
B=.260*.72*.9;K=.3528;H=.12774;e=4.966;room=2851;TO=54
def case(nm,alt,hold,cont,eff,v=160,mode="",tank=4,to=1,B=B,room=room):
    k=v/(v-10);trip=e*eff*nm*k+TO*to;res=e*eff*(nm*cont*k+alt*k+hold*v)
    f={"kero":(trip+res)*K,"lh2":(trip+res)*H*tank,"lh2+kr":trip*H*tank+res*K,"bat":(trip+res)/B,"bat+kr":trip/B+res*K+250}
    return {a:round(room-x) for a,x in f.items()},round(trip),round(res)
for n,a in {"Sal-SC shape .69":(524,50,.75,.1,.69),"Sal-SC .69 & 130kt(.62)":(524,50,.75,.1,.62/.89*0.89,130),"695 .69":(695,100,.75,.1,.69),"mid .69":(262,262,.75,.1,.69),"2stn .69":(175,175,.75,.1,.69),
"3stn .69":(131,131,.75,.1,.69),"50 VFR30 .6":(50,0,.5,0,.6,130),"50 VFR20 .6":(50,0,1/3,0,.6,130),"50 IFR alt50 .6":(50,50,.75,.1,.6,130),"100 VFR20 .6":(100,0,1/3,0,.6,130),"100 VFR30 .6":(100,0,.5,0,.6,130)}.items():print(n,case(*a))
print("no crew 50 VFR20 .6",case(50,0,1/3,0,.6,130,room=3051))
