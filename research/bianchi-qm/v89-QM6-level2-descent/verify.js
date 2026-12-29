const assert=require("node:assert/strict");
// 1. Basic discriminant group and permutations of the two pentagons.
const pairs=[];for(let i=1;i<=6;i++)for(let j=i+1;j<=6;j++)pairs.push([i,j]);
const edge=(i,j)=>1<<(1+pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j)));
const star=i=>1|pairs.reduce((v,[a,b])=>v|((a===i||b===i)?edge(a,b):0),0);
let C=new Set([0]);for(let i=1;i<=6;i++)for(const v of [...C])C.add(v^star(i));assert.equal(C.size,32);
const cyc=L=>L.reduce((v,i,j)=>v^edge(i,L[(j+1)%L.length]),0);
const canon=v=>Math.min(...[...C].map(w=>v^w));
const t1=cyc([1,2,3,4,5]),t2=cyc([1,2,4,5,3]),c1=canon(t1),c2=canon(t2);
assert(c1!==c2&&c1!==0&&c2!==0);
const all=[];function perm(s,f=[]){if(!s.length){all.push(f);return}for(let i=0;i<s.length;i++)perm(s.filter((_,j)=>j!==i),[...f,s[i]])}
perm([1,2,3,4,5,6]);
const image=(v,p)=>pairs.reduce((x,[i,j])=>x^((v&edge(i,j))?edge(p[i-1],p[j-1]):0),v&1);
const st=all.filter(p=>{let a=canon(image(t1,p)),b=canon(image(t2,p));return (a===c1&&b===c2)||(a===c2&&b===c1)});
const order=p=>{let r=[1,2,3,4,5,6],n=0;do{r=r.map(i=>p[i-1]);n++}while(r.some((x,i)=>x!==i+1));return n}
let counts={};for(const p of st)counts[order(p)]=(counts[order(p)]||0)+1;
assert.equal(st.length,24);assert.deepEqual(counts,{"1":1,"2":9,"3":8,"4":6});
const sig=[2,3,1,6,4,5];assert(st.some(p=>String(p)===String(sig)));
console.log("stabilizer",st.length,counts,"pointwise",st.filter(p=>canon(image(t1,p))===c1).length);
// No nonzero isotropic element of the discriminant group of <-6,-6>.
for(let a=0;a<6;a++)for(let b=0;b<6;b++)if(a||b)assert((a*a+b*b)%12!==0);
// 2. Q(a), a²=a−5; exact cubic coefficients, norm and local checks.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("den0");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>F(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const one=F(1), fmt=x=>x.map(String).join("/");
const K=(a,b=0)=>[F(a),F(b)],ka=(a,b)=>a.map((x,i)=>add(x,b[i])),kn=a=>a.map(neg),km=(a,b)=>[add(mul(a[0],b[0]),mul(F(-5),mul(a[1],b[1]))),add(add(mul(a[0],b[1]),mul(a[1],b[0])),mul(a[1],b[1]))];
const ks=(a,b)=>ka(a,kn(b)),kc=x=>[add(x[0],x[1]),neg(x[1])],ki=x=>{let y=kc(x),N=km(x,y)[0];return y.map(v=>div(v,N))},kd=(a,b)=>km(a,ki(b));
const kfmt=x=>x.map(fmt),keq=(a,b)=>assert.deepEqual(kfmt(a),kfmt(b));
let AA=K(8,-24),BB=K(30,-6),CC=K(34,10);
let A2=km(AA,AA),B2=km(BB,BB),C2=km(CC,CC);
keq(ka(ka(A2,km(K(3),B2)),C2),K(0));
let j=kd(km(K(16),B2),km(K(9),A2));
keq(km(K(1849),j),K(-955,336)); // w=2a−1.
let q=ka(K(2),kd(km(K(27),j),K(4)));
keq(km(K(7396),q),K(-10993,9072)); // 4536w-6457.
let disc=km(K(27),ks(K(4),km(q,q))),root=kd(km(K(36),km(BB,CC)),A2);
keq(disc,km(root,root));
keq(km(K(-1,3),kc(K(-1,3))),K(43));
function mod(x,p){return ((x%p)+p)%p}
assert.equal(mod(3*29-1,43),0);
assert.equal(mod(34+10*29+13*(30-6*29),43),0);
assert.notEqual(mod(34+10*29-13*(30-6*29),43),0);
assert.equal(mod(13*13,43),40);
assert.equal(mod(30,5),0);assert.notEqual(mod(34,5),0);
console.log("j coefficients",kfmt(j),"cubic constant",kfmt(kn(q)));
// 3. Exact rational line re-labeling, all six proportionalities and period 3.
const inp=[F(6),F(-2),F(-361,27),F(-146,27)];
function transform([b,s,l,k]){
 const v=div(mul(sub(one,s),l),add(k,l)),h=div(mul(sub(v,one),l),mul(k,sub(l,v)));
 const bp=div(mul(h,l),v),sp=h,kp=neg(div(mul(h,add(add(k,l),b)),add(sub(one,s),b))),lp=neg(div(add(mul(h,l),mul(v,kp)),sub(v,one)));
 const cs=[sub(v,one),F(-1),mul(sub(v,one),add(one,div(l,k))),h,mul(h,sub(one,div(l,v))),add(h,kp)];
 const matrix=[[h,mul(h,l),mul(h,k)],[F(0),sub(v,one),neg(sub(v,one))],[one,v,sub(sub(one,s),v)]];
 const lines=[[F(0),one,F(0)],[F(0),one,F(-1)],[one,one,neg(s)],[one,F(0),F(0)],[one,F(0),neg(b)],[one,l,k]];
 const dest=[[F(0),one,F(0)],[F(0),one,F(-1)],[one,one,neg(sp)],[one,F(0),F(0)],[one,F(0),neg(bp)],[one,lp,kp]];
 const sig0=[1,2,0,5,3,4];
 for(let i=0;i<6;i++)for(let j=0;j<3;j++){
  const L=dest[i].reduce((a,c,k)=>add(a,mul(c,matrix[k][j])),F(0));
  const R=mul(cs[i],lines[sig0[i]][j]);assert.equal(fmt(L),fmt(R));
 }
 return [bp,sp,lp,kp];
}
let r=inp;
for(let i=0;i<3;i++){r=transform(r);console.log("relabel power",i+1,r.map(fmt))}
assert.deepEqual(r.map(fmt),inp.map(fmt));
console.log("All exact checks passed.");
