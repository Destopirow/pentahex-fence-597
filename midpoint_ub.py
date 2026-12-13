"""Upper bound by cutting at interpiece midpoints. Python 3, no dependencies.
Coordinates: axial, moves (+1,0),(0,+1),(-1,+1) and negatives. All areas
in units of a fundamental parallelogram. h is the support function of
a D6-invariant zonotope evaluated on quarter-turned vectors.
"""
from fractions import Fraction
from functools import lru_cache

moves = ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def sym(a,k,mirror):
    x,y=a
    if mirror: x,y=y,x
    for _ in range(k): x,y=-y,x+y
    return x,y
G=[(i,j) for i in range(6) for j in range(2)]
def canon(P):
    def normalize(A):
        b=min(A)
        return tuple(sorted(sub(p,b) for p in A))
    return min(normalize([sym(a,*g) for a in P]) for g in G)
def shapes():
    T={((0,0),)}
    for n in range(2,6):
        T={canon(P+(add(x,d),)) for P in T for x in P for d in moves if add(x,d) not in P}
        assert len(T)==(0,1,1,3,7,22)[n]
    return sorted(T)

ref=[(6,0)]*5+[(8,0)]*4+[(10,0)]+[(6,2)]*5+[(5,3)]*2+[(5,5)]*3+[(8,2)]*2
@lru_cache(None)
def h(v):
    return sum(abs(det(v,sym(w,*g))) for w in ref for g in G)
S=sum(h(w) for w in ref)

def least(P,p):
    # For each end q minimize twice signed area of path closed by chord, minus steps.
    out={}
    def dfs(path,b):
        q=path[-1]
        out[q]=min(out.get(q,10**9),b+det(q,p)-(len(path)-1))
        for d in moves:
            u=add(q,d)
            if u in P and u not in path:
                dfs(path+(u,),b+det(q,u))
    dfs((p,),0)
    return out

def options(P):
    yield 0,0 # not visited
    for p in P:
        for q,b in least(P,p).items():
            v=sub(q,p)
            for i in moves:
                if sub(p,i) in P: continue
                for j in moves:
                    if add(q,j) in P: continue
                    w=add(add(v,v),add(i,j))
                    c=4*(b-1)+2*det(i,v)+2*det(v,j)+det(i,j)
                    yield h(w),c

def pareto(P):
    best=-10**12
    for a,b in sorted(set(P),reverse=True):
        if b>best:
            yield a,b
            best=b

if __name__=='__main__':
    states=[(0,0)]
    for P in shapes():
        loc=list(pareto(options(P)))
        states=list(pareto((s+x,c+y) for s,c in states for x,y in loc))
    # J=number of interior lattice points. J <= 1 + H^2/(384*S) + C/8.
    z,H,C=max((H*H+(384+48*C)*S,H,C) for H,C in states)
    print("S, H, C:",S,H,C)
    print("rational upper:",Fraction(z,384*S))
    print("upper bound:",z//(384*S))
    assert (S,H,C)==(241496,241864,-225) and z//(384*S)==603

