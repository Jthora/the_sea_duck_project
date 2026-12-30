"""Draws the random fifth of table rows that the skeptic retyped (seed 20261230). Run from the project folder. Prints row keys only."""
import csv, random
R=random.Random(20261230)
def pick(rows, n): return sorted(R.sample(range(len(rows)), n))
a=list(csv.DictReader(open('validation/V-01_s40-hull/tn512_table2.csv')))
i=pick(a,64); print('A TN512, 64 of',len(a)); 
from itertools import groupby
for k,g in groupby(i,lambda q:(a[q]['trim_deg'],a[q]['load_lb'])): print(' trim',k[0],'load',k[1],'speeds',[a[q]['speed_fps'] for q in g])
import glob
b=[l.split() for l in open(glob.glob('validation/library/T02*/sealed/raw/table1_typed.txt')[0]) if l.strip() and l[0]!='#']
i=[q for q in pick(b,27)]; print('B T02, 27 of',len(b),'rows (index from 1, trim, first number after):'); print([(q+1,b[q][0],b[q][1],b[q][2]) for q in i])
c=[l.split()[0] for l in open(glob.glob('validation/library/T04*/inputs/beams_typed.txt')[0]) if l.strip() and l[0]!='#']
print('C T04, 7 of',len(c),[c[q] for q in pick(c,7)])
d=[r['run'] for r in csv.DictReader(open('validation/V-04_weighted-wing-flutter/measured.csv'))]
print('D V-04, 20 of',len(d),[d[q] for q in pick(d,20)])
