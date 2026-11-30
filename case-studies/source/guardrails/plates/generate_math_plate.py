#!/usr/bin/env python3
"""Exact weighted enumeration of the classic configuration; vector exports."""
from itertools import product
from collections import Counter
from fractions import Fraction
import json
from generate_tooling_plates import plate,text,line,rect,export,PLUM,SAGE,COPPER,RULE,INK,MUTED
weights=[30,25,18,14,9,4]
pairs=[12,15,17,17,19,21]
triples=[30,40,50,60,100,500]
colors={'none':'#c9d1d7','pair':'#b8c8bf','triple':'#9b788f'}
counts=Counter(); mass={k:Fraction(0) for k in colors}; expected={k:Fraction(0) for k in colors}
outcomes={}
for a,b,c in product(range(6),repeat=3):
    cnt=Counter([a,b,c]); best=max(cnt.values())
    kind='triple' if best==3 else 'pair' if best==2 else 'none'
    tier=max(cnt,key=cnt.get)
    win=triples[tier] if best==3 else pairs[tier] if best==2 else 0
    prob=Fraction(weights[a]*weights[b]*weights[c],100**3)
    counts[kind]+=1;mass[kind]+=prob;expected[kind]+=prob*win
    outcomes[a,b,c]=kind
assert sum(mass.values())==1
assert sum(expected.values())==Fraction(4552527,500000)
fig,ax=plate('A complete state space becomes a regression oracle')
text(ax,18,46,'216 outcomes · six slices by first reel',size=10,weight='bold')
cell=7.2
for a in range(6):
    x=23+(a%3)*71;y=69+(a//3)*70
    text(ax,x+21.6,y-9,f'T{a+1}',ha='center',size=9.5,color=PLUM,weight='bold')
    for b,c in product(range(6),repeat=2):
        rect(ax,x+c*cell,y+b*cell,cell-.6,cell-.6,colors[outcomes[a,b,c]])
line(ax,[(245,40),(245,199)],RULE,.7)
text(ax,263,46,'Probability after weighting',size=10,weight='bold')
for y,kind,label in [(70,'pair','Pairs'),(111,'triple','Triples'),(152,'none','No match')]:
    text(ax,263,y,label,size=9.5)
    text(ax,510,y,f'{float(mass[kind])*100:.4f}%',ha='right',size=9.5,mono=True)
    rect(ax,263,y+9,247,9,'#ece8e2')
    rect(ax,263,y+9,247*float(mass[kind]),9,colors[kind])
text(ax,18,194,'Rows: reel 2 · columns: reel 3',size=9.5,color=MUTED)
line(ax,[(18,203),(510,203)],RULE,.7)
text(ax,18,216,'E[payout] = 9.105054 credits',size=10,mono=True,color=SAGE)
text(ax,510,216,'RTP = 91.05054%',size=10,mono=True,color=PLUM,ha='right')
export(fig,'math-enumeration')
print(json.dumps({'outcomes':sum(counts.values()),'counts':dict(counts),'mass':{k:float(v) for k,v in mass.items()},'expected':{k:float(v) for k,v in expected.items()}},indent=2))
