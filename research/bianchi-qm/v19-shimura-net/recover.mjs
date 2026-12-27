
function reconstructMaps(maps){
 const mod=(x,p)=>(x%p+p)%p,inv=(a,p)=>{for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw Error("no inverse");};
 let arr=[[1,0],[0,1]]; // first matrix entry 1+0i expressed below as rational
 arr=[[[1,1],[0,1]]];
 for(let j=1;j<=3;j++){let x=0,y=0,N=1;for(let i=0;i<maps.length;i+=2){let a=maps[i],b=maps[i+1],p=a.p;if(a.pairs.length!==1||b.pairs.length!==1)throw Error("ambiguous");
 let v=a.pairs[0][j],w=b.pairs[0][j],xr=mod((v+w)*inv(2,p),p),yr=mod((v-w)*inv(2*a.r,p),p);
 x+=N*mod((xr-x)*inv(N,p),p);y+=N*mod((yr-y)*inv(N,p),p);N*=p;}
 function rr(n){for(let d=1;d<=80;d++){let m=mod(n*d,N);if(m>N/2)m-=N;if(Math.abs(m)<=80)return [m,d]}throw Error("rational reconstruction");}
 arr.push([rr(x),rr(y)]);
 }
 const gcd=(a,b)=>{while(b){let r=a%b;a=b;b=r}return a};
 let den=arr.flat().reduce((n,x)=>n*x[1]/gcd(n,x[1]),1);
 return arr.map(x=>x.map(([a,b])=>a*den/b));
}
// Node.js >=18, node recover.mjs > replay.json

function makeNet(){
const gadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],gscale=(a,k)=>[a[0]*k,a[1]*k],gmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
add=(a,b)=>[gadd(a[0],b[0]),gadd(a[1],b[1])],
scale=(a,k)=>[gscale(a[0],k),gscale(a[1],k)],
mul=(a,b)=>[gadd(gmul(a[0],b[0]),gscale(gmul(a[1],b[1]),-6)),gadd(gmul(a[0],b[1]),gmul(a[1],b[0]))],
pow=(a,n)=>{let r=[[1,0],[0,0]];while(n--)r=mul(r,a);return r;},
one=[[1,0],[0,0]],z=[[0,0],[1,0]],h=[[0,2],[1,0]],hb=[[0,2],[-1,0]],zero=[[0,0],[0,0]];
function bin(n,k){if(k<0||k>n)return 0;let b=1;for(let j=1;j<=k;j++)b=b*(n-j+1)/j;return b;}
const m=[3,3,2,2,1,1,0],l=[
 [scale(one,-4),scale(z,-4),zero],[zero,zero,scale(one,24)],[scale(one,84),scale(z,-36),zero],
 [zero,zero,scale(one,-16)],[scale(one,84),scale(z,36),zero],[zero,zero,scale(one,24)],[scale(one,-4),scale(z,4),zero]
];
let p=[0,1,2].map(()=>Array.from({length:7},()=>zero));
for(let k=0;k<=6;k++){
 const f=k>=3?scale(pow(h,k-3),2**m[k]):scale(pow(hb,3-k),2**(m[k]+k-3));
 for(let i=0;i<=6;i++){// coeff X^i Z^(6-i)
  let kx=0;for(let j=0;j<=k;j++)kx+=(-1)**(k-j)*bin(k,j)*bin(6-k,i-j);
  let coeff=scale(pow(z,6-i),kx);
  for(let v=0;v<3;v++)p[v][i]=add(p[v][i],mul(mul(f,l[k][v]),coeff));
 }
}
if(p.flat().some(x=>x[1].some(a=>a!==0)))throw Error("descent failed");
let net=p.map(row=>row.map(x=>x[0]));
// divide by a common square to reduce (calculate gcd)
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let r=a%b;a=b;b=r}return a};
const g=net.flat(2).reduce(gcd,0);
return {net,g};
}


function tables(net,primeinfo,a){
const mod=(x,p)=>(x%p+p)%p;
net=net.map(row=>row.map(v=>v.map(x=>x/1024)));
const primes=primeinfo.filter(t=>t.p!==2&&t.p!==5&&t.p!==37&&t.f===1&&t.p<=197);
function gcd(f,g,p){
 const trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f};
 const inv=a=>{for(let i=1;i<p;i++)if(a*i%p===1)return i;throw Error("inv")};
 f=trim(f.slice());g=trim(g.slice());
 while(g.length){let v=inv(g.at(-1));while(f.length>=g.length){let j=f.length-g.length,s=f.at(-1)*v%p;for(let k=0;k<g.length;k++)f[j+k]=mod(f[j+k]-s*g[k],p);trim(f)}let r=f;f=g;g=r;}return f.length-1;
}
return primes.map(q=>{
 let p=q.p,r=mod(-q.b,p),sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),chi=x=>x===0?0:sq.has(x)?1:-1;
 let coeff=net.map(row=>row.map(x=>mod(x[0]+r*x[1],p))),res=[];
 for(let tau=0;tau<=p;tau++){let u=tau===p?1:tau,v=tau===p?0:1,xyz=[mod(r*(3*v*v-u*u),p),mod(-2*r*u*v,p),mod(u*u+3*v*v,p)];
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


function reduceHits(scan){
 const g=(x,y)=>{x=x<0n?-x:x;y=y<0n?-y:y;while(y){let r=x%y;x=y;y=r}return x;};
 const mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,k)=>[x[0]*k,x[1]*k],sq=x=>mul(x,x),conj=x=>[x[0],-x[1]],norm=x=>x[0]*x[0]+x[1]*x[1];
 function frac(n,d){let x=mul(n,conj(d)),y=norm(d),k=g(g(x[0],x[1]),y);return [x[0]/k,x[1]/k,y/k].map(String)}
 let ts={},js={};
 for(let h of scan.hits){
  let u=h.u.map(BigInt),v=h.v.map(BigInt),t=frac(u,v),A=add(scale(sq(v),3n),scale(sq(u),-1n)),j=frac(scale(mul(sq(u),sq(v)),64n),scale(sq(A),9n));
  let key=t.join(","),jk=j.join(","),score=Math.max(...h.u.map(Math.abs),...h.v.map(Math.abs));
  if(!ts[key]||score<ts[key].height)ts[key]={...h,t,j,height:score};
  js[jk]??=[];if(!js[jk].includes(key))js[jk].push(key);
 }
 return {ts:Object.values(ts),js};
}


function evaluateNet(net,u,v){
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,k)=>[x[0]*k,x[1]*k],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],sq=x=>mul(x,x);
 let xyz=[mul([0,1],add(scale(sq(v),3),scale(sq(u),-1))),mul([0,-2],mul(u,v)),add(sq(u),scale(sq(v),3))];
 const f=Array.from({length:7},(_,j)=>xyz.reduce((s,w,k)=>add(s,mul(w,scale(net[k][j],1/1024))),[0,0]));
 return {xyz,f};
}


function modMaps(f,c,primeinfo){
 const mod=(x,p)=>(x%p+p)%p;
 let out=[];
 for(let q of primeinfo.filter(q=>q.f===1&&[13,17,29,41,53].includes(q.p))){
  const p=q.p,r=mod(-q.b,p),ev=z=>mod(z[0]+r*z[1],p),F=f.map(ev),C=c.map(ev);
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


function transform(f,c,M){
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
 const conv=(a,b)=>{let z=Array.from({length:a.length+b.length-1},()=>[0,0]);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z};
 const pow=(a,n)=>{let z=[[1,0]];while(n--)z=conv(z,a);return z;};
 let t=Array.from({length:7},()=>[0,0]);for(let k=0;k<=6;k++){let p=conv(pow([M[1],M[0]],k),pow([M[3],M[2]],6-k));for(let j=0;j<=6;j++)t[j]=add(t[j],mul(f[k],p[j]))}
 let s=t[6],ok=t.every((x,j)=>x.every((a,b)=>a===mul(s,c[j])[b]));
 return {M,t,scale:s,ok};
}


function discGaussian(f){
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[0],x[1]-y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],norm=x=>x[0]*x[0]+x[1]*x[1],neg=x=>[-x[0],-x[1]],zero=x=>x[0]===0n&&x[1]===0n,div=(a,b)=>{let n=norm(b),t=mul(a,[b[0],-b[1]]);if(t[0]%n||t[1]%n)throw Error("nonexact division");return [t[0]/n,t[1]/n];};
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


function signedTwists(f,primeinfo,targets){
 const mod=(x,p)=>(x%p+p)%p,gens=[[0,1],[1,1],[2,1],[1,6]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 let classes=[];for(let n=0;n<16;n++){let d=[1,0];for(let i=0;i<4;i++)if((n>>i)&1)d=mul(d,gens[i]);classes.push({n,d})}
 let checks=[];for(let q of primeinfo){
  let p=q.p;if([2,3,5,37].includes(p))continue;
  let s=0,signs=[];
  if(q.f===1){
   let r=mod(-q.b,p),ev=v=>mod(v[0]+r*v[1],p),sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),chi=x=>x===0?0:sq.has(x)?1:-1,F=f.map(ev);
   s=chi(F[6]);for(let x=0;x<p;x++){let y=0;for(let k=6;k>=0;k--)y=mod(y*x+F[k],p);s+=chi(y);}
   signs=classes.map(d=>chi(ev(d.d)));
  }else{
   const red=v=>v.map(a=>mod(a,p)),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],code=v=>v[0]*p+v[1];let sq=new Set();
   for(let x=0;x<p;x++)for(let y=0;y<p;y++)sq.add(code(red(mul([x,y],[x,y]))));
   let chi=v=>{let t=code(red(v));return t===0?0:sq.has(t)?1:-1};
   s=chi(f[6]);for(let x=0;x<p;x++)for(let y=0;y<p;y++){let z=[0,0];for(let k=6;k>=0;k--)z=red(add(mul(z,[x,y]),f[k]));s+=chi(z);}
   signs=classes.map(d=>chi(d.d));
  }
  if(s%2)throw Error("not twice trace");
  let a=-s/2;checks.push({q,a,signs,targets:targets.map(t=>t[q.i])});
 }
 let result=targets.map((t,i)=>classes.filter(c=>checks.every(q=>q.a*q.signs[c.n]===q.targets[i])));
 return {classes,result,checks};
}


function sunitSearch(tables,H){
 const pi=[[1n,1n],[3n,0n],[2n,1n],[1n,6n]],units=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]];
 const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],scale=(a,k)=>[a[0]*k,a[1]*k],sq=a=>mul(a,a),norm=a=>a[0]*a[0]+a[1]*a[1];
 const pow=(a,n)=>{let r=[1n,0n];while(n--)r=mul(r,a);return r};
 const powers=pi.map(p=>Array.from({length:H+1},(_,i)=>pow(p,i)));
 function factor(w){if(norm(w)===0n)return null;let e=[];for(let p of pi){let n=norm(p),k=0;for(;;){let z=mul(w,[p[0],-p[1]]);if(z[0]%n||z[1]%n)break;w=[z[0]/n,z[1]/n];k++;}e.push(k)}return norm(w)===1n?e:null;}
 const mod=(a,p)=>Number((a%BigInt(p)+BigInt(p))%BigInt(p)),inv=(a,p)=>{for(let b=1;b<p;b++)if(a*b%p===1)return b;throw Error("inv")};
 let count=0,sunit=[],hits=[];
 for(let a=-H;a<=H;a++)for(let b=-H;b<=H;b++)for(let c=-H;c<=H;c++)for(let d=-H;d<=H;d++){
  let e=[a,b,c,d],u=[1n,0n],v=[1n,0n];
  e.forEach((n,k)=>{if(n>=0)u=mul(u,powers[k][n]);else v=mul(v,powers[k][-n]);});
  for(let i=0;i<4;i++){
   count++;let U=mul(u,units[i]),W=add(scale(sq(v),3n),scale(sq(U),-1n)),fact=factor(W);
   if(!fact)continue;
   let row={exponents:e,unit:i,u:U.map(String),v:v.map(String),factor:fact};sunit.push(row);
   let ok=true,n=0;for(let q of tables){let x=mod(U[0]+BigInt(q.r)*U[1],q.p),y=mod(v[0]+BigInt(q.r)*v[1],q.p);if(!x&&!y)continue;
    let tau=y?x*inv(y,q.p)%q.p:q.p;
    if(q.res[tau]===0){ok=false;break}if(q.res[tau]===1)n++;
   }
   if(ok&&n>=20)hits.push({...row,checks:n});
  }
 }
 return {H,count,sunit,hits};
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
const raw=await source("newforms/newforms.1.1-100000"),field=await source("fieldinfo/fieldinfo-1");
const inputs=manifest.lines.map(n=>{let a=raw.split("\n")[n-1].trim().split(/\s+/);return {label:a[0]+"-"+a[1]+"-"+a[2],a:JSON.parse(a.at(-1))}});
if(inputs.some((x,i)=>x.label!==manifest.labels[i]))throw Error("label mismatch");
const primeinfo=field.split("\n").slice(1).filter(s=>/^\d/.test(s)).map((s,i)=>{let [n,h,g,p,e,f]=s.split(/\s+/);return {i,n:+n,p:+p,b:JSON.parse(h)[1],f:+f}});
const net=makeNet(),local=tables(net.net,primeinfo,inputs[0].a),grid=scan(local,20),reduced=reduceHits(grid),units=sunitSearch(local,6);
if(Object.keys(reduced.js).length!==1||Object.keys(reduced.js)[0]!=="228,704,1369")throw Error("unexpected j");
const candidate=evaluateNet(net.net,[2,1],[3,0]),f=candidate.f.map(x=>x.map(z=>-z/54));
const ref=[[3,4],[0,-10],[-9,8],[7,-1],[-6,-2],[0,4],[1,0]]; // Schembri (2019), CC BY 4.0, Theorem 1.1, C1
const maps=modMaps(f,ref,primeinfo),isom=transform(f,ref,reconstructMaps(maps));
if(!isom.ok)throw Error("exact twist isomorphism failed");
const twists=signedTwists(f,primeinfo,inputs.map(x=>x.a)),rows=[];
for(let t=0;t<=20;t++){let g=evaluateNet(net.net,[t,0],[1,0]),d=discGaussian(g.f),a=BigInt(g.xyz[0][1]),b=BigInt(g.xyz[1][1]),rhs=-(2n**14n*3n**24n)*a**4n*b**6n;if(d[0]!==rhs||d[1]!==0n)throw Error("disc identity");rows.push({t,discriminant:d.map(String)})}
const discriminant={rows,example:discGaussian(candidate.f).map(String)};
console.log(JSON.stringify({net,grid:{B:grid.B,total:grid.total,counts:grid.counts,hitCount:grid.hits.length},reduced,units:{H:units.H,count:units.count,sunitCount:units.sunit.length,hits:units.hits},candidate,f,maps,isom,twists:{results:twists.result,goodPrimeCount:twists.checks.length},discriminant},null,2));
