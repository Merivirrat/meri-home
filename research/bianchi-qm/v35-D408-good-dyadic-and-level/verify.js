"use strict";
const assert=require("node:assert/strict");
const D=102n,F=[[6511680,-1227904],[27342672,2230176],[-28003500,2310814],[-10224053,-1653264],[5259366,-245702],[323778,84156],[-55692,1796]].map(x=>x.map(BigInt)),d=[72n,6n],mul=(a,b)=>[a[0]*b[0]-D*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sc=(a,n)=>a.map(x=>x*n),pow=(a,n)=>{let r=[1n,0n];while(n--)r=mul(r,a);return r},bin=(n,k)=>{let b=1n;for(let i=1n;i<=BigInt(k);i++)b=b*(BigInt(n)-i+1n)/i;return b},mod=(a,m)=>((a%m)+m)%m;
function normchart(coeff,c,ex,ys){let w=[0n,1n],r=pow(w,ex),T=coeff.map(a=>mul(a,d)),Z=Array.from({length:7},(_,i)=>{let a=[0n,0n];for(let j=i;j<7;j++)a=add(a,sc(mul(T[j],pow(c,j-i)),bin(j,i)));return mul(a,pow(r,i))}),den=pow(w,ys*2)[0];let n=den<0n?-den:den,v=0n;while(n%2n===0n){n/=2n;v++}let q=2n**v,odd=den/q,inv=Array.from({length:8},(_,i)=>BigInt(i)).find(i=>mod(odd*i,8n)===1n);assert(Z.every(a=>a.every(x=>x%q===0n)));return Z.map(a=>a.map(x=>Number(mod(x/q*inv,8n))))}
const r1=normchart(F,[4n,0n],5,7),r2=normchart(F.slice().reverse(),[2n,1n],3,4);
assert.deepEqual(r1,[[5,0],[0,6],[2,0],[4,0],[0,0],[0,0],[0,0]]);
assert.deepEqual(r2,[[1,0],[0,6],[2,4],[4,0],[0,0],[0,0],[0,0]]);
const H=[[1,0],[0,2],[2,0],[0,0],[0,0],[0,0],[0,0]];
function red(A){return A.map((a,i)=>{assert(a.every((v,j)=>(v-H[i][j])%4===0));return ((a[0]-H[i][0])/4%2+2)%2;})}
assert.deepEqual(red(r1),[1,0,0,1,0,0,0]);assert.deepEqual(red(r2),[0,0,0,1,0,0,0]);
for(const c of [0,1]){let n=1;for(let x=0;x<2;x++)for(let y=0;y<2;y++)if((y*y+y-x*x*x-c)%2===0)n++;assert.equal(n,3);}
console.log("both exact chart congruences and elliptic component point counts verified");

const F57=[[-9822400,-14422608],[227264760,4178208],[-67022250,25203258],[-82988190,-6196392],[15674595,-2663163],[2593170,342750],[-169625,18621]].map(a=>a.map(BigInt));
const m57=(a,b)=>[a[0]*b[0]-57n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],p57=(a,n)=>{let r=[1n,0n];while(n--)r=m57(r,a);return r};
function norm57(coeff,c,ex,ys){let pi=[1n,1n],r=p57(pi,ex),T=coeff.map(a=>m57(a,[78n,-26n])),Z=Array.from({length:7},(_,i)=>{let a=[0n,0n];for(let j=i;j<7;j++)a=add(a,sc(m57(T[j],p57(c,j-i)),bin(j,i)));return m57(a,p57(r,i))}),den=p57(pi,ys*2),dc=[den[0],-den[1]],N=m57(den,dc)[0];Z=Z.map(x=>m57(x,dc));let n=N<0n?-N:N,v=0n;while(n%2n===0n){n/=2n;v++}let q=2n**v,odd=N/q,inv=Array.from({length:8},(_,i)=>BigInt(i)).find(i=>mod(odd*i,8n)===1n);assert(Z.every(a=>a.every(x=>x%q===0n)));return Z.map(a=>a.map(x=>Number(mod(x/q*inv,8n))))}
const R1=norm57(F57,[2n,0n],3,5),R2=norm57(F57.slice().reverse(),[0n,0n],1,2),hh=[[7,0],[6,2],[0,2],[0,0],[0,0],[0,0],[0,0]];
assert.deepEqual(R1,[[3,4],[2,6],[0,2],[4,0],[0,0],[0,0],[0,0]]);
assert.deepEqual(R2,[[7,0],[2,2],[4,2],[4,0],[0,0],[0,0],[0,0]]);
function red57(A){return A.map((a,i)=>{assert(a.every((v,j)=>(v-hh[i][j])%4===0));return a.reduce((s,v,j)=>s+(v-hh[i][j])/4,0)&1;})}
assert.deepEqual(red57(R1),[0,0,0,1,0,0,0]);assert.deepEqual(red57(R2),[0,1,1,1,0,0,0]);
console.log("both D228 dyadic charts verified");
