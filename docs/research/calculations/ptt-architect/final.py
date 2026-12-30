# Saved from an AI research session, 2026-12-29 15:35 CST. Not reviewed.
import io,contextlib,sys,math
sys.path.insert(0,'./ptt-architect')
with contextlib.redirect_stdout(io.StringIO()): from checks import *
def cargo(k,t,R,pen=0,dr=1.,tank=None,alt=100,W=MTOW,fckw=None):
    best=None
    for h in (range(30,620,20) if k=='C4' else [0]):
        c=solve(lambda p:(rng(k,t,p,pen,dr,h2=h or 210,tank=tank,alt=alt,W=W,fckw=fckw) or 0)-R,0,4000)
        if c is not None and(best is None or c>best[0]): best=(round(c),h)
    return best
print('max cargo kg at 8,618 (C4: kg H2)')
for k in('C1','C2','C3','C4','C5'):
    for t in(1,0): print(k,'today' if t else 'good',[cargo(k,t,R) for R in(50,120,300,695)],'pen+drag',[cargo(k,t,R,431,1.12) for R in(50,120,300,695)])
print('C4 without exotic: good airframe with .26 vessel',[cargo('C4',0,R,tank=.26) for R in(120,300,524,695)],' .55 vessel',[cargo('C4',0,R,tank=.55) for R in(300,524,695)])
print('C5 good', 'vessel .35',cargo('C5',0,695,tank=.35),'FC .75',cargo('C5',0,300,fckw=.75,tank=.26))
print('min takeoff weight, 1000 kg:')
for k in('C1','C2','C4','C5'):
    o=[]
    for t in(1,0):
        for R in(300,695):
            lo,hi=5000,20000
            for _ in range(12):
                m=(lo+hi)/2; c=cargo(k,t,R,W=m) if k!='C4' else max([x for x in[(solve(lambda p:(rng(k,t,p,h2=h,W=m) or 0)-R,0,4000),h) for h in range(100,600,40)] if x[0] is not None],default=None)
                lo,hi=(lo,m) if c and c[0]>=1000 else (m,hi)
            o.append(round(hi) if hi<19999 else None)
    print(k,o)
# hydrogen burned per 300/695 trip
for t in(0,):
    c=C(sh=GOOD,kt=130,f=.82,dA=.25,hf=.95); d=C(sh=GOOD,kt=130,mode='fc',dA=.25)
    for R in(300,695): print('trip H2 kg',R,'turbine %.0f'%need(c,MTOW,R,'h','k')[0],'fuel cell %.0f'%need(d,MTOW,R,'h','h')[0],'with reserves turb %.0f fc %.0f'%(sum(need(c,MTOW,R,'h','h')),sum(need(d,MTOW,R,'h','h'))))
# gas pod
def gas(t,R,pen=0,h=90):
    vf=.054 if t else .10; oe=(A_T if t else A_G)+pen+turb(442 if t else 580)+70+150+h/vf-h
    c=C(sh=TODAY if t else GOOD,kt=130,f=1. if t else .82,dA=.23*(h/20/5.25)**(2/3))
    tr,rs=need(c,MTOW,R,'h','k',alt=50); return round(MTOW-oe-CREW-h-rs),round(tr/.95)
def gasbest(t,R):
    h=90
    for _ in range(20): h=gas(t,R,0,h)[1]
    return gas(t,R,0,h),h
print('GAS cargo, H2 (50 nm alternate):',[(t,R,gasbest(t,R)) for t in(1,0) for R in(60,120)])
# all turbine-H2 with .55
print('allH2 turbine vs FC, 1000kg range, tank .45/.55')
for v in(.35,.45,.55):
    c=C(sh=GOOD,kt=130,f=.82,hf=.95); av=300.
    for _ in range(80): av=(MTOW-A_G-turb(580)-CREW-1000-fit(av))*v
    c.dA=pod(av); print(v,round(solve(lambda r:.95*av-sum(need(c,MTOW,r,'h','h')))),'H2 %.0f'%av,'| FC1.0',s_ if False else round(rng('C5',0,1000,tank=v) or 0))
# weight table
def tab(k,t):
    a=A_T if t else A_G; e=442 if t else 580; r={'airframe':a,'engines or motors':0,'propellers and engine systems':0,'electric links, generator, fuel cell':0,'battery':0,'pod shell, tank, fittings':0,'kerosene':0,'hydrogen':0}
    if k in('C1','C2','C4'): r['engines or motors']=e; r['propellers and engine systems']=435
    if k=='C2': r['engines or motors']+=88 if t else 60; r['electric links, generator, fuel cell']=165 if t else 150; r['battery']=315 if t else 160
    if k in('C3','C5'): r['engines or motors']=412 if t else 280; r['propellers and engine systems']=250; 
    if k=='C3':
        r['electric links, generator, fuel cell']=(210 if t else 140)+250; r['pod shell, tank, fittings']=60
        R=rng(k,t,1000); sh=TODAY if t else GOOD; ep=shaft(MTOW,130,sh,.10); r['kerosene']=((.1*R+100)/120*ep+.75*shaft(MTOW,110,sh,.1))/.90*(.40 if t else .36)
        r['battery']=MTOW-1200-sum(r.values())
    if k=='C4':
        r['propellers and engine systems']+=70; h=210; v=.26 if t else .45; r['pod shell, tank, fittings']=fit(h)+h/v-h; r['hydrogen']=h
    if k=='C5':
        r['electric links, generator, fuel cell']=140+700+110; r['battery']=350; h=442; r['pod shell, tank, fittings']=fit(h)+361; r['hydrogen']=h
    if k in('C1','C2','C4'): r['kerosene']=MTOW-1200-sum(r.values())
    r['crew']=200; r['cargo']=1000; r['TOTAL']=sum(r.values()); return r
T=[('C1',1),('C1',0),('C2',1),('C2',0),('C3',1),('C3',0),('C4',1),('C4',0),('C5',0)]
D=[tab(*x) for x in T]; print(T)
for k in D[0]: print('| %s | '%k+' | '.join(f'{round(d[k]):,}' for d in D)+' |')
# balance with pod dry mass separate
CA=(1000,.20,1.6)
bal('C4 good',6299-467,[('empty pod',[(467,-.05,4.1)]),('no cargo, full',[(467,-.05,4.1),(210,-.05,4.1),(1109,.15,3.1)]),('all',[(467,-.05,4.1),(210,-.05,4.1),(1109,.15,3.1),CA]),('landing',[(477,-.05,4.1),(287,.15,3.1),CA])],ch['good'])
bal('C5',6378+200-0,[('empty',[(598,-.05,4.2)]),('full',[(1040,-.05,4.2)]),('full+cargo',[(1040,-.05,4.2),CA]),('landing',[(720,-.05,4.2),CA])],ch['good'])
