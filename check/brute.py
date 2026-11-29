# Second-order Schreier sets: brute force vs closed-form generating function
#   G_a(x) = sum_n |S_2(a,n)| x^n = (1-x) (x^a - Phi^a(x)^a) / (1-2x),  Phi(u) = u^2/(1-u)
from itertools import combinations
from fractions import Fraction
import sys
sys.setrecursionlimit(10000)
def is_S1(Y): return len(Y)<=min(Y)
def is_S2(X):
    X=sorted(X); d=0; i=0
    while i<len(X):
        i+=X[i]; d+=1          # greedy: a block starting at m takes up to m elements
    return d<=X[0]
def is_S2_def(X):              # literal definition, tiny cases only: union of <= min X Schreier sets
    X=sorted(X); k=X[0]; n=len(X)
    # some partition into <= k consecutive?? no: arbitrary subsets. assign each element a label in [k]
    from itertools import product
    for lab in product(range(k),repeat=n):
        ok=True
        for c in range(k):
            Y=[X[i] for i in range(n) if lab[i]==c]
            if Y and not is_S1(Y): ok=False;break
        if ok: return True
    return False
def brute(a,n):
    if n==a: return 1 if is_S2([a]) else 0
    c=0; mid=list(range(a+1,n))
    for r in range(len(mid)+1):
        for S in combinations(mid,r):
            if is_S2([a,*S,n]): c+=1
    return c
# series arithmetic mod x^N
N=40
def mul(p,q):
    r=[0]*N
    for i,a in enumerate(p):
        if a:
            for j,b in enumerate(q):
                if i+j>=N: break
                r[i+j]+=a*b
    return r
def inv(p):
    r=[Fraction(0)]*N; r[0]=Fraction(1)/p[0]
    for n in range(1,N):
        r[n]=-sum(p[k]*r[n-k] for k in range(1,n+1))/p[0]
    return r
def sub(p,q): return [a-b for a,b in zip(p,q)]
X=[Fraction(0)]*N; X[1]=Fraction(1); ONE=[Fraction(0)]*N; ONE[0]=Fraction(1)
def Phi(u): return mul(mul(u,u),inv(sub(ONE,u)))
def powr(u,k):
    r=ONE
    for _ in range(k): r=mul(r,u)
    return r
def G(a):
    u=X
    for _ in range(a): u=Phi(u)
    num=mul(sub(ONE,X),sub(powr(X,a),powr(u,a)))
    return mul(num,inv(sub(ONE,[Fraction(2)*c for c in X])))
# literal definition vs greedy on tiny sets
ok=True
for n in range(1,10):
    for r in range(1,n+1):
        for S in combinations(range(1,n+1),r):
            if min(S)<=3 and len(S)<=7 and is_S2(S)!=is_S2_def(S): ok=False; print("MISMATCH",S)
print("greedy == definition (min<=3, small sets):",ok)
for a in (1,2,3,4,5):
    g=G(a); top=min(N-1, 22 if a<=3 else 24)
    b=[brute(a,n) for n in range(a,top+1)]
    f=[int(g[n]) for n in range(a,top+1)]
    print("a=%d"%a, "match" if b==f else "DIFF", b[:16])
print("a=3 formula terms n=3..39:",[int(c) for c in G(3)[3:]])
