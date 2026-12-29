// Exact replay of rational QM6 control: node checks, character sums, cyclotomic tests.
// Node 18+. No packages.
const assert=require("node:assert/strict");
const lines=[[1,0,0],[0,1,0],[0,1,-1],[1,0,-6],[1,1,2],[27,-361,-146]];
const det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);
let ds=[];
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)ds.push(det(lines[i],lines[j],lines[k]));
assert(ds.every(x=>x!==0));
console.log("twenty line determinants:",ds);
// b=2,s=5; homogeneous L6=7x+(-59±4sqrt210)y+(47∓4sqrt210)z.
// Each determinant involving L6 is linear in sqrt210; neither branch vanishes.
const alt=[[1,0,0],[0,1,0],[0,1,-1],[1,0,-2],[1,1,-5]];
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  const r=det(alt[i],alt[j],[7,-59,47]),s=det(alt[i],alt[j],[0,4,-4]);
  assert(r!==0||s!==0);
  assert(r*r!==210*s*s);
}
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)assert(det(alt[i],alt[j],alt[k])!==0);

function field(p,n,alternate=false){
 const mod=x=>(x%p+p)%p;
 const sq=new Set(Array.from({length:p},(_,i)=>i*i%p));
 let D=alternate?3:2;while(sq.has(D))++D;
 const q=p**n,chi=new Int8Array(q).fill(-1);chi[0]=0;
 const add=(a,b)=>n===1?mod(a+b):((a%p+b%p)%p)+p*((((a/p)|0)+((b/p)|0))%p);
 const sc=(a,k)=>n===1?mod(a*k):mod(a%p*k)+p*mod(((a/p)|0)*k);
 const mul=(a,b)=>n===1?mod(a*b):mod((a%p)*(b%p)+D*(a/p|0)*(b/p|0))+p*mod((a%p)*(b/p|0)+(a/p|0)*(b%p));
 for(let v=1;v<q;v++)chi[mul(v,v)]=1;
 return {q,chi,add,sc,mul,mod,D};
}
function count(p,n){
 assert(ds.every(x=>x%p!==0)&&p!==2&&p!==3);
 const {q,chi,add,sc,mod,D}=field(p,n);
 let cx=new Int8Array(q), x27=new Int32Array(q);
 for(let x=0;x<q;x++){cx[x]=chi[x]*chi[add(x,mod(-6))]*chi[mod(27)];x27[x]=sc(x,27)}
 let sum=0;
 for(let y=0;y<q;y++){
   let c=chi[y]*chi[add(y,mod(-1))];if(c===0)continue;
   let y2=add(y,2%p),y361=add(sc(y,-361),mod(-146)),row=0;
   for(let x=0;x<q;x++){if(cx[x])row+=cx[x]*chi[add(x,y2)]*chi[add(x27[x],y361)];}
   sum+=c*row;
 }
 let affine=sum;
 for(let x=0;x<q;x++)sum+=chi[mod(27)]*chi[x]*chi[add(x,1)]*chi[add(sc(x,27),mod(-361))]*chi[x];
 const s1=chi[mod(-3)],s2=chi[mod(6)];
 return {p,n,q,D,affine,infinity:sum-affine,sum,points:q*q+16*q+1+sum,s1,s2,trace:sum-q*(s1+s2)};
}
// Independent replay via finite field norm, another irreducible polynomial U²-3.
function normCount67(){
 const p=67,mod=x=>(x%p+p)%p;const chi=new Int8Array(p).fill(-1);chi[0]=0;
 for(let i=1;i<p;i++)chi[i*i%p]=1;
 assert.equal(chi[3],-1);
 const nc=(a,b)=>chi[mod(a*a-3*b*b)];
 let X=[];for(let a=0;a<p;a++)for(let b=0;b<p;b++){
  let v=nc(a,b)*nc(a-6,b);if(v!==0)X.push([a,b,v]);
 }
 let sum=0;for(let c=0;c<p;c++)for(let d=0;d<p;d++){
  let v=nc(c,d)*nc(c-1,d);if(v===0)continue;
  for(const [a,b,u] of X)sum+=u*v*nc(a+c+2,b+d)*nc(27*a-361*c-146,27*b-361*d);
 }
 let affine=sum;for(let a=0;a<p;a++)for(let b=0;b<p;b++)sum+=nc(a,b)**2*nc(a+1,b)*nc(27*a-361,27*b);
 return {affine,sum};
}
const a=count(67,1),b=count(67,2);
assert.equal(a.points,5568);assert.equal(b.points,20223384);
assert.equal(a.trace,-128);assert.equal(b.trace,-8540);
const other=normCount67();assert.equal(other.sum,b.sum);assert.equal(other.affine,b.affine);
console.log(a,b,other);
const p=67n,t=BigInt(a.trace),e2=(t*t-BigInt(b.trace))/2n;
assert.equal(e2,12462n);
const P=[p**4n,-p*p*t,e2,-t,1n],Q=P.map((v,i)=>v*p**BigInt(i));
const cs={1:[-1n,1n],2:[1n,1n],3:[1n,1n,1n],4:[1n,0n,1n],5:[1n,1n,1n,1n,1n],6:[1n,-1n,1n],8:[1n,0n,0n,0n,1n],10:[1n,-1n,1n,-1n,1n],12:[1n,0n,-1n,0n,1n]};
for(const [n,d] of Object.entries(cs)){
 let r=Q.slice();for(let i=r.length-1;i>=d.length-1;i--){let c=r[i];for(let j=0;j<d.length;j++)r[i-(d.length-1)+j]-=c*d[j];}
 let rem=r.slice(0,d.length-1);assert(rem.some(x=>x!==0n));console.log("cyclotomic",n,rem.map(String));
}
console.log("charpoly ascending",P.map(String));
// The rational-trace Asai-over-Q square test fails for this control at split-by-determinant p=37.
for(const p of [37,47]){
 let c=count(p,1),d=count(p,2),e=(c.trace*c.trace-d.trace)/2,U=(e+2*p*p)/p;
 assert(e!==0);
 assert.equal(U,96);
 assert.equal(Math.abs(c.trace),48);
 console.log("Asai square-test control",p,c,d,e,U-2*c.trace,U+2*c.trace);
}
