# Saved from an AI research session, 2026-12-29 15:38 CST. Not reviewed.
import io,contextlib,sys,math
sys.path.insert(0,'.')
sys.path.insert(0,'./ptt-architect')
with contextlib.redirect_stdout(io.StringIO()): from checks import *
v=80*KT; print('climb 400-1500ft min',(1100*.3048)/(.02*v)/60)
def trip(sh,kt,W=MTOW): return need(C(sh=sh,kt=kt),W,300)[0]
print('shape gain fuel/nm 130kt', 1-shaft(MTOW,130,GOOD)/shaft(MTOW,130,OLD),'160',1-shaft(MTOW,160,GOOD)/shaft(MTOW,160,OLD))
print('OE frac A today',(A_T+877)/MTOW,'good',(A_G+1015)/MTOW,'C good',(A_G+670)/MTOW)
W=8367;P=(300)*.82; print('sink fpm',(528-300)*.82*1000/(MTOW*G)*196.85)
print('level 110kt good',shaft(MTOW,110,GOOD),'with E pod',shaft(MTOW,110,GOOD,.38),'two strings',470*.93)
print('C4 today thrust adv 3.3 vs 2.6',thrust(1566,3.3,15)-thrust(1566,2.6,15),'boost2.6',thrust(1866,2.6,15)-thrust(1566,2.6,15))
for t in(1,0): print('D trip H2 300', need(C(sh=TODAY if t else GOOD,kt=130,f=1. if t else .82,dA=.23,hf=1. if t else .95),MTOW,300,'h','k')[0])
print('E water',P and 35.2*8.94)
print('E 26 vessel turb'); 
c=C(sh=GOOD,kt=130,f=.82,hf=.95); av=300.
for _ in range(80): av=(MTOW-A_G-turb(580)-CREW-1000-fit(av))*.26
c.dA=pod(av); print(round(solve(lambda r:.95*av-sum(need(c,MTOW,r,'h','h')))))
print('electric link fuel 696: see extra 517 vs 544',1-517/544)
print('GM moment base vs pod: D today', end=' '); 
