import sys; sys.dont_write_bytecode=True
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent.parent))
import integrate as I
I.M.switch()
for kg,nm in ((500,200),(1000,300)): z=I.sized("PROVEN",kg,nm,extra_kg=303,extra_m2=.21); print(kg,nm,{k:round(float(v),1) for k,v in z.items()})
import numpy as np
M=I.M;K=M.K;p=M.params("PROVEN",nose_cut_m=1.0); b=K.set_shape(p)
for h in (1.15,1.3,1.4,1.5,1.6): t=K.takeoff({**p,'hull_drag_factor':h},2.6,b); print(h,round(float(h/1.15*13.1),1),{k:(round(float(v),1) if v is not None else None) for k,v in t.items() if k in('hump_spare','least_spare','run_m')})
