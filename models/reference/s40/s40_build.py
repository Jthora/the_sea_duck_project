"""Writes an Engineering Sketch Pad script for the S-40 hull. Usage: python s40_build.py BLEND|RULE OUTPUT_FOLDER"""
import sys, math
from s40_table import T
H=0.19
def arcmid(r):
    st,x,k,cz,tz,oz,cy,ty,oy,dy,R=r
    a=math.atan2(-cz+oz,cy-oy); b=math.atan2(-tz+oz,ty-oy); m=(a+b)/2
    return oy+R*math.cos(m), oz-R*math.sin(m)
def sec(r,out):
    st,x,k,cz,tz,oz,cy,ty,oy,dy,R=r
    if st=='42A': cy=dy=5.75
    if st=='AP': dy=.29
    fore = st in FORE
    k0=min(H,cy*0.6)
    if st=='1/2': pts=[(1.08,0),(0.20,4.15),(0.19,4.20),(0.18,4.25)]
    elif fore: pts=[(dy,0),(cy,cz),(ty,tz),(k0,k)]
    else: pts=[(dy,0),(cy,cz),(k0,k)]
    q=[(y,-z) for y,z in pts]; L=[(-y,z) for y,z in reversed(q)]
    out.append(f"SKBEG {x} {q[0][0]} {q[0][1]}")
    def lin(p): out.append(f"   LINSEG {x} {p[0]} {p[1]}")
    def seg(p,mid):
        out.append(f"   CIRARC {x} {mid[0]} {mid[1]} {x} {p[0]} {p[1]}")
    lin(q[1])
    if fore:
        if R: m=arcmid(r); seg(q[2],(m[0],-m[1]))
        else: 
            lin(q[2])
        lin(q[3]); lin(L[0]); lin(L[1])
        if R: seg(L[2],(-m[0],-m[1]))
        else: lin(L[2])
        lin(L[3])
    else:
        lin(q[2]); lin(L[0]); lin(L[1]); lin(L[2])
    lin(q[0]); out.append("SKEND")
FORE=[r[0] for r in T[:18]]
def area(r):
    st,x,k,cz,tz,oz,cy,ty,oy,dy,R=r
    if st=='42A': cy=dy=5.75
    if st=='AP': dy=.29
    if st=='FP': return 0
    k0=min(H,cy*.6)
    if st=='1/2': p=[(1.08,0),(.20,4.15),(.19,4.20),(.18,4.25)]
    elif st in FORE:
        a=math.atan2(-cz+oz,cy-oy); b=math.atan2(-tz+oz,ty-oy)
        p=[(dy,0)]+[(oy+R*math.cos(a+(b-a)*i/40),oz-R*math.sin(a+(b-a)*i/40)) for i in range(41)]+[(k0,k)]
    else: p=[(dy,0),(cy,cz),(k0,k)]
    p=[(0,0)]+p+[(0,k)]
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))
def hand(rows):
    v=0
    for a,b in zip(rows,rows[1:]): v+=(b[1]-a[1])*(area(a)+area(b))/2
    return v
fore=T[1:18]; aft=T[18:28]; tail=[r for r in T[28:] if r[1] is not None]
if __name__=='__main__':
    op=sys.argv[1]
    o=[f"# S-40 NACA model 26, op {op}","CONPMTR k 7*0.0254"]
    for name,rows in(('fore',fore),('aft',aft),('tail',tail)):
        o.append("MARK")
        for r in rows: sec(r,o)
        o.append(op)
        o.append(f"SET vol_{name} @volume"); o.append(f"MESSAGE !$vol_{name}=+vol_{name}")
        o.append(f"STORE {name}")
    o+=["RESTORE fore","RESTORE aft","UNION","RESTORE tail","UNION","SET vtot @volume","SET atot @area","MESSAGE !$volume_in3=+vtot","MESSAGE !$area_in2=+atot",
        f"DUMP s40_{op}_in.stp","SCALE k","SET vfull @volume","MESSAGE !$volume_m3=+vfull",f"DUMP s40_{op}_full_m.stp",f"DUMP s40_{op}_full.stl","END"]
    open(f'{sys.argv[2]}/s40_{op}.csm','w').write('\n'.join(o)+'\n')
    for n,rows in(('fore',fore),('aft',aft),('tail',tail)): print(n,'hand trapezoid in^3',round(hand(rows),1))
