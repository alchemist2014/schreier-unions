# Two-parameter version: sets with min a, max n that are unions of at most k Schreier sets.
# Claim: G_{a,k}(x) = (1-x) (x^a - Phi^k(x)^a) / (1-2x).   (k = a is the second-order Schreier family.)
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'brute.py')).read().split("# literal definition vs greedy")[0].replace("N=40","N=70"))
def count(a,k,n):
    ways={(1,a,1):1}
    if n==a: return 1
    for pos in range(a+1,n+1):
        new={}
        for (d,m,c),w in ways.items():
            st=(d,m,c+1) if c<m else (d+1,pos,1)
            if st[0]<=k: new[st]=new.get(st,0)+w
        if pos==n: return sum(new.values())
        for key,w in ways.items(): new[key]=new.get(key,0)+w
        ways=new
def Gak(a,k):
    u=X
    for _ in range(k): u=Phi(u)
    return mul(mul(sub(ONE,X),sub(powr(X,a),powr(u,a))),inv(sub(ONE,[Fraction(2)*c for c in X])))
ok=True
for a in range(1,7):
    for k in range(1,6):
        g=Gak(a,k)
        ok&=all(count(a,k,n)==int(g[n]) for n in range(a,66))
print("G_{a,k} formula == DP for 1<=a<=6, 1<=k<=5, n<=65:",ok)
# all sets with max n that are unions of at most k Schreier sets (Beanland-Gorovoy-Hodor-Homza count):
for k in (1,2,3):
    tot=[sum(count(a,k,n) for a in range(1,n+1)) for n in range(1,16)]
    print("k=%d, max n=1..15:"%k,tot)
