// Node.js exact rational checks for rank-four QM cross projectors and symbols.
const assert=require('node:assert/strict');
const z=()=>Array.from({length:4},()=>Array(4).fill(0n));
const id=z();for(let i=0;i<4;i++)id[i][i]=1n;
const add=(A,B,s=1n)=>A.map((r,i)=>r.map((v,j)=>v+s*B[i][j]));
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0n)));
const scale=(A,s)=>A.map(r=>r.map(v=>s*v));
const tr=A=>A.reduce((s,r,i)=>s+r[i],0n);
for(const b of [3n,5n,7n,13n,19n]){
  // I=(i tensor i)/a after splitting, J=(j tensor j)/b.
  // Store J multiplied by b, and projectors multiplied by 4b.
  const I=[[1n,0n,0n,0n],[0n,-1n,0n,0n],[0n,0n,-1n,0n],[0n,0n,0n,1n]];
  const bJ=[[0n,0n,0n,b*b],[0n,0n,b,0n],[0n,b,0n,0n],[1n,0n,0n,0n]];
  const F=[[1n,0n,0n,0n],[0n,0n,1n,0n],[0n,1n,0n,0n],[0n,0n,0n,1n]];
  assert.deepEqual(mul(I,I),id);assert.deepEqual(mul(bJ,bJ),scale(id,b*b));assert.deepEqual(mul(I,bJ),mul(bJ,I));
  let sum=z(),Ps=[];
  for (const s of [-1n,1n])for(const t of [-1n,1n]){
    const P=mul(add(id,I,s),add(scale(id,b),bJ,t)); const d=4n*b;
    assert.deepEqual(mul(P,P),scale(P,d));assert.equal(tr(P),d);
    assert.deepEqual(mul(F,P),scale(P,(s===-1n&&t===-1n)?-1n:1n));
    for(const Q of Ps)assert.deepEqual(mul(P,Q),z());
    Ps.push(P);sum=add(sum,P);
  }
  assert.deepEqual(sum,scale(id,4n*b));
}
// Hilbert symbols over Q_p for integral nonzero symbols (including negative units).
const abs=x=>x<0n?-x:x;
const mod=(x,p)=>(x%p+p)%p;
function vp(a,p){let e=0n;while(a%p===0n){a/=p;e++}return [e,a]}
function leg(a,p){a=mod(a,p);let r=1n,e=(p-1n)/2n;while(e){if(e&1n)r=r*a%p;a=a*a%p;e>>=1n}return r===1n?1n:-1n}
function hilbert(a,b,p){
 let [m,u]=vp(a,p),[n,v]=vp(b,p);
 if(p===2n){u=mod(u,8n);v=mod(v,8n);const e=(u-1n)*(v-1n)/4n+m*(v*v-1n)/8n+n*(u*u-1n)/8n;return e%2n===0n?1n:-1n}
 return (((m*n*(p-1n)/2n)%2n===0n)?1n:-1n)*(n%2n?leg(u,p):1n)*(m%2n?leg(v,p):1n);
}
function support(a,b){let N=2n*abs(a*b),ps=[];for(let p=2n;p*p<=N;p++)if(N%p===0n){ps.push(p);while(N%p===0n)N/=p}if(N>1n)ps.push(N);return ps.filter(p=>hilbert(a,b,p)===-1n).map(Number)}
for(const [D,a,b] of [[6,-1,3],[10,2,5],[14,-1,7],[15,-3,5],[26,2,13],[38,-1,19]]){
  const S=support(BigInt(a),BigInt(b));assert.equal(S.reduce((x,y)=>x*y,1),D);
  console.log('D='+D+' ramification '+S.join(',')+'; even norm Gram '+[2,-2*a,-2*b,2*a*b].join(','));
}
// v36 split 5 and inert 3: exact predicted Asai polynomials.
const p=5n,A=1n,B=2n;
assert.deepEqual([1n,-A*B,p*(A*A+B*B-2n*p),-p*p*A*B,p**4n],[1n,-2n,-25n,-50n,625n]);
assert.equal(p**3n*(A-B)**2n,125n);
console.log('All four projector identities, six Hilbert-symbol examples, and D19 split-prime coefficients verified.');
