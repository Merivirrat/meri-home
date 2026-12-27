// Node.js >=18, node recover10.mjs > replay.json

function makeNet10(){
const add0=(a,b)=>[a[0]+b[0],a[1]+b[1]],sc0=(a,k)=>[a[0]*k,a[1]*k],mul0=(a,b)=>[a[0]*b[0]-3*a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const add=(a,b)=>[add0(a[0],b[0]),add0(a[1],b[1])],scale=(a,k)=>[sc0(a[0],k),sc0(a[1],k)],mul=(a,b)=>[add0(mul0(a[0],b[0]),sc0(mul0(a[1],b[1]),-10)),add0(mul0(a[0],b[1]),mul0(a[1],b[0]))],pow=(a,n)=>{let r=[[1,0],[0,0]];while(n--)r=mul(r,a);return r;};
const one=[[1,0],[0,0]],z=[[0,0],[1,0]],h=[[10,5],[5,-1]],hb=[[10,5],[-5,1]],zero=[[0,0],[0,0]];
function bin(n,k){if(k<0||k>n)return 0;let b=1;for(let j=1;j<=k;j++)b=b*(n-j+1)/j;return b}
const m=[0,1,1,2,2,3,3];
const l=[
 [scale(one,10),scale(one,10),scale(z,2),zero,zero],
 [zero,zero,zero,scale(one,16),scale(z,-12)],
 [scale(one,-30),scale(one,450),scale(z,30),zero,zero],
 [zero,zero,zero,zero,scale(z,-40)],
 [scale(one,30),scale(one,-450),scale(z,30),zero,zero],
 [zero,zero,zero,scale(one,-16),scale(z,-12)],
 [scale(one,-10),scale(one,-10),scale(z,2),zero,zero]];
let p=Array.from({length:5},()=>Array.from({length:7},()=>zero));
for(let k=0;k<=6;k++){
 let n=Math.abs(k-3);
 const f=k>=3?scale(pow(h,n),5**(m[k]-n)*7**(3-n)):scale(pow(hb,n),5**m[k]*7**(3-n));
 for(let i=0;i<=6;i++){
  let kx=0;for(let j=0;j<=k;j++)kx+=(-1)**(k-j)*bin(k,j)*bin(6-k,i-j);
  let coeff=scale(pow(z,6-i),kx);
  for(let v=0;v<5;v++)p[v][i]=add(p[v][i],mul(z,mul(mul(f,l[k][v]),coeff)));
 }
}
if(p.flat().some(x=>x[1].some(a=>a!==0)))throw Error("descent failed");
let net=p.map(row=>row.map(x=>x[0]));
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let r=a%b;a=b;b=r}return a};
return {net,g:net.flat(2).reduce(gcd,0)};
}


function tables10(net,info,a,exclude){
const mod=(x,p)=>(x%p+p)%p;
net=net.map(row=>row.map(v=>v.map(x=>x/16000)));
const primes=info.filter(t=>t.p!==2&&t.p!==3&&t.p!==5&&t.p!==7&&!exclude.includes(t.p)&&t.f===1&&t.p<=251);
function gcd(f,g,p){
 const trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f};
 const inv=a=>{for(let i=1;i<p;i++)if(a*i%p===1)return i;throw Error("inv")};
 f=trim(f.slice());g=trim(g.slice());
 while(g.length){let v=inv(g.at(-1));while(f.length>=g.length){let j=f.length-g.length,s=f.at(-1)*v%p;for(let k=0;k<g.length;k++)f[j+k]=mod(f[j+k]-s*g[k],p);trim(f)}let r=f;f=g;g=r;}return f.length-1;
}
return primes.map(q=>{
 let p=q.p,r=mod(-2*q.b-1,p),sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),chi=x=>x===0?0:sq.has(x)?1:-1;
 let coeff=net.map(row=>row.map(x=>mod(x[0]+r*x[1],p))),res=[];
 for(let tau=0;tau<=p;tau++){let u=tau===p?1:tau,v=tau===p?0:1,A=mod(-r*u*u-4*u*v+2*r*v*v,p),B=mod(u*u-2*r*u*v-2*v*v,p),C=mod(u*u+2*v*v,p),xyz=[A*A,B*B,A*B,A*C,B*C];
  let f=Array.from({length:7},(_,j)=>mod(xyz.reduce((s,z,k)=>s+z*coeff[k][j],0),p));
  if(gcd(f,f.slice(1).map((x,j)=>mod(x*(j+1),p)),p)!==0||(!f[6]&&!f[5])){res.push(null);continue}
  let s=chi(f[6]);for(let x=0;x<p;x++){let t=0;for(let j=6;j>=0;j--)t=mod(t*x+f[j],p);s+=chi(t)}
  res.push(s*s===4*a[q.i]**2?1:0);
 }
 return {...q,r,a:a[q.i],res};
});
}


function scan(tables,B){
 const mod=(x,p)=>(x%p+p)%p;
 let vals=[],vs=[];for(let x=-B;x<=B;x++)for(let y=-B;y<=B;y++)if(x||y)vals.push([x,y]);
 // normalize denominator by Gaussian unit: positive real part, nonnegative imaginary part
 for(let x=1;x<=B;x++)for(let y=0;y<=B;y++)vs.push([x,y]);
 let pre=tables.map(q=>{let inv=new Int16Array(q.p);for(let x=1;x<q.p;x++)for(let y=1;y<q.p;y++)if(x*y%q.p===1){inv[x]=y;break;}return {...q,inv,U:vals.map(x=>mod(x[0]+q.r*x[1],q.p)),V:vs.map(x=>mod(x[0]+q.r*x[1],q.p))}});
 let counts=Array(pre.length).fill(0),hits=[],tot=0;
 for(let i=0;i<vals.length;i++)for(let j=0;j<vs.length;j++){
  tot++;let n=0;
  for(let k=0;k<pre.length;k++){
   let q=pre[k],u=q.U[i],v=q.V[j],tau=v?u*q.inv[v]%q.p:q.p;
   if(u||v){if(q.res[tau]===0)break;if(q.res[tau]===1)n++;}
   counts[k]++;
   if(k===pre.length-1&&n>=20)hits.push({u:vals[i],v:vs[j],checks:n});
  }
 }
 return {B,total:tot,counts,hits};
}


function reduce10(scan){
 const gcd=(x,y)=>{x=x<0n?-x:x;y=y<0n?-y:y;while(y){let r=x%y;x=y;y=r}return x},mul=(x,y)=>[x[0]*y[0]-3n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sc=(x,k)=>[x[0]*k,x[1]*k],sq=x=>mul(x,x),norm=x=>x[0]*x[0]+3n*x[1]*x[1],cj=x=>[x[0],-x[1]],w=[0n,1n];
 function frac(n,d){let x=mul(n,cj(d)),y=norm(d),k=gcd(gcd(x[0],x[1]),y);return [x[0]/k,x[1]/k,y/k].map(String)}
 let ts={},js={};for(let h of scan.hits){let u=h.u.map(BigInt),v=h.v.map(BigInt),t=frac(u,v),A=add(add(sc(mul(w,sq(u)),-1n),sc(mul(u,v),-4n)),sc(mul(w,sq(v)),2n)),B=add(add(sq(u),sc(mul(w,mul(u,v)),-2n)),sc(sq(v),-2n)),j=frac(add(sq(A),sc(sq(B),-25n)),sc(sq(A),4n));let key=t.join(","),jk=j.join(","),score=Math.max(...h.u.map(Math.abs),...h.v.map(Math.abs));if(!ts[key]||score<ts[key].height)ts[key]={...h,t,j,height:score};js[jk]??=[];if(!js[jk].includes(key))js[jk].push(key)}
 return {ts:Object.values(ts),js};
}


function eval10(net,u,v){
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sc=(x,k)=>[x[0]*k,x[1]*k],mul=(x,y)=>[x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],sq=x=>mul(x,x),w=[0,1];
let A=add(add(sc(mul(w,sq(u)),-1),sc(mul(u,v),-4)),sc(mul(w,sq(v)),2)),B=add(add(sq(u),sc(mul(w,mul(u,v)),-2)),sc(sq(v),-2)),C=add(sq(u),sc(sq(v),2)),xyz=[sq(A),sq(B),mul(A,B),mul(A,C),mul(B,C)];
let F=Array.from({length:7},(_,j)=>xyz.reduce((s,z,k)=>add(s,mul(z,sc(net[k][j],1/16000))),[0,0]));
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let r=a%b;a=b;b=r}return a};let g=F.flat().reduce(gcd,0);
return {A,B,C,g,F:F.map(x=>sc(x,1/g))};
}


function maps10(f,c,primeinfo,exclude){
 const mod=(x,p)=>(x%p+p)%p;
 let out=[];
 for(let q of primeinfo.filter(q=>q.f===1&&[13,19,31,43,61,67,73,79].includes(q.p)&&!exclude.includes(q.p))){
  const p=q.p,r=mod(-2*q.b-1,p),ev=z=>mod(z[0]+r*z[1],p),F=f.map(ev),C=c.map(ev);
  if(F[6]===0||C[6]===0)continue;
  const conv=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=mod(z[i+j]+a[i]*b[j],p);return z};
  const pow=(a,n)=>{let z=[1];while(n--)z=conv(z,a);return z;};
  const power=Array.from({length:p},(_,a)=>Array.from({length:p},(_,b)=>Array.from({length:7},(_,k)=>pow([b,a],k))));
  const pairs=[];
  const check=(a,b,d,e)=>{
   if(mod(a*e-b*d,p)===0)return;
   let t=Array(7).fill(0);
   for(let k=0;k<=6;k++){
     let v=conv(power[a][b][k],power[d][e][6-k]);for(let j=0;j<=6;j++)t[j]=mod(t[j]+F[k]*v[j],p);
   }
   if(t[6]&&t.every((v,j)=>mod(v*C[6]-t[6]*C[j],p)===0))pairs.push([a,b,d,e]);
  };
  for(let b=0;b<p;b++)for(let d=0;d<p;d++)for(let e=0;e<p;e++)check(1,b,d,e);
  for(let d=0;d<p;d++)for(let e=0;e<p;e++)check(0,1,d,e);
  // remaining normalized forms are singular as first row zero
  out.push({...q,r,pairs});
  if(out.length>=6)break;
 }
 return out;
}


function recon10(f,c,maps,index){
const mod=(a,p)=>(a%p+p)%p,inv=(a,p)=>{for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw Error("inv")},gcd=(a,b)=>{while(b){let r=a%b;a=b;b=r}return a};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-3n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],pow=(a,n)=>{let z=[[1n,0n]];while(n--)z=conv(z,a);return z;};
function conv(a,b){let z=Array.from({length:a.length+b.length-1},()=>[0n,0n]);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z;}
function tr(f,M){let t=Array.from({length:7},()=>[0n,0n]);for(let k=0;k<=6;k++){let v=conv(pow([M[1],M[0]],k),pow([M[3],M[2]],6-k));for(let j=0;j<=6;j++)t[j]=add(t[j],mul(f[k],v[j]))}return t}
let opts=maps.map(x=>x.pairs.filter(y=>y[index]===1&&(index===0||y[0]===0)));
let hits=[];
function check(all){
 let arr=[];
 for(let j=0;j<=3;j++){let x=0,y=0,N=1;
  for(let i=0;i<maps.length;i+=2){let a=maps[i],p=a.p,v=all[i][j],w=all[i+1][j],xr=mod((v+w)*inv(2,p),p),yr=mod((v-w)*inv(2*a.r,p),p);
   x+=N*mod((xr-x)*inv(N,p),p);y+=N*mod((yr-y)*inv(N,p),p);N*=p;}
  const bound=Math.floor(Math.sqrt(N/2));function rr(q){for(let d=1;d<=bound;d++){let m=mod(q*d,N);if(m>N/2)m-=N;if(Math.abs(m)<=bound)return [m,d]}return null}
  let R=rr(x),I=rr(y);if(!R||!I)return;arr.push([R,I]);
 }
 let den=arr.flat().reduce((n,x)=>n*x[1]/gcd(n,x[1]),1),M=arr.map(x=>x.map(([a,b])=>BigInt(a*den/b)));
 let t=tr(f.map(x=>x.map(BigInt)),M),cc=c.map(x=>x.map(BigInt));
 if(!t.every((x,j)=>eq(mul(x,cc[6]),mul(t[6],cc[j]))))return;
 let s=mul(t[6],[cc[6][0],-cc[6][1]]),denom=cc[6][0]**2n+3n*cc[6][1]**2n;
 hits.push({M:M.map(x=>x.map(String)),t:t.map(x=>x.map(String)),scalar:{n:s.map(String),d:String(denom)}});
}
function rec(i,a){if(i===opts.length){check(a);return}for(let x of opts[i])rec(i+1,[...a,x]);}
rec(0,[]);return hits;
}


function discEisenstein(f){
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[0],x[1]-y[1]],mul=(x,y)=>[x[0]*y[0]-3n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],norm=x=>x[0]*x[0]+3n*x[1]*x[1],neg=x=>[-x[0],-x[1]],zero=x=>x[0]===0n&&x[1]===0n,div=(a,b)=>{let n=norm(b),t=mul(a,[b[0],-b[1]]);if(t[0]%n||t[1]%n)throw Error("nonexact division");return [t[0]/n,t[1]/n];};
 f=f.map(x=>x.map(BigInt));
 if(zero(f[6]))throw Error("leading zero");
 let g=f.slice(1).map((v,i)=>[v[0]*BigInt(i+1),v[1]*BigInt(i+1)]);
 const n=6,m=5,N=n+m;
 let M=Array.from({length:N},()=>Array.from({length:N},()=>[0n,0n]));
 for(let i=0;i<m;i++)for(let j=0;j<=n;j++)M[i][i+j]=f[n-j];
 for(let i=0;i<n;i++)for(let j=0;j<=m;j++)M[m+i][i+j]=g[m-j];
 let last=[1n,0n],sign=1;
 for(let k=0;k<N-1;k++){
  if(zero(M[k][k])){let j=k+1;while(j<N&&zero(M[j][k]))j++;if(j===N)return [0n,0n];[M[j],M[k]]=[M[k],M[j]];sign=-sign;}
  let p=M[k][k];for(let i=k+1;i<N;i++)for(let j=k+1;j<N;j++)M[i][j]=div(sub(mul(M[i][j],p),mul(M[i][k],M[k][j])),last);
  for(let i=k+1;i<N;i++)M[i][k]=[0n,0n];last=p;
 }
 let d=div(M[N-1][N-1],f[6]);return sign===1?neg(d):d; // (-1)^15
}


function discIdentity10(net,disc){
const mul=(a,b)=>[a[0]*b[0]-3n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],scale=(a,k)=>[a[0]*k,a[1]*k],pow=(a,n)=>{let x=[1n,0n];while(n--)x=mul(a,x);return x},eq=(a,b)=>a.every((x,i)=>x===b[i]);
const coeff=net.map(row=>row.map(x=>x.map(y=>BigInt(y)/16000n))),rows=[];
for(let t=0;t<=40;t++){let u=BigInt(t),a=[-4n*u,2n-u*u],b=[u*u-2n,-2n*u],c=[u*u+2n,0n],xyz=[mul(a,a),mul(b,b),mul(a,b),mul(a,c),mul(b,c)],F=Array.from({length:7},(_,j)=>xyz.reduce((s,z,k)=>add(s,mul(z,coeff[k][j])),[0n,0n]));
let d=disc(F),p=scale(mul(pow(a,12),pow(sub(mul(a,a),scale(mul(b,b),25n)),4)),2n**24n*5n**10n*7n**30n);if(!eq(d,p))throw Error("identity "+t);rows.push({t,d:d.map(String)})}
return rows;
}


function compareSigned10(f,d,info,target,exclude){
 const mod=(x,p)=>(x%p+p)%p,mul=(x,y)=>[x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]];
 let F=f.map(x=>mul(x,d)),rows=[];
 for(let q of info){
  const p=q.p;if([2,3,5,7].includes(p)||exclude.includes(p))continue;
  let s=0;
  if(q.f===1){
   let r=mod(-2*q.b-1,p),ev=x=>mod(x[0]+r*x[1],p),sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),chi=x=>x===0?0:sq.has(x)?1:-1,ff=F.map(ev);
   s=chi(ff[6]);for(let x=0;x<p;x++){let t=0;for(let j=6;j>=0;j--)t=mod(t*x+ff[j],p);s+=chi(t)}
  }else if(q.f===2){
   let red=x=>x.map(y=>mod(y,p)),code=x=>x[0]*p+x[1],sq=new Set();
   for(let u=0;u<p;u++)for(let v=0;v<p;v++)sq.add(code(red(mul([u,v],[u,v]))));
   let chi=x=>{let z=code(red(x));return z===0?0:sq.has(z)?1:-1};
   s=chi(F[6]);for(let u=0;u<p;u++)for(let v=0;v<p;v++){let t=[0,0];for(let j=6;j>=0;j--)t=red(add(mul(t,[u,v]),F[j]));s+=chi(t)}
  }else continue;
  if(s!==-2*target[q.i])throw Error("signed discrepancy "+q.p+" expected "+target[q.i]+" actual "+(-s/2));
  rows.push({q,a:-s/2});
 }
 return rows;
}

function maps10b(f,c,primeinfo,exclude){
 const mod=(x,p)=>(x%p+p)%p;
 let out=[];
 for(let q of primeinfo.filter(q=>q.f===1&&[31,43,61,67,73,79].includes(q.p)&&!exclude.includes(q.p))){
  const p=q.p,r=mod(-2*q.b-1,p),ev=z=>mod(z[0]+r*z[1],p),F=f.map(ev),C=c.map(ev);
  if(F[6]===0||C[6]===0)continue;
  const conv=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=mod(z[i+j]+a[i]*b[j],p);return z};
  const pow=(a,n)=>{let z=[1];while(n--)z=conv(z,a);return z;};
  const power=Array.from({length:p},(_,a)=>Array.from({length:p},(_,b)=>Array.from({length:7},(_,k)=>pow([b,a],k))));
  const pairs=[];
  const check=(a,b,d,e)=>{
   if(mod(a*e-b*d,p)===0)return;
   let t=Array(7).fill(0);
   for(let k=0;k<=6;k++){
     let v=conv(power[a][b][k],power[d][e][6-k]);for(let j=0;j<=6;j++)t[j]=mod(t[j]+F[k]*v[j],p);
   }
   if(t[6]&&t.every((v,j)=>mod(v*C[6]-t[6]*C[j],p)===0))pairs.push([a,b,d,e]);
  };
  for(let b=0;b<p;b++)for(let d=0;d<p;d++)for(let e=0;e<p;e++)check(1,b,d,e);
  for(let d=0;d<p;d++)for(let e=0;e<p;e++)check(0,1,d,e);
  // remaining normalized forms are singular as first row zero
  out.push({...q,r,pairs});
  if(out.length>=6)break;
 }
 return out;
}


import fs from "node:fs/promises";
import {createHash} from "node:crypto";
const manifest=JSON.parse(await fs.readFile(new URL("./sources.json",import.meta.url),"utf8"));
async function source(path){
 const r=await fetch("https://raw.githubusercontent.com/"+manifest.repository+"/"+manifest.commit+"/"+path);
 if(!r.ok)throw Error("source unavailable "+r.status);
 const b=Buffer.from(await r.arrayBuffer()),sha=createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
 if(sha!==manifest.files[path])throw Error("Git blob identity mismatch");
 return b.toString("utf8");
}
const raw=await source("newforms/newforms.3.1-150000"),field=await source("fieldinfo/fieldinfo-3");
const inputs=manifest.lines.map(n=>{let a=raw.split("\n")[n-1].trim().split(/\s+/);return {label:a[0]+"-"+a[1]+"-"+a[2],a:JSON.parse(a.at(-1))}});
if(inputs.some((x,i)=>x.label!==manifest.labels[i]))throw Error("label mismatch");
const info=field.split("\n").slice(1).filter(s=>/^\d/.test(s)).map((s,i)=>{let [n,h,g,p,e,f]=s.split(/\s+/);return {i,n:+n,p:+p,b:JSON.parse(h)[1],f:+f}});
const net=makeNet10(),local=inputs.map((a,i)=>tables10(net.net,info,a.a,i===0?[13,19]:[37])),grids=local.map(x=>scan(x,20)),reduced=grids.map(reduce10);
if(Object.keys(reduced[0].js).join()!=="10,7,3"||Object.keys(reduced[1].js).join()!=="19,22,3")throw Error("unexpected j");
const curves=[eval10(net.net,[0,1],[1,1]),eval10(net.net,[-3,3],[1,3])];
const refs=[[[16,-4],[-12,-16],[16,-4],[-32,-8],[30,10],[-10,-2],[1,0]],[[-1800,-612],[342,-1158],[2706,-1038],[1044,500],[456,528],[0,0],[-75,104]]]; // Schembri 2019 CC BY 4.0 Theorem 1.1
const maps=curves.map((g,i)=>maps10(g.F,refs[i],info,i===0?[13,19]:[]));
const c3maps=maps10b(curves[1].F,refs[1],info,[]);
const exact=[recon10(curves[0].F,refs[0],maps[0],1),recon10(curves[1].F,refs[1],c3maps,0)];
if(exact.some(x=>x.length!==1))throw Error("nonunique algebraic reconstruction");
const signed=[compareSigned10(curves[0].F,[-189,70],info,inputs[0].a,[13,19]),compareSigned10(curves[1].F,[-141*777,25*777],info,inputs[1].a,[37])];
const disc=discIdentity10(net.net,discEisenstein);
console.log(JSON.stringify({net,grid:grids.map(g=>({B:g.B,total:g.total,counts:g.counts,hitCount:g.hits.length})),reduced,curves,maps,c3maps,exact,signed:signed.map(s=>({count:s.length})),discriminant:disc},null,2));
