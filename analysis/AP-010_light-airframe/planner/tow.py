import sys; sys.dont_write_bytecode=True
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent.parent))
import members as M, numpy as np, math
K=M.K; T=K.T; G=9.80665
def pt(load,v,beam,hull):
    w3=1000*G*beam**3; o=[(T.tank_drag(t,load/w3,v/np.sqrt(G*beam))*w3*hull,t) for t in (3.,5.,7.,9.)]
    o=[x for x in o if np.isfinite(x[0])]; return min(o) if o else (np.nan,0)
for v in (10,11,12,13,14,16):
    r=[pt(7411*G,v,b,h) for b,h in ((2.5,1.15),(2.62,1.3225),(2.5*.8**(1/3),1.15),(2.5*.9**(1/3),1.15),(2.5*1.2**(1/3),1.15))]
    print(v,round(v/math.sqrt(10),2),[(round(float(x[0])/1000,1),x[1]) for x in r])
v=4.1*math.sqrt(10); print(v, [round(float(pt(7411*G,v,b,h)[0])/1000,1) for b,h in ((2.5,1.15),(2.62,1.3225),(2.5*1.2**(1/3),1.15))])
