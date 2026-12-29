const assert=require('node:assert/strict');
// Q(alpha), alpha^3+alpha^2-14 alpha+8=0, exact rational arithmetic.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('den0');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>F(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const K=(a=0,b=0,c=0)=>[F(a),F(b),F(c)],ka=(a,b)=>a.map((x,i)=>add(x,b[i])),kn=a=>a.map(neg),ks=(a,b)=>ka(a,kn(b)),sc=(a,c)=>a.map(x=>mul(x,c));
function km(a,b){let r=Array.from({length:5},()=>F(0));for(let i=0;i<3;i++)for(let j=0;j<3;j++)r[i+j]=add(r[i+j],mul(a[i],b[j]));for(let i=4;i>=3;i--){let v=r[i];r[i-1]=sub(r[i-1],v);r[i-2]=add(r[i-2],mul(F(14),v));r[i-3]=sub(r[i-3],mul(F(8),v))}return r.slice(0,3)}
function ki(a){const cols=[km(a,K(1)),km(a,K(0,1)),km(a,K(0,0,1))],rows=[0,1,2].map(i=>[cols[0][i],cols[1][i],cols[2][i],F(i===0?1:0)]);for(let i=0;i<3;i++){let j=i;while(j<3&&rows[j][i][0]===0n)j++;if(j===3)throw Error('zero');[rows[i],rows[j]]=[rows[j],rows[i]];let p=rows[i][i];rows[i]=rows[i].map(x=>div(x,p));for(let j=0;j<3;j++)if(i!==j){let p=rows[j][i];rows[j]=rows[j].map((x,k)=>sub(x,mul(p,rows[i][k])))}}return rows.map(r=>r[3])}
const kd=(a,b)=>km(a,ki(b));const alpha=K(0,1),beta=sc(ka(K(-1,-1),kd(K(86),K(-14,2,3))),F(1,2));
function sig(x){return ka([x[0],F(0),F(0)],ka(sc(beta,x[1]),sc(km(beta,beta),x[2])))}
const gamma=sig(beta),tr=x=>ka(ka(x,sig(x)),sig(sig(x))),norm=x=>km(km(x,sig(x)),sig(sig(x)));
const kfmt=x=>x.map(([p,q])=>p.toString()+'/'+q.toString()),eq=(a,b)=>assert.deepEqual(kfmt(a),kfmt(b));
for(const x of [alpha,beta,gamma])eq(ka(ka(km(km(x,x),x),km(x,x)),ks(K(8),sc(x,F(14)))),K(0));
eq(sig(gamma),alpha);eq(ka(ka(km(km(alpha,alpha),beta),km(km(beta,beta),gamma)),km(km(gamma,gamma),alpha)),K(62));
const Y=ks(ka(K(-22),alpha),sc(beta,F(13))),X=ka(K(4),sc(Y,F(2380,16129))),a2=kd(ks(K(3),alpha),ks(ks(K(9),sc(alpha,F(2))),sc(beta,F(4)))),A=km(a2,a2),C=kd(X,sig(A));
eq(norm(Y),K(64516));eq(tr(Y),K(-54));
const p=norm(A),r=norm(C),t=tr(X);eq(p,sc(K(4),F(1,16129)));eq(r,sc(K(65536),F(1,16129)));eq(t,sc(K(65028),F(1,16129)));
eq(km(ks(t,p),ks(t,p)),sc(r,F(4)));eq(km(ks(t,r),ks(t,r)),sc(p,F(4)));
console.log('beta,gamma,A,C:',kfmt(beta),kfmt(gamma),kfmt(A),kfmt(C));
console.log('norms & trace:',kfmt(p),kfmt(r),kfmt(t));
// At split 59 use alpha=8,beta=31,gamma=19.
const P=59;const mod=x=>(x%P+P)%P;function inv(x){x=mod(x);for(let i=1;i<P;i++)if(mod(x*i)===1)return i;throw Error('zero')}
function evaluate(x,root){let s=0;for(let j=0;j<3;j++)s=mod(s+mod(Number(x[j][0]%BigInt(P)))*inv(Number(x[j][1]%BigInt(P)))*root**j);return s}
const a=[8,31,19].map(x=>evaluate(A,x)),c=[8,31,19].map(x=>evaluate(C,x));
assert.deepEqual(a,[19,45,5]);assert.deepEqual(c,[13,53,38]);
const lines=[[1,0,0],[0,1,0],[0,0,1],[a[0],1,c[0]],[1,c[2],a[2]],[c[1],a[1],1]];
const det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);
let dets=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)dets.push(mod(det(lines[i],lines[j],lines[k])));
assert(dets.every(x=>x));console.log('direct line determinants',dets);
// Normalize exactly in R and verify signed tangencies in characteristic zero.
const d=ki(A),e=sig(sig(C)),f=kd(sig(sig(A)),C),ap=kd(sig(C),A),bp=sig(A),cp=ki(C);
const s=kd(ks(f,d),ks(e,d)),b=km(ks(s,K(1)),ks(K(1),kd(d,f))),k=km(s,ks(kd(bp,cp),K(1))),l=ks(km(ks(s,K(1)),ks(kd(ap,cp),K(1))),k);
const a0=kd(kn(s),ks(s,b)),c0=kd(kn(b),ks(s,b)),A0=kd(kn(b),ks(s,K(1))),C0=kd(kn(km(b,s)),ks(s,K(1))),u=ks(km(a0,c0),kd(km(b,s),ks(s,b))),h=kd(ks(s,b),ks(s,K(1))),z=sc(ks(ks(k,c0),km(a0,l)),F(1,2));
eq(km(z,z),km(u,l));eq(ks(ks(k,C0),km(A0,l)),sc(km(h,z),F(-2)));
const delta=kd(kn(km(km(km(s,ks(s,K(1))),f),cp)),km(A,C));assert.equal(evaluate(delta,8),49);
assert.deepEqual([b,s,l,k,z].map(x=>evaluate(x,8)),[26,34,20,32,38]);
console.log('normalized parameters mod59',[b,s,l,k,z].map(x=>evaluate(x,8)));
// Independent character sums directly using the unnormalized six lines in their split coordinates.
// F_59^2 via sqrt(6), with norm to F_59, not the original sqrt(2) calculation.
const chi=new Int8Array(P).fill(-1);chi[0]=0;for(let i=1;i<P;i++)chi[i*i%P]=1;
assert.equal(chi[6],-1);
let S1=0;for(let x=0;x<P;x++)for(let y=0;y<P;y++)S1+=chi[x]*chi[y]*chi[mod(19*x+y+13)]*chi[mod(x+38*y+5)]*chi[mod(53*x+45*y+1)];
const nc=(a,b)=>chi[mod(a*a-6*b*b)];let rows=[];for(let x=0;x<P;x++)for(let a=0;a<P;a++)if(nc(x,a))rows.push([x,a,nc(x,a)]);
let S2=0;for(const [x,a,c] of rows)for(const [y,b,d] of rows)S2+=c*d*nc(19*x+y+13,19*a+b)*nc(x+38*y+5,a+38*b)*nc(53*x+45*y+1,53*a+45*b);
assert.equal(S1,-146);assert.equal(S2,-1930);assert.equal(chi[47],-1);assert.equal(chi[2],-1);
const T1=S1+2*P,T2=S2-2*P*P,e2=(T1*T1-T2)/2;assert.equal(T1,-28);assert.equal(T2,-8892);assert.equal(e2,4838);
console.log('exact character sums/traces, polynomial',S1,S2,T1,T2,[P**4,-P*P*T1,e2,-T1,1]);
// Double-check the residual invariant dimension with explicit binary linear algebra.
const pairs=[];for(let i=1;i<=6;i++)for(let j=i+1;j<=6;j++)pairs.push([i,j]);const edge=(i,j)=>1<<(1+pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j)));const star=i=>1|pairs.reduce((v,[a,b])=>v|((a===i||b===i)?edge(a,b):0),0);
let code=new Set([0]);for(let i=1;i<=6;i++)for(const v of [...code])code.add(v^star(i));
const dot=(a,b)=>{let x=a&b,n=0;while(x){n^=1;x&=x-1}return n};
const cp0=[];for(let v=0;v<65536;v++)if([...code].every(w=>dot(v,w)===0))cp0.push(v);
const canon=v=>Math.min(...[...code].map(w=>v^w)),perm=[2,3,1,6,4,5],image=v=>pairs.reduce((x,[i,j])=>x^((v&edge(i,j))?edge(perm[i-1],perm[j-1]):0),v&1);
let invs=new Set(cp0.filter(v=>canon(image(v))===canon(v)).map(canon));assert.equal(invs.size,16);console.log('M/2M fixed dimension',Math.log2(invs.size));
console.log('All checks passed.');
