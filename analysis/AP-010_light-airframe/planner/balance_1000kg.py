exec(open(__import__('pathlib').Path(__file__).with_name('balance.py')).read().split('for ex in')[0])
for c in (.7,1.0,1.05): p=M.params("PROVEN",nose_cut_m=c); b=K.set_shape(p); print('cut',c,'wing quarter chord m',round(K.C.WING_X*b,3),'wheel',round(M.wheel_x(),3),'deck end',M.TAIL_END,'hinge',M.HINGE,'booms',round(M.places(p,"layout")["booms"][0],2),'prop',round(M.places(p,"layout")["propellers"][0],2),'gear',round(M.places(p,"layout")["gear"][0],2))
def run2(cut,kg,fwd=1.0):
    import types
    p=M.params("PROVEN",nose_cut_m=cut); b=K.set_shape(p); p={**p,"cargo_kg":kg}; g=M.weights(p,b); v={}
    for which in ("layout","AP-001"):
        A=M.places(p,which); ST=K.ST
        ex=[(100,M.wheel_x(),.8),(45,M.wheel_x(),.8),(45,(M.HINGE+M.TAIL_END)/2,2.6),(40,A["booms"][0],1),(38,M.TAIL_END+.4,1.6),(35,A["fuel_system"][0],1),(-81,A["propellers"][0],1),(-94,A["gear"][0],.8)]
        G=sum(g.values()); e0=1.05*G; xe=sum(q*A[n][0] for n,q in g.items())/G; grow=6200-e0-sum(i[0] for i in ex); X=((e0+grow)*xe+sum(i[0]*i[1] for i in ex))/6200
        o,lim,_,at=M.balance(p,g,e0,1000,50,which)
        for n,c in o.items():
            x=(c["kg"]*c["x"]-e0*xe+6200*X)/(c["kg"]-e0+6200)
            if '1 m further' in n: x0=v[which,'cargo in place, low fuel'][1]; x=x0-(x0-x)*fwd
            v[which,n]=(100*(x-ST.LE)/ST.MAC,x)
    s=sorted((q[0],k) for k,q in v.items()); return round(s[0][0],1),s[0][1],round(s[-1][0],1),s[-1][1]
for kg in (500,1000,1300):
  for fwd in (1.,.5,.3):
    for cut in (.55,.6,.65,.7,.75): print(kg,fwd,cut,run2(cut,kg,fwd))
