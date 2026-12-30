// D10 generic BG factor verification in Z[b,c,h,X] modulo the cubic-root identities.
const one = new Map([["0,0,0,0",1n]]),term=i=>{let e=[0,0,0,0];e[i]=1;return new Map([[e.join(","),1n]])};
const add=(...ps)=>{let o=new Map;for(const p of ps)for(const[k,v]of p)o.set(k,(o.get(k)||0n)+v);return new Map([...o].filter(([k,v])=>v!==0n))};
const scl=(p,n)=>new Map([...p].map(([k,v])=>[k,v*BigInt(n)]));const sub=(a,b)=>add(a,scl(b,-1));const mul=(...ps)=>ps.reduce((a,b)=>{let o=new Map;for(const[i,v]of a)for(const[j,w]of b){let e=i.split(",").map(Number).map((n,k)=>n+Number(j.split(",")[k])),k=e.join(",");o.set(k,(o.get(k)||0n)+v*w)}return new Map([...o].filter(([k,v])=>v!==0n))},one);const cst=n=>scl(one,n),[b,c,h,X]=[0,1,2,3].map(term),ex=(a,n)=>Array(n).fill(a).reduce((s,a)=>mul(s,a),one);
const H=ex(h,2),tau=add(scl(H,5),cst(2)),s1=sub(tau,cst(9)),s2=add(cst(27),scl(tau,2)),s3=sub(tau,cst(27)),d=sub(sub(s1,b),c);
const t=sub(H,cst(5)),N=add(H,scl(h,2),cst(-10)),A=scl(mul(t,N),4);
const rc=add(mul(sub(s1,b),c),scl(s2,-1),mul(s1,b),scl(mul(b,b),-1)),rb=add(mul(s1,b,b),scl(mul(s2,b),-1),s3);
function red(p){let o=new Map;for(const[k,v]of p){let[i,j,l,x]=k.split(",").map(Number);if(j>=2){const q=new Map([[`${i},${j-2},${l},${x}`,v]]);o=add(o,red(mul(q,rc)))}else if(i>=3){const q=new Map([[`${i-3},${j},${l},${x}`,v]]);o=add(o,red(mul(q,rb)))}else{o=add(o,new Map([[k,v]]))}}return o}
const B=q=>add(mul(sub(H,cst(6)),q,q),scl(mul(sub(H,cst(2)),sub(scl(H,5),cst(28)),q),-1),mul(t,add(scl(H,5),scl(h,-16),cst(10))));
const C=q=>add(scl(mul(sub(h,cst(2)),q,q),-2),scl(mul(add(scl(ex(h,3),5),scl(H,-10),scl(h,-8),cst(12)),q),2),scl(mul(sub(h,cst(2)),add(scl(H,5),scl(h,-18),cst(15))),-2));
const D=q=>red(sub(mul(B(q),B(q)),scl(mul(A,C(q)),4)));const R=(q,r)=>red(sub(mul(sub(B(q),B(r)),sub(B(q),B(r))),add(D(q),D(r))));
const Db=D(b),Dc=D(c),Dd=D(d),Rbc=R(b,c),Rcd=R(c,d),Rdb=R(d,b);
const q=r=>add(mul(A,X,X),mul(B(r),X),C(r));
const F=add(scl(add(H,scl(h,-2),cst(-10)),-1),scl(mul(t,sub(scl(h,3),cst(4)),X),-4),scl(mul(t,add(scl(H,-3),scl(h,2),cst(-2)),ex(X,2)),15),scl(mul(ex(t,2),h,ex(X,3)),-40),scl(mul(ex(t,2),add(scl(H,3),scl(h,2),cst(2)),ex(X,4)),15),scl(mul(ex(t,3),add(scl(h,3),cst(4)),ex(X,5)),-4),mul(ex(t,3),N,ex(X,6)));
const char=add(ex(d,2),mul(sub(cst(6),tau),d),scl(tau,5),cst(-7));
const checks=[red(sub(mul(q(b),q(c),q(d)),scl(mul(N,N,F),64))),red(sub(scl(mul(sub(tau,cst(2)),Db,Dc),32),mul(char,Rbc,Rbc))),red(sub(mul(Db,Dc,Dd),scl(mul(ex(t,3),ex(N,4)),83886080))),red(sub(mul(Rbc,Rcd,Rdb),scl(mul(H,ex(t,3),ex(N,4)),1677721600)))];
if(checks.some(x=>x.size))throw Error("identity failure");console.log("All four D10 polynomial identities verified.");
