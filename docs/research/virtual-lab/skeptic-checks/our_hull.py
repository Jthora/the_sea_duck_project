"""Size and load of our 17-tonne hull, to compare with the hulls in V-01 and V-09. Run from the project folder, with the full tools:
    source tools/setup/activate.sh && python docs/research/virtual-lab/skeptic-checks/our_hull.py"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'models/large')
import large, math
s=large.current("long"); st=s.st; b=2*float(st[st[:,0]<=s.step+1e-6][:,2].max()); print('chine beam',b,'width',s.width,'front length',s.step,'ratio',s.step/b)
r=[q for q in st if abs(q[0]-s.step)<.02]; print([list(map(lambda v: round(float(v),3),q)) for q in r])
for kg in (13916,14300,15100):
    for rho in (1000,1025): print(kg,rho,'Cd',round(kg/rho/b**3,3))
for cv in (2,3.5,5.5): print('Cv',cv,'speed kt',round(cv*math.sqrt(9.80665*b)/.514444,1))
