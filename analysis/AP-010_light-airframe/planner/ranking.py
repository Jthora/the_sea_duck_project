import sys; sys.dont_write_bytecode=True
R=str(__import__('pathlib').Path(__file__).resolve().parent.parent/'skeptic')
sys.path.insert(0,R)
import recheck as r
cases={'PROVEN plan':(6200,2.6),'PROVEN heavy':(6850,2.6),'PROVEN light':(5550,2.6),'IMPROVED':(6197-.7*520,2.45),'RADICAL':(6197-.7*977,2.2)}
for n,(e,f) in cases.items():
    print(n,round(e),f,[round(r.cargo(e,f,x)) for x in (100,200,300,400,600)],'45min only',[round(r.cargo(e,f,x,spare=0,alt=0)) for x in (200,300,600)],end=' ')
    far=lambda kg:max([0]+[x for x in range(5,2000,5) if r.cargo(e,f,x)>=kg]); print('far 500/1000',far(500),far(1000), 'climb',round(r.climb(8618,f),2))
hot=1.225*288/303
for d in (2.69,3.0):
  for kw in (783,744):
    print('hot',d,kw,round(r.climb(8618,2.6,hot,d=d,kw=kw),2),'cool',round(r.climb(8618,2.6,d=d,kw=kw),2),end=' ')
    lo,hi=5000.,9500.
    for _ in range(30):
        m=(lo+hi)/2; lo,hi=(m,hi) if r.climb(m,2.6,hot,kw=kw,d=d)>2 else (lo,m)
    W=min(lo,8618); print('W',round(lo),'cargo 200/300',round(r.cargo(6200,2.6,200,W=W)),round(r.cargo(6200,2.6,300,W=W)))
# features at plan
e,f=6200,2.6
base=[r.cargo(e,f,x) for x in (200,300,600)]
for n,de,df in (('single body side door',-397,-.39),('twin boom side door',-120,-.2),('single body rear ramp',-276,-.19),('one boom m3',-75,-.09),('mil pallet',315,.44),('heated+ice',131,0),('builtin ramp',110,0),('water only',-420,0),('carbon off',438,0),('hull wide',520,.46),('drag fixes off',-51,.39),('1 dm2',0,-.1),('prop cert back',81,0),('bare hold off',174,0),('no struts',110,-.07),('3.0 prop',22,-.03)):
    v=[r.cargo(e+de,f+df,x) for x in (200,300,600)]; far=max([0]+[x for x in range(5,2000,1) if r.cargo(e+de,f+df,x)>=1000]); print(f'{n:25}',[round(a-b) for a,b in zip(v,base)],'1000kg range',far,'climb',round(r.climb(8618,f+df),2))
print('base',base,max([x for x in range(5,2000,1) if r.cargo(e,f,x)>=1000]))
# takeoff weight needed at fixed plan empty
for kg,nm in ((500,200),(1000,300),(1000,600)):
    lo,hi=5000,14000
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(lo,m) if r.cargo(6200,2.6,nm,W=m)>=kg else (m,hi)
    print(kg,nm,round(hi), 'max empty at 8618', round(8618-200-kg-(8418-6200-r.cargo(6200,2.6,nm))))
r.chances(6200,2.6,'PROVEN')
r.floating()
