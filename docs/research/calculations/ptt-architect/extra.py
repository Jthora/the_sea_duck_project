# Saved from an AI research session, 2026-12-29 15:36 CST. Not reviewed.
import io,contextlib,sys,math
sys.path.insert(0,'./ptt-architect')
with contextlib.redirect_stdout(io.StringIO()): from checks import *
import concepts as K
def tow(oe,c,R,p=1000):
    lo,hi=5000,20000
    for _ in range(30):
        m=(lo+hi)/2; lo,hi=(lo,m) if m-oe-CREW-p-sum(need(c,m,R))>=0 else (m,hi)
    return hi
for t in(1,0):
    sh=TODAY if t else GOOD; f=1. if t else .82; a=A_T if t else A_G; e=442 if t else 580
    for R in(300,695):
        o=[]
        for lab,x,rest in(('C1',0,False),('C2 new',568 if t else 370,True),('mech shaft',120,'m')):
            c=C(sh=sh,kt=130,f=f,rest=bool(rest)); oe=a+turb(e)+x
            if rest=='m':
                old=K.flow
                def fl(c,w,kt,fuel):
                    P=shaft(w,kt,c.sh,c.dA); aa=kero_flow(P,2,c.f); P1=P*1.03
                    return min(aa,kero_flow(P1,1,c.f)) if P1<=.95*PR else aa
                K.flow=fl
            w=tow(oe,c,R); o.append((lab,round(w),'trip fuel %.0f'%need(c,w,R)[0],'cargo@8618 %.0f'%(MTOW-oe-CREW-sum(need(c,MTOW,R)))))
            if rest=='m': K.flow=old
        print('today' if t else 'good',R,o)
c=C(sh=TODAY,kt=130)
for x in(0,70,175): 
    oe=A_T+turb(442)+x; print(x,'TOW 300,695',round(tow(oe,c,300)),round(tow(oe,c,695)),'range 1000',round(solve(lambda r:MTOW-oe-CREW-1000-sum(need(c,MTOW,r)))))
print('draft-free: nacelle clears by', .0895*22.9-.7,(.0895+.025)*22.9-.7,'heel deg',math.degrees(math.atan((.0895*22.9-.7)/3.55)),math.degrees(math.atan(((.0895+.025)*22.9-.7)/3.55)))
print('C4 pen only today 1000:',rng('C4',1,1000,431), 'C4 good 4pt',rng('C4',0,1000,431))
for a2 in(.05,.15,.25):
    b=.353/(a2*PR/400+1-a2); P=513*1.0
    print('partload',a2,'both',round(b*(a2*PR*2+(1-a2)*P)),'one mech',round(b*(a2*PR+(1-a2)*P*1.03)),'one elec',round(b*(a2*PR+(1-a2)*P*1.068)))
e=shaft(MTOW,130,GOOD,.10)/120/.92; print('hopper 50nm kWh',50*e+34, 'kWh/nm',e)
# C3 VFR-only, no pod
for t in(1,0):
    sh=TODAY if t else GOOD; oe=(A_T if t else A_G)+(622 if t else 420)+250; e=shaft(MTOW,130,sh)/120/.92; h=shaft(MTOW,110,sh)/.92*.5
    for wh in((176,) if t else(260,300,350)):
        print('C3 VFR',wh,[round(((MTOW-oe-CREW-p)*.93*wh/1000*.81-34-h)/e/1.1) for p in(500,1000)])
