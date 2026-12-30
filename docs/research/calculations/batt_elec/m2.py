# Saved from an AI research session, 2026-12-29 14:50 CST. Not reviewed.
W=8618;g=9.81;eta=.738
pn=lambda L:W*g*1852/(L*eta)/3.6e6
burn=lambda L:W*g*1852/(L*.82)/3.6e6*.3528
for n,spare,L in(('trend',W*(1-.6318)-200,11),('clean',W*.5-200,14)):
  resf=205*burn(L)/.93; tg=750/1765*290+750/1800*200
  print(n,'burn/nm',burn(L),'reserve fuel',resf,'turbogen',tg)
  for c in(500,1000):
    mb=spare-c-resf-250
    print(c,'batt',round(mb),[(p,round(p*mb/1000),round((p*mb/1000*.72-60)/pn(L))) for p in(176,200,260,350)])
  print(' per 100kg battery at 260: nm',100*.26*.72/pn(L),' per 100kg fuel nm',100/burn(L))
print('climb',W*g*1500/3.6e6/eta)
print('takeoff C-rate 1400/513',1400/513)
