# Saved from an AI research session, 2026-12-29 15:17 CST. Not reviewed.
import sys,math
sys.path.insert(0,'./tools/sizing')
sys.dont_write_bytecode=True
import sea_duck_sizing as s
m=s.Mission(); W=8618
d=s.Design(10.7)
import statistics
print('SFC kg/kWh kero',0.58*.45359/0.7457,'H2',0.21*.45359/0.7457)
emp=W*s.empty_fraction(W,d); print('empty',emp,'typical budget',W-emp-1200)
def need(miles,LD,sfc,alt=100,hold=.75,cont=.1,takeoffs=1,eta=.82,W=W):
    k=s.BREGUET*eta/sfc*LD
    air=miles*(1+cont)*160/150; 
    trip=miles*160/150
    res=(miles*cont+alt)*160/150+hold*160
    burn=.01*sfc/.58
    f_tot=1-(1-burn)**takeoffs*math.exp(-(trip+res)/k)
    f_trip=1-(1-burn)**takeoffs*math.exp(-trip/k)
    return W*f_tot,W*f_trip
for LDname,LDk,LDh in (('base',10.7,10.7*.94),('shape',10.7/(.915*.924*.93),10.7/(.915*.924*.93)*.93)):
  print('==',LDname,LDk,LDh)
  for mi,t in ((60,1),(120,1),(300,1),(695,2)):
    kt,ktrip=need(mi,LDk,.58,takeoffs=t); ht,htrip=need(mi,LDh,.21,takeoffs=t)
    # kero reserve weight: (total-trip)
    kres_at_h=(need(mi,LDh,.58,takeoffs=t)[0]-need(mi,LDh,.58,takeoffs=t)[1])
    B=W-emp-1200
    fx=150 # non-tank cryo plumbing, pod shell, mounts
    print(mi,'kero tot %.0f trip %.0f | H2 tot %.0f trip %.0f | need frac all-H2 %.2f  | hybrid: H2 %.0f kero res %.0f need frac %.2f | vol m3 all %.1f hyb %.1f'%(kt,ktrip,ht,htrip,ht/(B-fx),htrip,kres_at_h,htrip/(B-fx-kres_at_h) if B-fx-kres_at_h>0 else 9,ht/40,htrip/40))
    for fr in (.16,.29,.36,.5,.55):
      pay_all=W-emp-200-fx-ht/fr; pay_h=W-emp-200-fx-htrip/fr-kres_at_h
      print('    frac',fr,'cargo all-H2 %.0f  hybrid %.0f  kero %.0f'%(pay_all,pay_h,W-emp-200-kt))
