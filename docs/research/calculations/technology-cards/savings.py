"""Trip-fuel check. Two independent ways. All inputs are estimates."""
import math
G=9.81;RHO=.905;B=22.9;SPAN_E=.80;CDA=2.1;W0=8618;KT=.514444
def split(kt,m,cda=CDA,ind=1.):
    v=kt*KT;q=.5*RHO*v*v;W=m*G
    return q*cda, ind*W*W/(q*math.pi*B*B*SPAN_E), v
def trip(cd0=1,ind=1,prop=1,sfc=1,rest=1,wt=1,kt=120,nm=600,climb=.01):
    m=W0*wt;f0=climb*m*sfc;m-=f0;f=f0;n=600
    for _ in range(n):
        p,i,v=split(kt,m,CDA*cd0,ind);P=(p+i)*v/(.82*prop)          # shaft watts
        df=P/745.7*.58*.45359*sfc*rest/3600*(nm*1852/n/v);f+=df;m-=df
    return f
base=trip()
for kt in(120,130,160):
    p,i,_=split(kt,8200);print(kt,'kt zero-lift share %.0f%%'%(100*p/(p+i)))
cases={'cautious':dict(cd0=.98,ind=1,prop=1,sfc=.94,rest=1,wt=1),
       'optimistic':dict(cd0=.92,ind=.92,prop=1.03,sfc=.85,rest=.95,wt=.97)}
print('base kg %.0f'%base)
for k,a in cases.items():
    p,i,_=split(120,8200);s=p/(p+i)
    drag=s*a['cd0']+(1-s)*a['ind']*a['wt']**2
    hand=drag/a['prop']*a['sfc']*a['rest']
    print(k,'drag x%.3f'%drag,'hand saving %.1f%%'%(100*(1-hand)),'step-by-step %.1f%%'%(100*(1-trip(**a)/base)),
      '130kt %.1f%%'%(100*(1-trip(kt=130,**a)/trip(kt=130))))
o=cases['optimistic']
print('without engine and resting %.1f%%'%(100*(1-trip(**{**o,'sfc':1,'rest':1})/base)))
print('naive sum',8+8+3+15+5+3)
