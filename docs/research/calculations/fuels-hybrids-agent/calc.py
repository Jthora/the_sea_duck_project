# Saved from an AI research session, 2026-12-29 14:50 CST. Not reviewed.
import sys,math; sys.dont_write_bytecode=True
sys.path.insert(0,'./tools/sizing')
import sea_duck_sizing as s
E=s.ENGINES
E['newtp']=s.Engine(0.82,0.58*0.82); E['tp10']=s.Engine(0.82,0.58*0.9); E['diesel']=s.Engine(0.82,0.36); E['recup']=s.Engine(0.82,0.58*0.8)
E['series']=s.Engine(0.82*0.88,0.58); E['prop']=s.Engine(0.85,0.58)
m=s.Mission()
base=s.scenarios('turboprop')['Typical']; print(base)
def run(n,ld=1.,sh=0.,e='turboprop',mi=m):
    d=s.Design(base.lift_drag*ld,sh,e); o=[]
    for r in ('Via Guayaquil','Central America'):
        st=s.ROUTES[r]; w=s.size(st,mi,d); ff=s.hardest(st,mi,d)[0]
        o.append(f'{w:7.0f} kg fuel {w*ff:5.0f}' if w else 'no close')
    print(f'{n:42}',' | '.join(o))
from dataclasses import replace
run('base'); run('new turboprop -18%',e='newtp'); run('10% better turboprop',e='tp10')
run('diesel, +0 empty',e='diesel'); run('diesel +5%MTOW empty',e='diesel',sh=.05); run('diesel +7%',e='diesel',sh=.07)
run('recup -20%, +1%',e='recup',sh=.01)
run('series 12% loss, +0',e='series'); run('series, +5% empty',e='series',sh=.05)
run('prop .85',e='prop')
for l in (1.05,1.08,1.10,1.15,1.2,1.3): run(f'L/D x{l}',ld=l)
run('L/D 1.2 +1%',ld=1.2,sh=.01); run('L/D1.2+newtp+1%',ld=1.2,sh=.01,e='newtp')
run('L/D1.3+newtp+1%',ld=1.3,sh=.01,e='newtp')
for sh in (.02,.025,.03): run(f'provisions +{sh}',sh=sh)
run('130 kt L/Dx1.12',ld=1.12,mi=replace(m,cruise=130))
# battery hop
W=7580*9.81; v=160*.5144; P=W/base.lift_drag*v/1000; print('thrust kW',P,'shaft',P/.82,'kWh/nm',P/.82/160)
kwhnm=P/.82/.93/160
for wh in (200,300): 
    e=500*wh/1000*.8; print(wh,'Wh/kg 500kg usable',e,'kWh; nm',e/kwhnm,'fuel saved kg', e*.93*0.58*.4536/.7457)
# polar
S=40;rho=.905;q=.5*rho*v*v;CL=W/q/S
for name,dcd0,AR in (('base',0,10),('float',-.085,10),('AR14',0,14),('float+AR14',-.085,14)):
    CD=CL/base.lift_drag; cdi0=CL**2/math.pi/10/.8; cd0=CD-cdi0
    c=cd0+dcd0*CD+CL**2/math.pi/AR/.8; print(name,'CL',round(CL,3),'CD',round(c,4),'L/D',round(CL/c,2), 'CD0',round(cd0,4),'CDi',round(cdi0,4))
CD=CL/base.lift_drag; print('hull delta .0043/CD', .0043/CD)
cd0=CD-CL**2/math.pi/8; clm=math.sqrt(cd0*math.pi*8); print('best L/D',clm/2/cd0,'at kt',160*math.sqrt(CL/clm))
# hump
wlb=7580/.4536; b=(wlb/(3.87*63))**(1/3); V=2.5*math.sqrt(32.2*b); print('beam ft',b,'hump kt',V/1.688,'R kN',W/2.9/1000, W/4.5/1000)
def T(P,D=2.6,fm=.8): A=math.pi*D*D/4; return fm*(2*1.225*A*(P*1000)**2)**(1/3)/1000
for hp in (750,850,1050,1300): print(hp,'shp x2 static kN',2*T(hp*.7457))
# diesel breakeven
for hp in (250,300): 
    sv=hp*(.58-.36)*.4536; print(hp,'hp saves kg/h',sv,'breakeven h',(363+60-153)/sv)
print('solar kW',40*.8*.22*.8,'share',40*.8*.22*.8/(P/.82)); print('beam x',P/.82/.8)
for h in (2,5,10): x=(16*h/20)**2; print('GE h',h,'induced factor',x/(1+x),'total drag saving',(1-x/(1+x))*(CL**2/math.pi/8)/CD)
print('--- fixed kg')
def fx(n,kg,**k): run(f'{n} +{kg}kg',mi=replace(m,cargo=1000+kg),**k)
for kg in (50,75,100,120,150,200): fx('provisions',kg)
fx('new TP',140,e='newtp'); fx('diesel',540,e='diesel'); fx('battery hybrid (deadweight on range leg)',500)
fx('float mech',30,ld=1.0568/1.0568*11.67/10.68); fx('hull',0,ld=1/(1-.0757)); fx('AR14',0,ld=11.53/10.68,sh=.01)
fx('all aero',30,ld=1.30,sh=.01); fx('all aero+newTP',170,ld=1.30,sh=.01,e='newtp')
fx('all aero+newTP+provisions',290,ld=1.30,sh=.01,e='newtp')
fx('hump 7580 vs', 136)
print('series on aero', ); 
print('--- final'); 
CD=CL/base.lift_drag; a=CL**2/math.pi/.8
i=a/8.6-a/12; print('AR8.6->12 dCD',i,'L/D x',CD/(CD-i)); f=.085*CD; h=.0043
print('floats x',CD/(CD-f),'hull x',CD/(CD-h),'all x',CD/(CD-i-f-h))
fx('wing',0,ld=CD/(CD-i),sh=.01); fx('floats',30,ld=CD/(CD-f)); fx('hull',0,ld=CD/(CD-h)); al=CD/(CD-i-f-h)
fx('all',30,ld=al,sh=.01); fx('all+tp',170,ld=al,sh=.01,e='newtp'); fx('all+tp+prov',290,ld=al,sh=.01,e='newtp')
E['blend']=s.Engine(0.82*0.88,0.58*0.82); fx('series w new turbine, +400kg',400,e='blend')
fx('130kt',0,ld=1.12,mi=None) if 0 else None
for t in (4.5,7.58,9): print(t,'t shaft kW',t*9810/base.lift_drag*v/1000/.82)
print('SAF fuel cost for 1569 kg at EUR 640/1925/8272:',[round(1.569*x) for x in (640,1925,8272)])
print('kero 400kg -> LH2 kg',400*43/120,'m3',400*43/120/71)
