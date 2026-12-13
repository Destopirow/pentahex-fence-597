"""Last step for free pentahex fences. Run with Python 3, no -O.
Usage: python3 -B exclude598.py [--json]
The preliminary numbers are read from sector_dp.json. To regenerate them:
python3 -B sector_ub.py --json > independently_generated.json
Compare the two JSONs. The final local table below is recomputed from
first principles; no path/geometry routines from the earlier code are used.
"""
import json
import sys
from pathlib import Path
from collections import Counter

D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def rotate(a):return (-a[1],a[0]+a[1])
def norm(P):
    low=min(P)
    return tuple(sorted(sub(x,low) for x in P))
def orient(P):
    P=tuple(P)
    for _ in range(6):
        yield norm(P)
        yield norm([(y,x) for x,y in P])
        P=tuple(map(rotate,P))
def canon(P):return min(orient(P))

def local(P):
    # All orientations, and all entries; rotate the incoming direction to (1,0).
    # Enumerate all connection directions to determine maximal length first.
    # Only normal options at maximal length are used by the last step.
    for U in set(orient(P)):
        for p in U:
            if sub(p,D[0]) in U:continue
            V=tuple(sorted(sub(x,p) for x in U))
            def paths(Q):
                u=Q[-1]
                yield Q
                for v in V:
                    if v not in Q and sub(v,u) in D:
                        yield from paths(Q+(v,))
            by_end={}
            for Q in paths(((0,0),)):
                t=sum(det(x,y) for x,y in zip(Q,Q[1:])) # start is (0,0)
                k=len(Q)-1
                by_end.setdefault(Q[-1],[]).append((t-k,Q))
            for v,T in by_end.items():
                tmk,Q=min(T)
                for r,z in enumerate(D):
                    if add(v,z) in V:continue
                    x,y=add(add(v,v),add(D[0],z))
                    l,m=max(abs(x),abs(y),abs(x+y)),min(abs(x),abs(y),abs(x+y))
                    normal=(r==0 and m%2==0) or (r==1 and m%2==1 and x>0 and y>0)
                    c=4*(tmk-1)+2*det(D[0],v)+2*det(v,z)+det(D[0],z)
                    b=c-m*(l-2*m)
                    yield l,normal,m-r,r,b,V,Q

def run():
    data=json.loads(Path(__file__).with_name("sector_dp.json").read_text())
    shapes=[tuple(map(tuple,P)) for P in data['shapes']]
    assert len(shapes)==22 and len({canon(P) for P in shapes})==22
    assert data['short'][0]<598*48
    assert [x for x in data['long'] if x[-1]>=48*598]==[[36,6,0,-278,28768,36,28732]]
    # L=178, M=36, R=6 (mod 12), all normal. Re-derive the forced local table.
    floorB=(48*598-48-178**2+36**2+36+5)//6
    assert floorB==-282
    table=[]
    U=canon(D[1:]) # the six neighbors of a missing center, less one neighbor
    for i,P in enumerate(shapes):
        rows=list(local(P))
        l=max(x[0] for x in rows)
        assert l==data['length_limits'][i]
        rows=[x for x in rows if x[0]==l and x[1]]
        g=min(x[2] for x in rows)
        b0,b1=(max(x[4] for x in rows if x[2:4]==(g,r)) for r in (0,1))
        table.append((i,l,g,b0,b1,b1-b0))
        if canon(P)==U:
            uid=i
            urows=[x for x in rows if x[2:4]==(0,0)]
    assert sum(x[1] for x in table)==178
    assert Counter((x[2],x[5]) for x in table)=={(0,1):10,(2,9):9,(4,17):3}
    assert sum(x[2] for x in table)==30
    base=sum(x[3] for x in table)
    assert base==-356
    with_first=base+1+3*17+2*9
    cap=base+3*17+3*9
    assert with_first==-286<floorB and cap==-278
    assert uid==18 and table[uid]==(18,6,0,-4,-3,1)
    min_u=floorB-(cap-table[uid][3])
    assert min_u==-8
    assert {x[4] for x in urows}=={-4,-28}
    allowed=sorted(set((x[4],x[5],x[6]) for x in urows if x[4]>=min_u))
    Q=((0,0),(1,-1),(2,-1),(2,0))
    assert allowed==sorted((-4,tuple(sorted(Q+(e,))),Q) for e in ((0,1),(1,1)))
    # Strictly inside the wedge of the counterclockwise polygon at p or q:
    # incoming #0 and outgoing #5 at p, or incoming #1/outgoing #0 at q.
    for b,V,Q in allowed:
        extra,=set(V)-set(Q)
        k=0 if extra==(0,1) else 3
        incoming=D[0] if k==0 else sub(Q[k],Q[k-1])
        outgoing=D[0] if k==3 else sub(Q[k+1],Q[k])
        left=D.index(outgoing)
        right=(D.index(incoming)+3)%6
        ray=D.index(sub(extra,Q[k]))
        assert 0<(ray-left)%6<(right-left)%6
    if '--json' in sys.argv:
        print(json.dumps(dict(header="index,l,min(m-r),b0,b1,gain",table=table,
                              baseline=base,max_with_group0_turn=with_first,cap=cap,
                              min_B=floorB,u_index=uid,min_u=min_u,
                              u_keys="b,shape,internal_path",u_allowed=allowed)))
    else:
        print("index  l  min(m-r)   b0   b1 gain")
        for row in table:print("%4d %3d %6d %7d %4d %4d"%row)
        print("baseline, max with group-0 turn, max, required B:",base,with_first,cap,floorB)
        print("U needs b >=", min_u, "; surviving embeddings:",len(allowed))
        print("Both have a strictly interior occupied endpoint. Free cells <= 598-1 = 597.")

if __name__=='__main__':run()

