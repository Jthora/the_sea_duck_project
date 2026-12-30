import sys; sys.dont_write_bytecode=True
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent.parent))
import members as M
K=M.K; M.switch()
def run(cut,kg,extras,verbose=False,back_off=None):
    p=M.params("PROVEN",nose_cut_m=cut); b=K.set_shape(p); p={**p,"cargo_kg":kg}; g=M.weights(p,b); res={}
    for which in ("layout","AP-001"):
        A=M.places(p,which); ST=K.ST
        ex=[(100,M.wheel_x(),.8),(45,M.wheel_x(),.8),(45,(M.HINGE+M.TAIL_END)/2,2.6),(40,A["booms"][0],A["booms"][2]),(38,M.TAIL_END+.4,1.6),(35,A["fuel_system"][0],A["fuel_system"][2]),(-81,A["propellers"][0],A["propellers"][2]),(-94,A["gear"][0],.8)] if extras else []
        G=sum(g.values()); e0=1.05*G; xe=sum(v*A[n][0] for n,v in g.items())/G; grow=(6200-e0-sum(i[0] for i in ex)) if extras else 0
        m=e0+grow+sum(i[0] for i in ex); X=((e0+grow)*xe+sum(i[0]*i[1] for i in ex))/m
        # feed the shifted empty point through M.balance by adjusting results
        o,lim,_,at=M.balance(p,g,e0,1000,50,which); out={}
        for n,c in o.items():
            M0=c["kg"]; x=(c["kg"]*c["x"]-e0*xe+m*X)/(c["kg"]-e0+m); out[n]=round(100*(x-ST.LE)/ST.MAC,1)
        res[which]=(out,round(lim,1),round(at,2))
    if verbose:
        print('LE',ST.LE,'MAC',ST.MAC,'grow',round(grow)); 
        for w,v in res.items(): print('  ',w,v)
    v=[x for r in res.values() for x in r[0].values()]
    return min(v),max(v)
for ex in (False,True):
    run(1.0,500,ex,True); run(1.0,1000,ex,True)
    for kg in (500,1000):
        for cut in (.7,.75,.8,.85,.9,.95,1.0,1.05,1.1): print(ex,kg,cut,run(cut,kg,ex))
