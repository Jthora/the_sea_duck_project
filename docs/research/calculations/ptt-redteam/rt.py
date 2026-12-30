# Saved from an AI research session, 2026-12-29 15:41 CST. Not reviewed.
# independent red-team model. SI. No architect code used.
import math
g=9.80665; R0=287.05
def rho(h): return 1.225*(1-2.25577e-5*h)**4.2559
def polar(W,S,b,CD0,e,Vkt,h):
    V=Vkt*.51444;q=.5*rho(h)*V*V;CL=W*g/(q*S);k=1/(math.pi*b*b/S*e);CD=CD0+k*CL*CL
    return CL/CD,CL
def thrust(P,D,n,V,eta=.85,r=1.225):
    # shaft W total -> thrust, momentum theory with profile factor eta
    A=n*math.pi*D*D/4;lo,hi=0,2e5
    for _ in range(80):
        T=(lo+hi)/2;v=(-V+math.sqrt(V*V+2*T/(r*A)))/2
        if T*(V+v)>P*eta: hi=T
        else: lo=T
    return T
if __name__=="__main__":
    print("L/D (own drag build-up), 8618 kg, S61, b22.9, e.75, 2440 m")
    for c in(.028,.032,.036,.040):
        print(c,round(c*61,2),"m2",[ (v,round(polar(8618,61,22.9,c,.75,v,2440)[0],1)) for v in(110,130,140,160)])
    print("27 m wing, S 61, e .75")
    for c in(.026,.030,.034): print(c,[ (v,round(polar(8618,61,27,c,.75,v,2440)[0],1)) for v in(110,130,160)])
    for P in(1400e3,1566e3,1866e3,2098e3):
        T=thrust(P,3.3,2,15)
        print(P/1e3,"kW T@15",round(T/1e3,1),"margins /4 /3.5 /2.9",[round(T/(8618*g/k)-1,2) for k in(4,3.5,2.9)])
