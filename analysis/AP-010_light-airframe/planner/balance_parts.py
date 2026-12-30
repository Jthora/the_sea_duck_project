exec(open(__import__('pathlib').Path(__file__).with_name('balance.py')).read().split('def run')[0])
def cgs(cut,kg,extras=True):
    p=M.params("PROVEN",nose_cut_m=cut); b=K.set_shape(p); p={**p,"cargo_kg":kg}; g=M.weights(p,b); R={}; Fl=K.Float(b); ST=K.ST
    for which in ("layout","AP-001"):
        A=M.places(p,which)
        ex=[(100,M.wheel_x(),.8),(45,M.wheel_x(),.8),(45,(M.HINGE+M.TAIL_END)/2,2.6),(40,A["booms"][0],3.4),(38,M.TAIL_END+.4,1.6),(35,A["fuel_system"][0],3.4),(-81,A["propellers"][0],3.4),(-94,A["gear"][0],.8)] if extras else []
        G=sum(g.values()); e0=1.05*G; xe=sum(q*A[n][0] for n,q in g.items())/G; E=6200 if extras else e0; X=((E-sum(i[0] for i in ex))*xe+sum(i[0]*i[1] for i in ex))/E
        o,lim,_,at=M.balance(p,g,e0,1000,50,which); 
        for n,c in o.items():
            m=c["kg"]-e0+E; x=(c["kg"]*c["x"]-e0*xe+E*X)/m; q=Fl.balance(m,x,c['z']); print(f"  {which:7}{n:38}{m:6.0f} kg x {x:.2f} {100*(x-ST.LE)/ST.MAC:5.1f}%  {q['deg']:.1f} deg, bare deck {M.FLOOR-(q['level']+(M.TAIL_END-x)*q['tan']):.2f} m, lip top {M.FLOOR+.1-(q['level']+(M.TAIL_END-x)*q['tan']):.2f}, {'step behind cg %.2f'%(8.016-x)}")
        x=x; 
    for x in [X]: pass
for cut in (1.0,.7): print('cut',cut,'1000 kg cargo, extras'); cgs(cut,1000)
for w in (7.46,7.6,7.7,7.8):
    p=M.params("PROVEN",nose_cut_m=1.0); b=K.set_shape(p); q=K.Float(b).balance(8618,w,2.46); print('8618 at',w,round(q['deg'],1),'lip top',round(M.FLOOR+.1-(q['level']+(M.TAIL_END-w)*q['tan']),2))
