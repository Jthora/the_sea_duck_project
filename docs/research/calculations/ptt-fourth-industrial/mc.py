# Saved from an AI research session, 2026-12-29 15:16 CST. Not reviewed.
import random
random.seed(7); N=200000
T=lambda a,m,b: random.triangular(a,b,m)
# years from 1 Jan 2027; hydrogen turboprop cargo aircraft, engine already flown once (China, Apr 2026)
base=dict(tank=(2,3,5),age=(1.5,2.5,4),cert=(3.5,5,8),ops=(0.5,1,2.5))
fast=dict(tank=(0.8,1.5,3),age=(0.8,1.5,3),cert=(2.5,3.8,6),ops=(0.5,0.8,2))
def run(c,surv):
    hit={2:0,4:0,6:0}; tot=[]
    for _ in range(N):
        t=T(*c['tank']); a=T(*c['age']); k=T(*c['cert'])
        # ageing starts at half of tank work, certification starts at 60% of tank work, cannot finish before ageing
        end=max(0.5*t+a, 0.6*t+k)+0.0
        tot.append(end)
        if random.random()<surv:
            for y in hit:
                if end<=y: hit[y]+=1
    tot.sort(); return {2026+y:round(100*h/N,1) for y,h in hit.items()}, round(tot[N//2],1)
print("base",run(base,.35)); print("fast",run(fast,.35))
for s in ('tank','age','cert'):
    c=dict(base); c[s]=fast[s]; print("only",s,run(c,.35))
z=dict(base); z['tank']=(0,0.01,0.02); print("tank design instant",run(z,.35))
