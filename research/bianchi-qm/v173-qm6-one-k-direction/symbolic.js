// Exact polynomial product/remainder check for generic Baba–Granath discriminant 6 factors.
// Ring Z[b,c,h,X]; c^2=6−b²−bc; b³=6b+3h. Monic relatively-prime leading monomials.
const one=new Map([["0,0,0,0",1n]]),term=i=>{let e=[0,0,0,0];e[i]=1;return new Map([[e.join(","),1n]])};
const add=(...ps)=>{let o=new Map;for(const p of ps)for(const[k,v]of p)o.set(k,(o.get(k)||0n)+v);return new Map([...o].filter(([k,v])=>v!==0n))};
const scl=(p,n)=>new Map([...p].map(([k,v])=>[k,v*BigInt(n)]));const sub=(a,b)=>add(a,scl(b,-1));const mul=(...ps)=>ps.reduce((a,b)=>{let o=new Map;for(const[i,v]of a)for(const[j,w]of b){let e=i.split(",").map(Number).map((n,k)=>n+Number(j.split(",")[k])),k=e.join(",");o.set(k,(o.get(k)||0n)+v*w)}return new Map([...o].filter(([k,v])=>v!==0n))},one);const cst=n=>scl(one,n),[b,c,h,X]=[0,1,2,3].map(term),ex=(a,n)=>Array(n).fill(a).reduce((s,a)=>mul(s,a),one);
function red(p){let o=new Map;for(const[k,v]of p){let[i,j,l,x]=k.split(",").map(Number);if(j>=2){const q=new Map([[`${i},${j-2},${l},${x}`,v]]);o=add(o,red(mul(q,add(cst(6),scl(mul(b,b),-1),scl(mul(b,c),-1)))))}else if(i>=3){const q=new Map([[`${i-3},${j},${l},${x}`,v]]);o=add(o,red(mul(q,add(scl(b,6),scl(h,3)))))}else{o=add(o,new Map([[k,v]]))}}return o}
const d=scl(add(b,c),-1),t=sub(scl(mul(h,h),9),cst(32)),n=sub(scl(h,3),cst(4));const B=q=>add(scl(mul(h,q,q),-12),scl(q,32),scl(mul(h,h),18),scl(h,48),cst(-64)),C=q=>mul(t,add(scl(mul(q,q),4),scl(q,-8),scl(h,-3),cst(-4)));const D=q=>red(sub(mul(B(q),B(q)),scl(mul(n,C(q)),4)));const R=(q,r)=>red(sub(mul(sub(B(q),B(r)),sub(B(q),B(r))),add(D(q),D(r))));
const Db=D(b),Dc=D(c),Dd=D(d),Rbc=R(b,c),Rcd=R(c,d),Rdb=R(d,b);
const q=r=>add(mul(n,X,X),mul(B(r),X),C(r));
const F=add(mul(n,ex(X,6)),scl(mul(t,ex(X,5)),6),scl(mul(t,add(cst(28),scl(h,9)),ex(X,4)),3),scl(mul(t,t,ex(X,3)),-4),scl(mul(t,t,sub(cst(28),scl(h,9)),ex(X,2)),3),scl(mul(ex(t,3),X),6),scl(mul(ex(t,3),add(cst(4),scl(h,3))),-1));
const check=[red(sub(mul(q(b),q(c),q(d)),mul(n,n,F))),red(sub(scl(mul(h,Db,Dc),4),mul(add(h,scl(d,2)),Rbc,Rbc))),red(add(mul(Rbc,Rcd,Rdb),scl(mul(Db,Dc,Dd),8)))];
if(check.some(x=>x.size))throw Error("polynomial identity failed");
console.log("Three generic factor and cross-ratio polynomial identities verified.");
