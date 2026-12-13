"""Check the witness independently by axial six-neighbor flood-filling."""
import json
from pathlib import Path
from midpoint_ub import canon, moves, add, shapes

P=json.loads(Path(__file__).with_name("layout597.json").read_text())
A=[[tuple(p) for p in s] for s in P]
W={p for s in A for p in s}
assert len(A)==22 and len(W)==110 and all(len(s)==5 for s in A)
assert sorted(canon(s) for s in A)==shapes()
def flood(U,p):
    q=[p]
    U.remove(p)
    for x in q:
        for d in moves:
            y=add(x,d)
            if y in U:
                U.remove(y)
                q.append(y)
    return len(q)
assert flood(W.copy(),next(iter(W)))==110
X,Y=zip(*W)
V={(x,y) for x in range(min(X)-1,max(X)+2) for y in range(min(Y)-1,max(Y)+2)}-W
flood(V,min(V))
holes=[]
while V:
    holes.append(flood(V,next(iter(V))))
assert holes==[597]
print('110 disjoint connected cells; every free pentahex once; bounded components:',holes)

