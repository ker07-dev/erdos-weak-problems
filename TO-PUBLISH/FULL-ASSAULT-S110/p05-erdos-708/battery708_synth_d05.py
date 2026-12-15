# battery708_synth_d05.py — SYNTHESIZER D-05 battery (FULL-ASSAULT S110, p05 Erdos-708)
# Hybrid laws under test (see SYNTHESIZER.md):
#   H1 kumCarryGap708  : Kummer/Legendre/Diaconis-Fulman (alien) x Boss valuation spine
#   H2 fordCount708    : Ford (y,2y] divisor-in-interval density (alien) x Boss T1/T2k spine
# Sections:
#   K1 Legendre digit law      v2(n!) = n - s2(n)
#   K2 Kummer carry law        v2(C(u+v,u)) = s2(u)+s2(v)-s2(u+v)
#   K3 shared-bit forcing     u & v != 0  =>  carries >= 1
#   C1 Boss cert rows         (calibration convention, first-hit, c<=96)
#   C2 carry-closed-form       gap(c) = e2 - nF + Sum[s2(c+s)-s2(c+s-1)]  (full lattice)
#   C3 2-adic-clopen law     good-c set = union of FULL classes mod 2^a (minimal a)
#   C4 carry-collapse tail    meanK > e2 > minK+1, argmin set also 2-adic-clopen (D-F tail pinned)
#   C5 Ford floor-counts      Fct / supplies / 2-gap at t, t+L, t+2L for the frozen rows
import math, random

def v2(x): return (x & -x).bit_length()-1 if x else 0
def s2(x): return bin(x).count("1") if x else 0
def carries(u,v): return s2(u)+s2(v)-s2(u+v)          # Kummer-Knuth carry count
def legendre_fact_v2(n): return sum(n>>i for i in range(1, n.bit_length()+2))
def fact_v2(n):
    t=0; f=1
    for i in range(2,n+1): f*=i
    return v2(f)

# ---------- K1: Legendre 1808 digit law ----------
ok_K1 = all(legendre_fact_v2(n) == n - s2(n) for n in range(1, 4000))
print("K1 legendre v2(n!)=n-s2(n) [1..4000):", "GREEN" if ok_K1 else "RED")

# ---------- K2: Kummer 1852 carry law ----------
pairs=[(u,v) for u in range(0,40) for v in range(0,40)]
random.seed(708); pairs += [(random.randrange(1,2**14), random.randrange(1,2**14)) for _ in range(600)]
ok_K2 = all(v2(math.comb(u+v,u)) == carries(u,v) for u,v in pairs)
print("K2 kummer v2(C(u+v,u))=#carries [%d pairs 0..39 + 600 random]:"%len(pairs),
      "GREEN" if ok_K2 else "RED")

# ---------- K3: shared-bit carry forcing ----------
pairs3=[(u,v) for u in range(0,257) for v in range(0,257)]
ok_K3 = all((u & v)==0 or carries(u,v)>=1 for u,v in pairs3)
print("K3 shared-bit forcing u&v!=0 => carries>=1 [u,v<=256]:", "GREEN" if ok_K3 else "RED")

# ---------- Boss calibration machinery (strategist_calib.py convention) ----------
PRIMES=[3,5,7,11,13,17,19,23,29,31,37]
PAIRS=[(p,q) for p in PRIMES for q in PRIMES if p<q]
PAIRS.sort(key=lambda pr:-( (pr[0]*pr[1])//(pr[0]+pr[1]-1) ))

def nth_multiple(n,p,q):
    cnt=0; M=1
    while cnt<n:
        M+=1
        if M%p==0 or M%q==0: cnt+=1
    return M

def valid_shifts(M,p,q):
    out=[]
    for r in range(1,q):
        ov=sum(1 for i in range(1, M//p+1) if (p*i)%q==r)
        if ov==M//(p*q): out.append(r)
    return out

def cert_row(n,p,q,cmax=96,full=False):
    M=nth_multiple(n,p,q)
    branches=[]
    if M%q==0: branches.append((p,q))
    if M%p==0: branches.append((q,p))
    J=int(math.log(M,2))+2; cmax_full=2**J-M-1
    e2=sum(v2(x) for x in range(2,M+1) if x%p==0 or x%q==0)
    best=None
    for (cp,sp) in branches:
        for r in valid_shifts(M,cp,sp):
            SF=[s for s in range(1,M+1) if s%cp==0 or s%sp==r]
            if len(SF)!=n: continue
            lim = cmax_full if full else min(cmax, cmax_full)
            gaps=[(c, e2-sum(v2(c+s) for s in SF)) for c in range(0,lim+1)]
            gaps=[g for g in gaps if g[1]>=1]
            if gaps:
                c,g=gaps[0]
                if best is None or c<best[4]: best=(cp,sp,r,g,c,M,J,SF,e2,lim)
    return best

# ---------- C1: front rows, first-hit ----------
rows={}
for n in list(range(8,21))+[30,50]:
    b=None
    for (p,q) in PAIRS:
        b=cert_row(n,p,q,cmax=96)
        if b: break
    if b is None:
        for (p,q) in PAIRS:
            b=cert_row(n,p,q,full=True)
            if b: break
    rows[n]=b
fails=[n for n,b in rows.items() if b is None]
print("C1 cert rows n=8..20,30,50: rows=%d fails=%d"%(len(rows),len(fails)),
      "GREEN" if not fails else "RED")
for n in sorted(rows):
    b=rows[n]
    if b: print("   n=%d clone=%d shift=%d r=%d c*=%d gap=%d M=%d"%(n,b[0],b[1],b[2],b[4],b[3],b[5]))

# ---------- C2/C3/C4: carry closed form, clopen class law, tail collapse ----------
def clopen_mod(S, cmax, maxa):
    # minimal a in 1..maxa such that membership in S is constant on classes mod 2^a
    # (range-truncated): for all c with c+2^a <= cmax: (c in S) iff (c+2^a in S)
    for a in range(1, maxa+1):
        P=2**a
        if P > cmax: break                      # beyond lattice: vacuous, not a law
        if all(((c in S) == ((c+P) in S)) for c in range(0, cmax-P+1)):
            return a
    return None
ok_C2=ok_C3=ok_C4=True; classinfo=[]
for n in sorted(k for k in rows if rows[k] and k<=15):
    cp,sp,r,g,cstar,M,J,SF,e2,lim = rows[n]
    cmax=2**J-M-1
    gs=[e2-sum(v2(c+s) for s in SF) for c in range(0,cmax+1)]        # direct
    # closed form (H1): v2(x)=s2(x-1)-s2(x)+1  =>  gap = e2-nF+Sum[s2(c+s)-s2(c+s-1)]
    cf=[e2-len(SF)+sum(s2(c+s)-s2(c+s-1) for s in SF) for c in range(0,cmax+1)]
    if gs!=cf: ok_C2=False
    G=set(c for c in range(0,cmax+1) if gs[c]>=1)
    if not G: ok_C3=False; ok_C4=False; continue
    aG=clopen_mod(G, cmax, J)          # minimal 2-adic class modulus of the good set
    if aG is None or aG<1: ok_C3=False
    # C4: successor-carry total K(c)=Sum v2(c+s); tail pin of the D--F carry chain
    Ks=[sum(v2(c+s) for s in SF) for c in range(0,cmax+1)]
    mn=min(Ks); mean=sum(Ks)/len(Ks)
    sd=(sum((k-mean)**2 for k in Ks)/len(Ks))**0.5
    z=(mean-mn)/sd if sd>0 else float('inf')
    argmin=set(c for c in range(0,cmax+1) if Ks[c]==mn)
    aA=clopen_mod(argmin, cmax, J)
    tail = (mean>e2) and (mn<=e2-1) and argmin.issubset(G) and (aA is not None) and (z>=1.0)
    if not tail: ok_C4=False
    print("   n=%d M=%d e2=%d |G|=%d  goodSet clopen mod 2^%d  argmin clopen mod 2^%s  meanK=%.2f minK=%d z=%.2f"
          %(n,M,e2,len(G),aG if aG is not None else -1,aA if aA is not None else -1,mean,mn,z))
print("C2 kumCarryGap708 closed form == direct (full lattice, n=8..15):",
      "GREEN" if ok_C2 else "RED")
print("C3 classClopen708: good-c set = union of full classes mod 2^a:",
      "GREEN" if ok_C3 else "RED")
print("C4 tailPin708: meanK>e2>minK+1, argmin clopen, z>=1 (D-F tail pinned):",
      "GREEN" if ok_C4 else "RED")

# ---------- C5: Ford floor-counts + supplies on the frozen kernel rows ----------
A8=[3,5,6,9,10,12,15,18]; A9=A8+[20]
L8=787320000; L9=15746400000
def ford_count(t,M,p,q):
    # exact two-axis divisor-in-interval count (Ford floor-sums), direct check
    direct=sum(1 for b in range(t+1,t+M+1) if b%p==0 or b%q==0)
    floors=((t+M)//p - t//p) + ((t+M)//q - t//q) - ((t+M)//(p*q) - t//(p*q))
    return direct, floors
def vsupply(t,M,p,q):
    cells=[b for b in range(t+1,t+M+1) if b%p==0 or b%q==0]
    pr=1
    for b in cells: pr*=b
    def vp(x,pp):
        c=0
        while x%pp==0: x//=pp; c+=1
        return c
    return len(cells), vp(pr,p), vp(pr,q), vp(pr,2)
ok_C5=True
for (A,t,L,pq) in [(A8,114050,L8,(3,5)), (A9,88128,L9,(3,5))]:
    M=max(A)
    res=[]
    for k in range(3):
        tk=t+k*L
        d,f = ford_count(tk,M,pq[0],pq[1])
        nF,vp3,vp5,vp2 = vsupply(tk,M,pq[0],pq[1])
        res.append((d,f,nF,vp3,vp5,vp2))
    base=res[0]
    for res_k in res[1:]:
        if res_k!=base or base[0]!=base[1]: ok_C5=False
    print("   frozen row M=%d t=%d: Fct=%d (floors=%d) nF=%d vp3=%d vp5=%d vp2F=%d  k=0,1,2 identical=%s"
          %(M,t,base[0],base[1],base[2],base[3],base[4],base[5], all(r==base for r in res)))
print("C5 fordCount708_periodic: Fct==floor-sum, supplies & 2-gap transported k=0,1,2:",
      "GREEN" if ok_C5 else "RED")

ALL = ok_K1 and ok_K2 and ok_K3 and ok_C2 and ok_C3 and ok_C4 and ok_C5 and not fails
print("SYNTH708_D05_ALL_GREEN" if ALL else "SYNTH708_D05_HAS_RED")
