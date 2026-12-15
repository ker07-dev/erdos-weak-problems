import math
def v2(x): return (x & -x).bit_length()-1 if x else 0
PRIMES=[3,5,7,11,13,17,19,23,29,31,37]
PAIRS=[(p,q) for p in PRIMES for q in PRIMES if p<q]
PAIRS.sort(key=lambda pr:-( (pr[0]*pr[1])//(pr[0]+pr[1]-1) ))  # densest-first approx

def nth_multiple(n,p,q):  # M = the n-th p-or-q multiple (counting x>=2)
    # f(M)= #{x in [2,M]: p|x or q|x}; increment points = p-or-q multiples
    cnt=0; M=1
    while cnt<n:
        M+=1
        if M%p==0 or M%q==0: cnt+=1
    return M

def valid_shifts(M,p,q):
    # clone_p=True: t=0 mod p^{K+1}, s of q-class at s=r mod q; need ov_F = floor(M/pq)
    # overlap class: s%p==0 and s%q==r -> CRT; count elements <=M; compare floor(M/(p*q))
    out=[]
    Kq=int(math.log(M,q))
    for r in range(1,q):
        # count s<=M with s%p==0 and s%q==r
        ov=0; s=0
        # iterate CRT class: solve s = p*i, p*i%q==r
        # brute over multiples of p
        i=0
        while p*i<=M:
            if (p*i)%q==r and p*i>=1: ov+=1 if p*i>=1 else 0
            i+=1
        # note s=0 counts p*i=0 -> exclude s>=1
        ov-=1 if (0%q==r) else 0
        if ov==M//(p*q): out.append(r)
    return out

def cert_row(n,p,q,cmax=96,full=False):
    M=nth_multiple(n,p,q)
    # branch: clone-p/shift-q needs q|M ; clone-q/shift-p needs p|M
    branches=[]
    if M%q==0: branches.append((p,q))     # clone p, shift q
    if M%p==0: branches.append((q,p))     # clone q, shift p
    J=int(math.log(M,2))+2; cmax_full=2**J-M-1
    e2=sum(v2(x) for x in range(2,M+1) if x%p==0 or x%q==0)
    best=None
    for (cp,sp) in branches:   # cp=clone prime, sp=shift prime
        for r in valid_shifts(M,cp,sp):
            # S_F positions
            SF=[s for s in range(1,M+1) if s%cp==0 or s%sp==r]
            if len(SF)!=n: continue
            lim = cmax_full if full else min(cmax, cmax_full)
            gaps=[]
            for c in range(0,lim+1):
                g=e2-sum(v2(c+s) for s in SF)
                if g>=1: gaps.append((c,g))
            if gaps:
                # prefer smallest c
                c,g=gaps[0]
                if best is None or c<best[2]: best=(cp,sp,r,g,c,M,J,len(gaps),lim+1)
    return best

print("=== SWEEP: first-hit pair per n (battery convention, c<=96), n=8..150 + spots ===")
stretch={}
sp=[]
for n in list(range(8,151))+[200,500,1000,2000]:
    b=None
    for (p,q) in PAIRS:
        b=cert_row(n,p,q,cmax=96)
        if b: break
    if b is None:
        # retry with full c-lattice
        for (p,q) in PAIRS:
            b=cert_row(n,p,q,full=True)
            if b: break
    key=(b[0],b[1],b[2],b[4]) if b else None   # (clone,shift,r,c)
    stretch.setdefault(key,[]).append(n)
    sp.append((n,b))
fails=[n for n,b in sp if b is None]
print("rows:",len(sp)," fails:",len(fails), fails[:20])
for n,b in sp[:16]:
    print(n, "->", ("clone-%d/shift-%d r=%d c=%d gap=%d M=%d J=%d goodc=%d/%d"%(b[0],b[1],b[2],b[4],b[3],b[5],b[6],b[7],b[8])) if b else "NONE")
print("spots:", [(n, (b[0],b[1],b[2],b[4],b[3]) if b else None) for n,b in sp if n>=200])

print("=== STRETCH TABLE: fixed (pair,r,c) certificates covering n-runs ===")
for k,v in sorted(stretch.items(), key=lambda kv:-len(kv[1])):
    if len(v)>=2: print(k, "-> n in", v if len(v)<25 else (v[:8]+["..."]+v[-3:]))
print("=== good-c density + lattice stats on front rows (full c-lattice) ===")
for n in [8,9,10,11,12,13,14,15,20]:
    for (p,q) in PAIRS[:4]:
        b=cert_row(n,p,q,full=True)
        if b:
            M=b[5]; e2=sum(v2(x) for x in range(2,M+1) if x%p==0 or x%q==0)
            SF=[s for s in range(1,M+1) if (s%b[0]==0 or s%b[1]==b[2])]
            gs=[e2-sum(v2(c+s) for s in SF) for c in range(0,2**int(math.log(M,2))+2-M)]
            print("n=%d pair(%d,%d) r=%d  M=%d  mean(gap)=%.2f  max=%d  #good=%d/%d  c*=%d"%(
                n,b[0],b[1],b[2],M,sum(gs)/len(gs),max(gs),sum(1 for g in gs if g>=1),len(gs),gs.index(max(gs))))
            break
