"""Upper bound by six-sector area losses (Python 3, standard library).
Run in this directory: python3 -B sector_ub.py
Optional: python3 -B sector_ub.py --json   (machine-readable DP data).
The existing midpoint_ub.py supplies only lattice/shape/path helpers.
"""
import json
import sys
from midpoint_ub import add,sub,det,moves,sym,least,shapes

def stats(w,i,j,c):
    # l=a+b, m=min(a,b) in the sector of w.  Direction numbers are mod 6.
    x,y=w
    z=(abs(x),abs(y),abs(x+y))
    l,m=max(z),min(z)
    r=(j-i)%6
    normal=(r==0 and m%2==0) or (
        r==1 and m%2==1 and min(sym(w,(-i)%6,0))>0)
    return l,m,c-m*(l-2*m),r,int(not normal)

def options(P):
    yield 0,0,0,0,0 # skip this piece
    for p in P:
        for q,b in least(P,p).items(): # b=min(t-k) for the given endpoints
            v=sub(q,p)
            for i,u in enumerate(moves):
                if sub(p,u) in P: continue
                for j,z in enumerate(moves):
                    if add(q,z) in P: continue
                    w=add(add(v,v),add(u,z))
                    c=4*(b-1)+2*det(u,v)+2*det(v,z)+det(u,z)
                    yield stats(w,i,j,c)

def put(d,k,v):
    if k not in d or v>d[k]:
        d[k]=v

def local(P):
    # Enumerate both orientations explicitly. Rotations cancel in stats.
    U=set(options(P))
    assert U==set(options(tuple((y,x) for x,y in P)))
    d={}
    for l,m,b,r,e in U:
        put(d,(l,m,r,e),b)
    return sorted((l,m,b,r,e) for (l,m,r,e),b in d.items())

def run():
    pieces=shapes()
    opts=[local(P) for P in pieces]
    limits=[max(x[0] for x in A) for A in opts]
    Lmax=sum(limits)
    assert Lmax==178

    # Include all skipped pieces and all lengths, first forgetting turns.
    D={(0,0):0}
    for A in opts:
        a={}
        for l,m,b,r,e in A: put(a,(l,m),b)
        d={}
        for (L,M),B in D.items():
            for (l,m),b in a.items():
                put(d,(L+l,M+m),B+b)
        D=d
    short=max((48+L*L-M*M+6*B,L,M,B) for (L,M),B in D.items() if L<Lmax)
    assert short==(28595,177,32,-293)

    # If L=Lmax, each individual length must be maximal.
    T={(0,0,0):0}
    for A,lim in zip(opts,limits):
        d={}
        for (M,R,E),B in T.items():
            for l,m,b,r,e in A:
                if l==lim: put(d,(M+m,(R+r)%12,E|e),B+b)
        T=d
    rows=[]
    for (M,R,E),B in sorted(T.items()):
        if R%6: continue # the directed connectors form a closed walk
        score=48+Lmax**2-M*M+6*B
        # In a normal assignment with R=6 mod 12 each sector load is odd.
        # For M=36 this forces at least 6 units of additional double-area loss.
        extra=36 if (M,R,E)==(36,6,0) else 0
        rows.append([M,R,E,B,score,extra,score-extra])
    survivors=[x for x in rows if x[4]>=48*599]
    assert survivors==[[36,6,0,-278,28768,36,28732]]
    bound=max(short[0],max(r[-1] for r in rows))
    assert bound==28732 and bound//48==598
    if '--json' in sys.argv:
        print(json.dumps(dict(shapes=pieces,local_keys='l,m,b,r,e',local=opts,
                              length_limits=limits,short_keys='score,L,M,B',
                              short=short,long_keys='M,R,E,B,score,extra,final',
                              long=rows,max_score=bound,denominator=48)))
    else:
        print('short: score,L,M,B',short,'states',len(D))
        print('long: L =',Lmax,'states',len(T))
        print('survivors: M,R,E,B,score,extra,final',survivors)
        print('upper:',bound,'/48; integer upper =',bound//48)

if __name__=='__main__': run()

