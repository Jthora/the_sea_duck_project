import sys; sys.dont_write_bytecode=True
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent.parent))
import members as M
K=M.K; M.switch(); p=M.params("PROVEN",nose_cut_m=1.0); b=K.set_shape(p); Fl=K.Float(b)
print('FLOOR',M.FLOOR,'TAIL_END',M.TAIL_END)
def t(n,kg,x,z):
    r=[]
    for dx in (-.11,0,.11):
        q=Fl.balance(kg,x+dx,z); r.append((q['deg'],1000/10*(M.FLOOR-(q['level']+(M.TAIL_END-x-dx)*q['tan'])),q['level']*100,q['gm']))
    print(f"{n:42} {kg/1000:.2f} kg at {x/10:.3f} m: angle {r[1][0]:.1f} ({r[0][0]:.1f}-{r[2][0]:.1f}) deg; bare deck {r[1][1]:.0f} mm ({r[2][1]:.0f}-{r[0][1]:.0f}); draft at cg {r[1][2]:.0f} mm; gm {r[1][3]:.2f}")
t('A trip load',7411,7.458,2.46); t('B full weight',8618,7.458,2.46)
def add(*it): m=sum(i[0] for i in it); return (m,*(sum(i[0]*i[j] for i in it)/m for j in (1,2)))
E0=(5897,7.505,2.38)
import json; L=json.load(open(M.HERE/'results/aircraft.json'))['PROVEN']['details']['balance layout']['loadings']; print(L['empty'])
E0=(5897,L['empty']['x'],2.38)
for kg in (500,1000): t(f'{kg} kg at deck edge',*add(E0,(400,7.6,3.4),(kg,12.65,1.95)))
E2=(6200,L['empty']['x']+.15,2.38)
for kg in (0,500,1000): t(f'plan weight 6200, cg 0.15 aft, {kg} at edge',*add(E2,(400,7.6,3.4),(kg,12.65,1.95)))
t('plan, full weight, cg .15 aft',8618,7.458+.15,2.46)
