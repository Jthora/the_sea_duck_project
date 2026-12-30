# Saved from an AI research session, 2026-12-29 15:54 CST. Not reviewed.
p='./docs/research/propulsion-think-tank/README.md'
L=open(p).read().split('\n')
def ix(a):
    k=[i for i,l in enumerate(L) if l.startswith(a)];assert len(k)==1,(a,k);return k[0]
def rep(a,b): L[ix(a)]=b
def rm(a): del L[ix(a)]
def edit(a,o,n):
    i=ix(a);assert o in L[i],(a,o);L[i]=L[i].replace(o,n)
def join(a,b):  # append bullet b to bullet a
    t=L[ix(b)].lstrip('- ');rm(b);L[ix(a)]+=' '+t
rep('| Landing at full','| Landing at full takeoff weight; flat 3-5 m² hull panel near the step; tip joints for 22.9 to 27 m span | C; cooling; all | 0 | Local reinforcement; panel and pipes; longer tips |')
rm('| Flat, replaceable hull');rm('| Tip joints')
rep('| Drag area without','| Drag area without lift drag, m² / wing efficiency factor | 1.8 / 0.80 | **2.1 / 0.75** | 2.4 / 0.70 | Files disagree on drag: 1.78, 1.86 and 2.25. Low means least drag |');rm('| Wing efficiency')
rep('| Battery pack today','| Battery pack, Wh/kg, today / 2032 | 150 / 200 | **176 / 260** | 235 / 350 | Complete packs, none independently weighed; R2, section 6 |');rm('| Battery pack in 2032')
rm('| Boost pack, kW/kg')
rep('| Outside volume','| LH2 outside volume, g per litre / pod drag area, m² | 35 / 0.15 | **40 / 0.23** | 45 / 0.35 | R1, section 6; pod drag is for 210 kg of LH2. Gas: 18 g per litre |');rm('| Hydrogen pod drag')
rep('| Motor with inverter','| Motor with inverter, kW/kg / generator set installed, kg | 3 / 250 | **3.4 / 310** | 5 / 400 | File 7; generator is 600 kW class with pod |');rm('| Generator set')
# corrections: one table
i=ix('**In future-energy**'); j=ix('| R1, 1 and 7'); del L[i-1:j]
i=ix('**In this folder**'); del L[i:i+2]
rep('| R1, 1 and 7','| R1, 6; R3, 1, 5 and 8; R7, 6 | Replace the old 7,580 kg baseline with 8,249 kg and rerun |')
rep('| File, line | Corr','| File, then line or section | Correction |')
rep('| R2, 5 |','| R2, 5, 7 and 8 | AI now shortens tests of *average* battery life, but does not prove rare failures will not happen. Takeoff allowance and reserve are partly counted twice. Add light-load hops of 300-500 kg |');rm('| R2, 7 and 8')
edit('| R3, 1, 5 and 8 |','are too small |','are too small. Methanol (section 3): change "poor fit" to "study for legs up to 300 nm" |');rm('| R3, 3 |')
rep('| 7, lines 13,','| 7, lines 13, 24, 25, 147, 245, 259 | Idle fuel is 24%, not 15%, on the only data found, so delete "PT6A part-load curves" from the not-found list. Saving with a shaft is about 17% at 120 kt. Remove the 3-point weight saving. L/D at 130 / 160 kt: 11.4 / 9.6 today, 13.2 / 10.6 in 2032 |');rm('| 7, lines 24-25')
join('- **Every aircraft figure','- **My own checks**')
join('- Use sustainable','- Add one-engine')
join('- **Towing-tank price','- **Later, with partners')
join('- **Speed-ups must','- **Rare failures')
join('- **Four or more on','- **One or none')
edit('| 6 | **Light-load','no crewed approval by March 2026','no US approval of a crewed one by March 2026')
s='\n'.join(L)
s=s.replace('None of these files has been edited. Line numbers are as of today.','None of these files has been edited. Line numbers are as of today. "1" to "8" are in this folder.')
s=s.replace('never prints','never prints')
open(p,'w').write(s)
