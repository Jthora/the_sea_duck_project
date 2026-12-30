"""Floats the S-40 hull on paper: draft and balance to compare with Figures 8 and 9 of NACA TN 512."""
import sys, math
from s40_build import *
def outline(r):
    st,x,k,cz,tz,oz,cy,ty,oy,dy,R=r
    if st=='42A': cy=dy=5.75
    if st=='AP': dy=.29
    k0=min(H,cy*.6)
    if st=='1/2': return [(1.08,0),(.20,4.15),(.19,4.20),(.18,4.25)]
    if st in FORE:
        a=math.atan2(-cz+oz,cy-oy); b=math.atan2(-tz+oz,ty-oy)
        return [(dy,0)]+[(oy+R*math.cos(a+(b-a)*i/40),oz-R*math.sin(a+(b-a)*i/40)) for i in range(41)]+[(k0,k)]
    return [(dy,0),(cy,cz),(k0,k)]
def wet(r,zw):
    p=outline(r); n=400; k=p[-1][1]
    if zw>=k: return 0
    zw=max(zw,0); h=(k-zw)/n; a=0
    for i in range(n):
        z=zw+(i+.5)*h
        for (y1,z1),(y2,z2) in zip(p,p[1:]):
            if min(z1,z2)<=z<=max(z1,z2) and z1!=z2: a+=2*(y1+(y2-y1)*(z-z1)/(z2-z1))*h; break
    return a
def disp(d,t):
    V=M=0
    for rows in(fore,aft,tail):
        # subdivide linearly between stations
        A=[(r[1],wet(r,13-d-(r[1]-50.42)*math.tan(math.radians(t)))) for r in rows]
        for (xa,a),(xb,b) in zip(A,A[1:]):
            V+=(xb-xa)*(a+b)/2; M+=(xb-xa)*(a*(2*xa+xb)+b*(xa+2*xb))/6
    return V/1728*63.5, (M/V if V else 0)
def draft(W,t):
    lo,hi=0.5,12
    for _ in range(40):
        m=(lo+hi)/2
        if disp(m,t)[0]<W: lo=m
        else: hi=m
    return lo
for t in(0,3):
    for W in(60,80,100,120):
        d=draft(W,t); w,x=disp(d,t); arm=(46.17-x)*math.cos(math.radians(t)) - (0)*1
        print('trim',t,'W',W,'draft',round(d,2),'xcb',round(x,2),'moment (no height term) lb-ft',round(W*arm/12,1))
print('with height term')
def cbz(d,t):
    # vertical centroid (from base line down) by finite difference of volume wrt draft
    V=0;M=0;n=60
    prev=0
    for i in range(1,n+1):
        dd=d*i/n; v=disp(dd,t)[0]; zmid=13-d*(i-.5)/n
        M+=(v-prev)*zmid; V+=v-prev; prev=v
    return M/V
for t in(0,1,2,3,4):
    row=[]
    for W in(60,80,100,120):
        d=draft(W,t); w,x=disp(d,t); h=cbz(d,t)+1.56; a=math.radians(t)
        row.append(round(W*((46.17-x)*math.cos(a)+h*math.sin(a))/12,1))
    print(t,row)
