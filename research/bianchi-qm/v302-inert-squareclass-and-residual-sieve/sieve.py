"""Only pinned sources; print counts and digest of derived negative certificates."""
import argparse, hashlib, json, math
from pathlib import Path
from sympy import isprime, kronecker_symbol, factorint
FILES=[(-31,'newforms.31.1-5120','e8184ca38685d359c49a0d0cbdd11a3147bdd66e'),
       (-59,'newforms.59.1-1200','d7671c68684f482533ed52b51b9911aac419aa80'),
       (-408,'newforms.102.1-100','78b3dc62c3c7d65cca17cd990581f125bd557913')]
def oddmask(n):
    if not n:return None
    return tuple(p for p,e in sorted(factorint(abs(n)).items()) if p!=2 and e%2)
def fullmask(n):
    if not n:return None
    return tuple(p for p,e in sorted(factorint(abs(n)).items()) if e%2)
def order(D):
    L=[]
    for p in range(2,3001):
        if not isprime(p):continue
        c=kronecker_symbol(D,p)
        L.extend([(p,p,1)]*2 if c==1 else [(p,p,1)] if c==0 else [(p*p,p,2)])
    return sorted(L)[:100]
def run(D,fn,sha,root,odd_only=False):
    raw=(root/fn).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    L=order(D)
    inert=[(i,p) for i,(q,p,f) in enumerate(L) if f==2]
    pairs=[(i,i+1,L[i][1]) for i in range(len(L)-1) if L[i][0]==L[i+1][0]]
    tot=zeros=weak=strong=full=resid=single_zero_abs=split_bad=extra=earlier=extrares=earlierres=0
    certificates=[]; residual_certificates=[]; extra_residual_examples=[]; single_zero_examples=[]
    for line in raw.decode().splitlines():
        words=line.split()
        if not words or words[-2]!='x':continue
        tag='-'.join(words[:3]);N=int(words[1].split('.')[0]);a=json.loads(words[-1]);tot+=1
        probes=[(i,p,a[i]) for i,p in inert if (not odd_only or p!=2) and i<len(a) and N%p]
        assert all(abs(t)<=2*p for _,p,t in probes)
        zeros+=sum(t==0 for _,p,t in probes)>=2
        split_failure=next((j for i,j,p in pairs if j<len(a) and N%p and a[i]**2!=a[j]**2),None)
        split_bad+=split_failure is not None
        abs_cache={}
        def abs_irred_witness(ell):
            if ell==2:return None
            if ell in abs_cache:return abs_cache[ell]
            v={}
            for j,(q,p,f) in enumerate(L[:len(a)]):
                if p==ell or N%p==0 or D%p==0:continue
                dis=(a[j]*a[j]-4*q)%ell
                if dis==0:continue
                s=pow(dis,(ell-1)//2,ell)
                assert s in (1,ell-1)
                v[s]=(j+1,p,q,a[j],dis)
                if len(v)==2:
                    abs_cache[ell]=[v[1],v[ell-1]]
                    return abs_cache[ell]
            abs_cache[ell]=None
            return None
        for i,p,t in probes:
            if p!=2 and t==0 and abs_irred_witness(p):
                single_zero_abs+=1
                if len(single_zero_examples)<3:single_zero_examples.append((tag,p,abs_irred_witness(p)))
                break
        # Refine the full square-class intersection by requiring residual geometric
        # reducibility at every odd prime in the common support.
        cr=None; cr_index=None; usedr=[];max_used=-1
        for i,p,t in probes:
            A,B=fullmask(2*p+t),fullmask(2*p-t)
            if A is None or B is None:continue
            opts=set([A,B]);cr=opts if cr is None else cr&opts
            usedr.append((p,t,A,B))
            max_used=max(max_used,i)
            newcr=set()
            for m in cr:
                ww=[]
                for ell in m:
                    if ell==2:continue
                    w=abs_irred_witness(ell)
                    if w:ww.append(max(v[0]-1 for v in w))
                if ww:max_used=max(max_used,min(ww))
                else:newcr.add(m)
            cr=newcr
            if not cr:
                cr_index=max_used
                residual_certificates.append((tag,usedr,max_used+1));resid+=1;extrares+=split_failure is None;earlierres+=split_failure is None or cr_index<split_failure
                if len(extra_residual_examples)<10 and (split_failure is None or cr_index<split_failure):
                    extra_residual_examples.append((tag,usedr,abs_cache))
                break

        for mode in ("weak","strong","full"):
            common=None;used=[]
            for i,p,t in probes:
                f=fullmask if mode=="full" else oddmask
                A,B=f(2*p+t),f(2*p-t)
                if A is None or B is None or mode=="weak" and (() in (A,B)):continue
                common={A,B} if common is None else common&{A,B}
                used.append((p,t,A,B))
                if not common:
                    if mode=="weak":weak+=1
                    elif mode=="strong":strong+=1
                    else:
                        full+=1;extra+=split_failure is None;earlier+=split_failure is None or i<split_failure
                        certificates.append((tag,used))
                    break
    digest=hashlib.sha256(json.dumps(certificates,separators=(',',':')).encode()).hexdigest()
    assert len(certificates)==full
    rdigest=hashlib.sha256(json.dumps(residual_certificates,separators=(',',':')).encode()).hexdigest()
    print(dict(D=D,source_blob=sha,rows=tot,inert_indices=[(i+1,p) for i,p in inert],two_zero=zeros,weak_negative=weak,strong_negative=strong,full_negative=full,residual_refined_negative=resid,single_inert_zero_abs_irred=single_zero_abs,extra_refined_over_split=extrares,earlier_refined=earlierres,split_negative=split_bad,additional_over_split=extra,earlier=earlier,digest=digest,residual_digest=rdigest))
    print('Sample',certificates[:2]);print('Earlier after residual refinement',extra_residual_examples);print('Single inert-zero with irreducibility',single_zero_examples)
    return tot,weak,strong,full,resid,single_zero_abs,split_bad,extra,earlier,extrares,earlierres
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source_dir',type=Path)
    p.add_argument('--odd-only',action='store_true')
    args=p.parse_args()
    results=[run(*cfg,args.source_dir,args.odd_only) for cfg in FILES]
    print('TOTAL',tuple(map(sum,zip(*results))))
