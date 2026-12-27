"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),C=JSON.parse(fs.readFileSync(__dirname+"/certificate.json","utf8"));
const mod=(x,p)=>((x%p)+p)%p;
function rank(rows){const bas=new Map();for(let y of rows){while(y){let i=y.toString(2).length-1;if(bas.has(i))y^=bas.get(i);else{bas.set(i,y);break}}}return bas.size;}
function chi(x,p){x=mod(x,p);if(!x)return 0;let a=1,n=(p-1)/2;while(n){if(n&1)a=a*x%p;x=x*x%p;n>>=1}return a===1?1:-1}
const rows=C.rows.filter(([p])=>p>3);
for(let d of [-6,-3,-2,-1,2,3,6])assert(rows.some(([p,w,N,t])=>w!==null&&Math.abs(t[1])%2===1&&chi(d,p)===-1));
// Ray group mod9, parity on principal ideal squares.
const mul9=(a,b)=>[mod(a[0]*b[0]-57*a[1]*b[1],9),mod(a[0]*b[1]+a[1]*b[0],9)],key=a=>a.join(","),units=[];
for(let a=0;a<9;a++)for(let b=0;b<9;b++)if((a*a+57*b*b)%3!==0)units.push([a,b]);
const cubes=Array.from(new Set(units.map(a=>key(mul9(mul9(a,a),a))))).map(s=>s.split(",").map(Number)),gen=[[1,1],[1,2],[1,3]],power=(a,k)=>k===0?[1,0]:k===1?a:mul9(a,a),co=new Map();
assert.equal(units.length,54);assert.deepEqual(cubes,[[1,0],[8,0]]);
for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let z=0;z<3;z++){let a=mul9(mul9(power(gen[0],x),power(gen[1],y)),power(gen[2],z));for(let b of cubes)co.set(key(mul9(a,b)),[x,y,z])}assert.equal(co.size,54);
function genSq(p,w){if(w===null)return[p*p,0];if(w===0)return[p,0];for(let b=1;b*b*57<=p*p;b++){let a=Math.sqrt(p*p-57*b*b);if(!Number.isInteger(a))continue;for(let A of [a,-a])if(mod(A+b*w,p)===0&&mod(A-b*w,p)!==0)return[A,b]}throw Error("no ideal square generator")}
const rv=rows.map(([p,w,N,t])=>{let a=genSq(p,w),v=co.get(key(a.map(z=>mod(z,9))));assert(v);return {a,v,parity:Math.abs(t[1])%2,p,w}});
const surv=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(rv.every(x=>Number((a*x.v[0]+b*x.v[1]+c*x.v[2])%3!==0)===x.parity))surv.push([a,b,c]);assert.deepEqual(surv,[[1,2,0],[2,1,0]]);
assert(rv.every(x=>x.parity===Number(mod(x.a[1],3)!==0)));
for(let {p,w,parity} of rv){let nr=0;for(let x=0;x<p;x++)if(mod(x*x*x-15*x+24,p)===0)nr++;let odd=(w!==null&&w!==0&&nr===0)?1:0;assert.equal(odd,parity);}
console.log("sign exclusion, 99 ray parity checks and unique residual cyclic field verified");
// Verify C(S',2) generators and their norm and Legendre independence.
const gs=[[0,1,0],[0,1,1],[0,0,2],[0,2,-1],[0,0,3],[0,3,-1],[3,4,-1]],Ns=[-24,912,4608,-48,15552,-144,-1824];
function mulC(a,b){let z=Array(5).fill(0n);for(let i=0;i<3;i++)for(let j=0;j<3;j++)z[i+j]+=BigInt(a[i])*BigInt(b[j]);for(let k=4;k>=3;k--){z[k-2]+=15n*z[k];z[k-3]-=24n*z[k];z[k]=0n;}return z.slice(0,3)}
function normC(a){let [u,v,w]=[[1,0,0],[0,1,0],[0,0,1]].map(b=>mulC(a,b));return u[0]*(v[1]*w[2]-v[2]*w[1])-v[0]*(u[1]*w[2]-u[2]*w[1])+w[0]*(u[1]*v[2]-u[2]*v[1])}
assert.deepEqual(gs.map(g=>Number(normC(g))),Ns);assert.equal(Number(normC([0,1,-1])),-240);assert.equal(Number(normC([0,1,-2])),-3192);
const tests=[[5,1],[7,4],[13,8],[17,11],[23,10],[23,15],[23,21]],mat=tests.map(([p,r])=>gs.map(([a,b,c])=>Number(chi(a+b*r+c*r*r,p)===-1)));
assert.equal(rank(mat.map(r=>BigInt("0b"+r.join("")))),7);
function coords(v){for(let k=0;k<128;k++){let bits=k.toString(2).padStart(7,"0").split("").map(Number);if(mat.every((r,i)=>r.reduce((s,x,j)=>s^(x&bits[j]),0)===v[i]))return bits.join("")}}
function normvec(i){return tests.map(([p,r])=>{let [a,b,c]=gs[i];return Number(chi(Ns[i]*(a+b*r+c*r*r),p)===-1)})}
assert.deepEqual([1,3,6].map(i=>coords(normvec(i))).concat(coords(tests.map(([p])=>Number(chi(57,p)===-1)))),["0001110","1011000","1101011","0101110"]);assert.equal(coords(tests.map(([p])=>Number(chi(-57,p)===-1))),"1111010");
assert.equal(rank(["1001011","0000111","1010110"].map(x=>BigInt("0b"+x))),3);
assert.equal(rank(["0001110","1011000","1101011","0101110"].map(x=>BigInt("0b"+x))),4);
assert.equal(rank(["011","101","111"].map(x=>BigInt("0b"+x))),3);
const B=BigInt,mo=(x,p)=>((x%p)+p)%p,f=x=>x*x*x-15n*x+24n,fp=x=>3n*x*x-15n,ev=(g,x)=>B(g[0])+B(g[1])*x+B(g[2])*x*x,vu=(x,p)=>{let v=0;while(x%p===0n){x/=p;v++}return [v,x]};
function lift(p,r,n){let m=p;for(let k=1;k<n;k++){let found=false;for(let j=0n;j<p;j++){if(f(r+j*m)%(m*p)===0n){r+=j*m;found=true;break}}assert(found);m*=p}return r}
function leg(a,p){a=mo(a,p);let x=1n,k=(p-1n)/2n;while(k){if(k&1n)x=x*a%p;a=a*a%p;k>>=1n}return x===1n?0:1}
function hs(a,b,p){let [s,u]=vu(a,p),[t,v]=vu(b,p);if(p===2n){u=mo(u,8n);v=mo(v,8n);return Number(mo((u-1n)*(v-1n)/4n+B(s)*(v*v-1n)/8n+B(t)*(u*u-1n)/8n,2n))}return (s*t*Number((p-1n)/2n)+t*leg(u,p)+s*leg(v,p))%2}
assert.equal(gs.map(g=>hs(-57n,ev(g,lift(2n,0n,16)),2n)).join(""),"0000111");assert.equal(gs.map(g=>hs(-57n,ev(g,lift(19n,18n,8)),19n)).join(""),"1010110");
console.log("cubic S-unit basis, norm preimage rank and local Hilbert symbols verified");
// Direct finite residue-field verification of every Livné vector.
function field(p,type){let k=type===1?1:type===2?2:3,one=Array(k).fill(0);one[0]=1;let cn=x=>{let a=Array(k).fill(0);a[0]=mod(x,p);return a},add=(a,b)=>a.map((x,i)=>mod(x+b[i],p)),neg=a=>a.map(x=>mod(-x,p)),mul=(a,b)=>{let v=Array(2*k-1).fill(0);for(let i=0;i<k;i++)for(let j=0;j<k;j++)v[i+j]=mod(v[i+j]+a[i]*b[j],p);if(k===2){v[0]=mod(v[0]-57*v[2],p);v[2]=0}else if(k===3){for(let i=4;i>=3;i--){v[i-2]=mod(v[i-2]+15*v[i],p);v[i-3]=mod(v[i-3]-24*v[i],p);v[i]=0}}return v.slice(0,k)},pow=(a,n)=>{let r=one;while(n>0){if(n%2===1)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2)}return r},q=p**k,inv=a=>pow(a,q-2),chi=a=>{assert(a.some(x=>x));return pow(a,(q-1)/2)[0]===1?0:1};return {k,cn,add,neg,mul,pow,inv,chi,q}}
const vecs=[];
for(let group of C.livne.split(";")){let [ps,vs]=group.split(":"),p=+ps,wroots=Array.from({length:p},(_,i)=>i).filter(x=>(x*x+57)%p===0),type=wroots.length?1:2;let F=field(p,type),roots=[];if(type===1){let ar=Array.from({length:p},(_,i)=>i).filter(x=>mod(x*x*x-15*x+24,p)===0);if(!ar.length){F=field(p,3);type=3;roots=[[0,1,0]]}else roots=ar.map(x=>[x]);}else{for(let x=0;x<p;x++)for(let y=0;y<p;y++){let z=[x,y],zz=F.add(F.add(F.mul(F.mul(z,z),z),F.mul(F.cn(-15),z)),F.cn(24));if(zz.every(x=>!x))roots.push(z)}}
let ws=type===2?[[0,1],[0,p-1]]:wroots.map(x=>F.cn(x));let all=new Set();for(let w of ws)for(let a of roots){let deriv=F.add(F.mul(F.cn(3),F.mul(a,a)),F.cn(-15)),ap=F.mul(F.cn((p+1)/2),F.add(F.neg(a),F.mul(F.mul(F.cn(6),w),F.inv(deriv))));let ev=(g,t)=>F.add(F.add(F.cn(g[0]),F.mul(F.cn(g[1]),t)),F.mul(F.cn(g[2]),F.mul(t,t)));let vec=[...gs.slice(0,5).map(g=>F.chi(ev(g,a))),F.chi(ev(gs[1],ap)),F.chi(ev(gs[3],ap))].join("");all.add(vec)}for(let x of vs.split(",")){assert(all.has(x));vecs.push(parseInt(x,2));}assert(C.rows.some(([r])=>r===p));}
let mons=[];for(let x=1;x<128;x++)if(x.toString(2).replaceAll("0","").length<=3)mons.push(x);
assert.equal(vecs.length,63);assert.equal(mons.length,63);assert.equal(rank(vecs.map(x=>mons.reduce((a,m,i)=>a|((x&m)===m?1n<<BigInt(i):0n),0n))),63);
console.log("63 exact Frobenius vectors and noncubic rank63 verified");
