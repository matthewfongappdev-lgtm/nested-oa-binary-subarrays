# Independent check of every table in the note, typed from the note itself.
T={3:(lambda k:[0,k,2*k,3*k,4*k,5*k+1,6*k+2,7*k+2],lambda k:[(6*k+1,8*k+2)],lambda k:5*k,lambda k:(2*k+1,2*k,6*k+1)),
7:(lambda k:[0,k,2*k,3*k+1,4*k+2,5*k+3,6*k+3,7*k+6],lambda k:[(3*k,7*k+4),(4*k+1,8*k+6),(5*k+2,7*k+3)],lambda k:7*k+5,lambda k:(2*k+1,3*k,7*k+2)),
9:(lambda k:[0,k,2*k,3*k,4*k,5*k+3,6*k+6,7*k+6],lambda k:[(6*k+3,8*k+8),(6*k+4,8*k+7),(6*k+5,8*k+6),(5*k,5*k+2)],lambda k:5*k+1,lambda k:(2*k+3,2*k,6*k+3)),
13:(lambda k:[0,k,2*k,3*k+2,4*k+3,5*k+6,6*k+9,7*k+9],lambda k:[(4*k+2,8*k+10),(6*k+6,8*k+12),(6*k+7,8*k+11),(3*k+1,5*k+4),(6*k+8,8*k+9),(5*k+3,5*k+5)],lambda k:3*k,lambda k:(k+1,k-3,3*k-1))}
O=lambda x,y:list(range(x,y+1,2))
Df={3:lambda k:([O(1,2*k-1),O(4*k+3,6*k+1),O(2*k+3,4*k+1),O(6*k+3,8*k+1)],[2*k+1]),
7:lambda k:([O(1,2*k-1),O(4*k+7,6*k+5),O(2*k+3,4*k+1),O(6*k+7,8*k+5)],[4*k+3,4*k+5,2*k+1]),
9:lambda k:([O(1,2*k-1),O(4*k+7,6*k+5),O(2*k+7,4*k+5),O(6*k+7,8*k+5)],[2*k+5,2*k+3,2*k+1,8*k+7]),
13:lambda k:([O(1,2*k-1),O(2*k+5,4*k+3),O(4*k+7,6*k+5),O(6*k+11,8*k+9)],[4*k+5,6*k+7,6*k+9,2*k+3,2*k+1,8*k+11])}
Sb={3:lambda k:(8*k+1,4*k,6*k,8*k+2,8*k+2,6*k+1),7:lambda k:(7*k+4,5*k+1,5*k+3,3*k+1,k-1,k),9:lambda k:(8*k+5,4*k,6*k+2,8*k+8,8*k+6,6*k+5),13:lambda k:(k+2,2*k-2,1,7*k+9,8*k+9,6*k+8)}
def full(f,s,a,b,c):
    assert sorted(f)==list(range(s)) and len({(f[t]-t)%s for t in range(s)})==s
    assert a%s and (b-c)%s and (f[b%s]-a-f[(c-a)%s])%s==0 and (f[c%s]-a-f[(b-a)%s])%s==0
seen=set()
for r in T:
    for k in range(3 if r==13 else 1,113):
        s=8*k+r; al=T[r][0](k); f={}
        odd=lambda x,y:(lambda d:d if d%2 else s-d)(abs(x-y))
        diffs,ex=Df[r](k)
        for (i,j),D in zip(((0,1),(2,7),(3,6),(4,5)),diffs):
            P=[(al[i]+n,al[j]+k-1-n) for n in range(k)]
            assert sorted(odd(*p) for p in P)==D
            for x,y in P: assert x not in f and y not in f; f[x]=y;f[y]=x
        assert [odd(*p) for p in T[r][1](k)]==ex
        for x,y in T[r][1](k): assert x not in f and y not in f; f[x]=y;f[y]=x
        z=T[r][2](k); assert z not in f; f[z]=z
        assert sorted(sum(diffs,[])+ex)==O(1,s-2)
        F=[f[t] for t in range(s)]; a,b,c=T[r][3](k); full(F,s,a,b,c)
        assert (F[b],(c-a)%s,F[(c-a)%s],F[c],(b-a)%s,F[(b-a)%s])==Sb[r](k); seen.add(s)
print('not covered:',[s for s in range(5,901,2) if s not in seen])
small={7:([(1,3),(2,6),(4,5)],(1,2,5)),13:([(1,2),(3,6),(4,9),(5,12),(7,11),(8,10)],(1,4,11)),
21:([(1,2),(3,5),(4,7),(6,14),(8,15),(9,20),(10,19),(11,16),(12,18),(13,17)],(1,9,11)),
29:([(1,2),(3,5),(4,7),(6,10),(8,16),(9,20),(11,21),(12,24),(13,28),(14,27),(15,22),(17,26),(18,23),(19,25)],(1,9,26))}
for s,(P,t) in small.items():
    F=list(range(s))
    for x,y in P:F[x]=y;F[y]=x
    full(F,s,*t)
full([0,2,4,7,1,8,5,3,6],9,3,1,8)
L=[list(map(int,w)) for w in '01234 10342 24013 32401 43120'.split()];I=range(5)
for n in I: assert len(set(L[n]))==5==len({L[x][n] for x in I})==len({(L[x][(x+n)%5]-x)%5 for x in I})
for g in(0,1):
    for x in(0,1):
        for y in(0,1): assert (g+L[(x-g)%5][(y-g)%5])%5==(g+x+y)%2
# s=5: orthomorphisms are affine
from itertools import permutations
for f in permutations(I):
    if len({(f[t]-t)%5 for t in I})==5: assert len({(f[(t+1)%5]-f[t])%5 for t in I})==1
# full definition check on whole arrays, small orders
def whole(f,s,a,b,c):
    inv={f[t]:t for t in range(s)}
    F=lambda x,y:(x+f[(y-x)%s])%s
    D=[(0,(inv[F(z,w)])%s,z,w) for z in range(s) for w in range(s)]
    from itertools import combinations
    for i,j,l in combinations(range(4),3): assert len({((r[j]-r[i])%s,(r[l]-r[i])%s) for r in D})==s*s
    dev={tuple((x+g)%s for x in r) for r in D for g in range(s)}
    A=(0,a%s);B=(b%s,c%s)
    R=[(i,j,k,l) for i in(0,1) for j in(0,1) for k in(0,1) for l in(0,1) if (A[i],B[j],A[k],B[l]) in dev]
    assert len(R)==8 and all(sum(r)%2==0 for r in R)
for r,k in((3,1),(7,1),(9,1),(3,2),(13,3)):
    s=8*k+r; al=T[r][0](k);F=list(range(s))
    for i,j in((0,1),(2,7),(3,6),(4,5)):
        for n in range(k):x,y=al[i]+n,al[j]+k-1-n;F[x]=y;F[y]=x
    for x,y in T[r][1](k):F[x]=y;F[y]=x
    whole(F,s,*T[r][3](k))
print('all checks passed')
