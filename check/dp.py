# Independent count of |S_2(a,n)| by dynamic programming over elements (no generating functions).
# State while scanning positions a..n: (blocks used so far, min of current block, size of current block).
from functools import lru_cache
import sys
sys.path.insert(0,'.')
def count(a,n):
    # ways[(d,m,c)] : d blocks opened, current block has min m and c elements, last chosen element = current pos
    ways={(1,a,1):1}
    res=0
    for pos in range(a+1,n+1):
        new={}
        # option: skip pos (not for pos==n) -> states unchanged; option: take pos
        for (d,m,c),w in ways.items():
            if c<m: st=(d,m,c+1)
            else: st=(d+1,pos,1)
            if st[0]<=a:
                new[st]=new.get(st,0)+w
        if pos==n:
            return sum(new.values())
        for k,w in ways.items(): new[k]=new.get(k,0)+w
        ways=new
    return sum(ways.values())  # n==a
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'brute.py')).read().split("# literal definition vs greedy")[0].replace("N=40","N=100"))
for a in (2,3,4,5):
    g=G(a); top=95
    d=[count(a,n) for n in range(a,top+1)]; f=[int(g[n]) for n in range(a,top+1)]
    print("a=%d DP==formula for n<=%d:"%(a,top), d==f, " first n with count != 2^(n-a-1):", next((n for n in range(a+1,top+1) if count(a,n)!=2**(n-a-1)),None))
# Kim's Theorem 1.5: |S_2(2,n+4)| = 1 + T_n, T_n = sum_{i=0..n} F_{i+1} F_{n+2-i}
F=[0,1]
while len(F)<120: F.append(F[-1]+F[-2])
g2=G(2)
print("Kim Thm 1.5 from formula:", all(int(g2[n+4])==1+sum(F[i+1]*F[n+2-i] for i in range(n+1)) for n in range(0,90)))
