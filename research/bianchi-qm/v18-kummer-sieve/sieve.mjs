// Node.js >=18: node sieve.mjs > replay.json

function parseForms(raw,field,dim){
 const forms=raw.trim().split("\n").slice(0,100).map((s,k)=>{
   const a=s.trim().split(/\s+/);
   return {line:k+1,label:a[0]+"-"+a[1]+"-"+a[2],data:a.slice(3,-1),traces:JSON.parse(a.at(-1))};
 }).filter(f=>f.data.at(-1)==="x");
 const primeinfo=field.split("\n").slice(1).filter(s=>/^\d/.test(s)).map((s,i)=>{
   let [n,h,g,p,e,f]=s.split(/\s+/);return {i,n:+n,p:+p,b:JSON.parse(h)[1],f:+f};
 });
 const training=[13,17,29,37,41,5];
 const selected=forms.filter(x=>x.data[2]==="0"&&x.data[3]==="0"&&training.every(p=>Number(x.label.split("-")[1].split(".")[0])%p!==0)).filter(x=>primeinfo.some((v,i)=>v.f===1&&v.p!==2&&primeinfo[i+1]?.p===v.p&&Number(x.label.split("-")[1].split(".")[0])%v.p!==0&&x.traces[i]**2!==x.traces[i+1]**2));
 const input={targets:selected.map(t=>({label:t.label,line:t.line,n:Number(t.label.split("-")[1].split(".")[0]),traces:t.traces.slice(0,primeinfo.length)})),primeinfo,training,H:8};
 return {input,forms,dimlines:dim.split("\n").slice(0,600)};
}

function search(input){
const {targets,primeinfo,training:pp,H}=input;
const mod=(x,p)=>(x%p+p)%p,key=(a,b)=>a*b+","+ (a*a+b*b),labkey=(a,b)=>a+","+b;
const ks=pp.map(p=>primeinfo.filter(t=>t.p===p));
let root={},labelRoot={};
function insert(root,keys,label){let node=root;for(let k of keys){node[k]??={};node=node[k]}(node.labels??=[]).push(label)}
for(let t of targets){insert(root,ks.map(k=>key(t.traces[k[0].i],t.traces[k[1].i])),t.label);insert(labelRoot,ks.map(k=>labkey(t.traces[k[0].i],t.traces[k[1].i])),t.label)}
let local=ks.map((k,index)=>{
 let p=pp[index],sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),l=x=>{x=mod(x,p);return x===0?0:sq.has(x)?1:-1};
 let tr=new Int16Array(p*p);
 for(let a=0;a<p;a++)for(let b=0;b<p;b++){
   if(mod(4*a*a*a+27*b*b,p)===0){tr[a*p+b]=999;continue}
   let s=0;for(let x=0;x<p;x++)s+=l(x*x*x+a*x+b);tr[a*p+b]=-s;
 }
 return {p,r:mod(-k[0].b,p),tr};
});
const vals=[],small2=[],small3=[];
for(let a=-H;a<=H;a++)for(let b=-H;b<=H;b++)vals.push([a,b]);
for(let a=0;a<=1;a++)for(let b=0;b<=1;b++)small2.push([a,b]);
for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)small3.push([a,b]);
let counts=Array(pp.length).fill(0),lc=Array(pp.length).fill(0),hits=[];
let total=0;
for(let a1 of small2)for(let a2 of small3)for(let a3 of small2){
 const pre=local.map(({p,r,tr})=>{
  function prep(r){
   const ev=v=>mod(v[0]+r*v[1],p);
   const c1=ev(a1),c2=ev(a2),c3=ev(a3),b2=mod(c1*c1+4*c2,p);
   let a4s=vals.map(v=>{let b4=mod(2*ev(v)+c1*c3,p),c4=mod(b2*b2-24*b4,p),c60=mod(-b2*b2*b2+36*b2*b4-216*c3*c3,p);return [mod(-27*c4,p)*p,mod(-54*c60,p)]});
   let a6s=vals.map(v=>mod(54*864*ev(v),p));
   return [a4s,a6s];
  }
  return {p,tr,L:prep(r),R:prep(p-r)};
 });
 for(let i=0;i<vals.length;i++)for(let j=0;j<vals.length;j++){
  total++;
  let node=root,ln=labelRoot;
  for(let k=0;k<pre.length;k++){
   let {p,tr,L,R}=pre[k],a=tr[L[0][i][0]+(L[0][i][1]+L[1][j])%p],b=tr[R[0][i][0]+(R[0][i][1]+R[1][j])%p];
   if(a===999||b===999)break;
   if(ln){ln=ln[labkey(a,b)];if(ln)lc[k]++}
   node=node[key(a,b)];if(!node)break;counts[k]++;
   if(k===pre.length-1)hits.push({coeff:[a1,a2,a3,vals[i],vals[j]],labels:node.labels,labelled:ln?.labels??[]});
  }
 }
}
return {total,counts,labelledCounts:lc,hits};
}

function validate(input,output){
const {targets,primeinfo,training}=input, mod=(a,p)=>(a%p+p)%p;
const mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,k)=>[x[0]*k,x[1]*k],sq=x=>mul(x,x);
const norm=x=>x[0]*x[0]+x[1]*x[1];
function invs([a1,a2,a3,a4,a6]){
 let b2=add(sq(a1),scale(a2,4)),b4=add(mul(a1,a3),scale(a4,2)),b6=add(sq(a3),scale(a6,4));
 let b8=add(add(add(mul(sq(a1),a6),scale(mul(a2,a6),4)),add(scale(mul(mul(a1,a3),a4),-1),mul(a2,sq(a3)))),scale(sq(a4),-1));
 let c4=add(sq(b2),scale(b4,-24)),c6=add(add(scale(mul(sq(b2),b2),-1),scale(mul(b2,b4),36)),scale(b6,-216));
 let d=add(add(scale(mul(sq(b2),b8),-1),scale(mul(sq(b4),b4),-8)),add(scale(sq(b6),-27),scale(mul(mul(b2,b4),b6),9)));
 if(norm(add(add(mul(sq(c4),c4),scale(sq(c6),-1)),scale(d,-1728))))throw Error("invariants");
 return {b2,b4,b6,c4,c6,delta:d,normDelta:norm(d)};
}
const data=primeinfo.map(t=>{
 const p=t.p;
 if(t.f===1){let r=mod(-t.b,p),ss=new Set(Array.from({length:p},(_,i)=>i*i%p));return {...t,r,ss}}
 let ss=new Set();for(let a=0;a<p;a++)for(let b=0;b<p;b++)ss.add(mod(a*a-b*b,p)*p+mod(2*a*b,p));return {...t,ss};
});
function trace(coeff,I,t){
 const p=t.p;
 if(t.f===1){
  let ev=v=>mod(v[0]+v[1]*t.r,p);
  if(ev(I.delta)===0)return null;
  if(p===2){let n=1;let [a1,a2,a3,a4,a6]=coeff.map(ev);for(let x=0;x<2;x++)for(let y=0;y<2;y++)if(mod(y*y+a1*x*y+a3*y-x*x*x-a2*x*x-a4*x-a6,2)===0)n++;return 3-n;}
  let [b2,b4,b6]=[I.b2,I.b4,I.b6].map(ev),s=0;
  for(let x=0;x<p;x++){let h=mod(4*x*x*x+b2*x*x+2*b4*x+b6,p);s+=h===0?0:t.ss.has(h)?1:-1}
  return -s;
 }
 const red=v=>[mod(v[0],p),mod(v[1],p)];
 if(red(I.delta).every(v=>v===0))return null;
 let [b2,b4,b6]=[I.b2,I.b4,I.b6].map(red),s=0;
 for(let a=0;a<p;a++)for(let b=0;b<p;b++){let x=[a,b],x2=sq(x),h=red(add(add(scale(mul(x2,x),4),mul(b2,x2)),add(scale(mul(b4,x),2),b6)));
  s+=h[0]===0&&h[1]===0?0:t.ss.has(h[0]*p+h[1])?1:-1}
 return -s;
}
let full=[],asaiFull=[],stats={inertAndSplitGood:0,matchedLabels:0,failed:0,asaiOnly:0},allLabelCounts={};
for(let h of output.hits){
 const I=invs(h.coeff),t0=targets.find(t=>t.label===h.labels[0]),N=t0.n;
 let vals=data.map(t=>N%t.p===0?null:trace(h.coeff,I,t));
 // For every rational p where all places are good, independently verify signed Asai data.
 let ok=true,compared=0,inert=0;
 for(let i=0;i<data.length;i++){
  let t=data[i];
  if(N%t.p===0||t.p===2)continue;
  if(t.f===2){if(vals[i]!==t0.traces[i]){ok=false;break}inert++;compared++;}
  else{
   if(data[i+1]?.p!==t.p)continue;
   let a=vals[i],b=vals[i+1],c=t0.traces[i],d=t0.traces[i+1];if(a===null||b===null||a*b!==c*d||a*a+b*b!==c*c+d*d){ok=false;break}
   compared++;i++;
  }
 }
 if(ok){asaiFull.push({coeff:h.coeff,labels:h.labels,compared,inert,invariants:I});stats.inertAndSplitGood++}
 let matched=[];
 for(let l of h.labels){
  const t=targets.find(x=>x.label===l);let n=0,agree=true;
  for(let i=0;i<data.length;i++)if(t.n%data[i].p!==0){n++;if(vals[i]!==t.traces[i]){agree=false;break}}
  if(agree){matched.push({label:l,n});allLabelCounts[l]=(allLabelCounts[l]??0)+1}
 }
 if(matched.length){full.push({coeff:h.coeff,labels:matched,compared,inert,invariants:I});stats.matchedLabels+=matched.length}
 else if(ok)stats.asaiOnly++;else stats.failed++;
}
return {stats,allLabelCounts,full,asaiFull};
}

function certify(input,full,forms,dimlines,newspace){
const {targets,primeinfo}=input, mod=(x,p)=>(x%p+p)%p;
const rep={};
for(const h of full.full)for(const l of h.labels){const g=rep[l.label];if(!g||h.invariants.normDelta<g.invariants.normDelta)rep[l.label]=h}
function sf(n){let a=Math.abs(n),z=1;for(let p=2;p*p<=a;p++){let e=0;while(a%p===0){a/=p;e^=1}if(e)z*=p}return -z*a}
let out=[],rows=[],seen=new Set();
const mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,k)=>[x[0]*k,x[1]*k];
for(const label of Object.keys(rep).sort()){
 let h=rep[label],t=targets.find(x=>x.label===label),f=forms.find(x=>x.label===label),I=h.invariants;
 let match=f.data[0].match(/^\((\d+)\+(\d*)i\)$/),a=+match[1],b=Number(match[2]||1),N=a*a+b*b;
 let H=Array.from({length:N},(_,i)=>i).find(i=>mod(a-b*i,N)===0),p=N%2===0?N/2:N;
 let i=dimlines.findIndex(s=>s.trim().split(/\s+/)[2]===N+"."+H+".1");
 if(i<0)throw Error("dimension not found");
 let dim=Number(dimlines[i].trim().split(/\s+/)[5]),level=label.split("-")[1],nd=newspace.find(x=>x.level===level);
 if(dim!==Number(nd.content.split("\n")[0].split(" ").at(-1)))throw Error("newspace disagreement");
 let delta=I.delta,c4=I.c4,c6=I.c6;
 if(mod(delta[0]-H%p*delta[1],p)!==0||mod(delta[0]+H%p*delta[1],p)===0||I.normDelta%(p*p)===0)throw Error("conductor odd prime");
 if(N%2===0&&((c4[0]+c4[1])%2===0||I.normDelta%2!==0))throw Error("conductor at 2");
 if(N%2===1&&I.normDelta%2===0)throw Error("bad 2");
 let n=I.normDelta;while(n%2===0)n/=2;if(n!==p)throw Error("extra primes");
 const competing=forms.filter(f=>f.label.split("-")[1]===level);
 if(competing.length!==dim)throw Error("not all published eigenforms");
 let q=dim===1?null:primeinfo.find(q=>q.p!==2&&N%q.p!==0&&competing.every(f=>f.label===label||f.traces[q.i]!==t.traces[q.i]));
 if(dim>1&&!q)throw Error("missing separator");
 let fs=[],diff=null;
 for(let i=0;i<primeinfo.length;i++){let p=primeinfo[i].p;if(primeinfo[i].f!==1||p===2||N%p===0)continue;let a=t.traces[i];if(a%p!==0){fs.push({p,i,field:sf(a*a-4*p),a});if(primeinfo[i+1]?.p===p){let b=t.traces[i+1];if(b%p!==0&&sf(b*b-4*p)!==sf(a*a-4*p))diff??={p,a,b,field1:sf(a*a-4*p),field2:sf(b*b-4*p)}}}}
 let f1=fs[0],f2=fs.find(x=>x.field!==f1.field);if(!f2||!diff)throw Error("ordinary field witness absent");
 let {b2,b4,b6}=I;
 out.push({label,coeff:h.coeff,delta,norm:I.normDelta,n:h.labels.find(x=>x.label===label).n,nonCM:[f1,f2],nonIsogenous:diff,gen:[a,b],hnf:[N,H,1],dim,dimLine:i+1,dimSHA:nd.sha,separator:q?{prime:q,trace:t.traces[q.i],other:competing.find(f=>f.label!==label).traces[q.i]}:null,b2,b4,b6,c4,c6});
 let groups=new Map();
 for(let q of primeinfo){if(q.p>53||q.p===2||N%q.p===0)continue;if(!groups.has(q.p))groups.set(q.p,[]);groups.get(q.p).push(q)}
 let sig=[...groups].map(([p,qs])=>qs.length===1?t.traces[qs[0].i]:t.traces[qs[0].i]*t.traces[qs[1].i]+":"+(t.traces[qs[0].i]**2+t.traces[qs[1].i]**2)).join("|");
 if(seen.has(sig))continue;seen.add(sig);
 for(let [p,qs] of groups){let squares=new Set(Array.from({length:p},(_,i)=>i*i%p)),ct=0;
  for(let u=0;u<p;u++)for(let w=0;w<p;w++){let x=[u,w],x2=mul(x,x),f=add(add(scale(mul(x2,x),4),mul(b2,x2)),add(scale(mul(b4,x),2),b6)),z=mod(mod(f[0],p)**2+mod(f[1],p)**2,p);ct+=z===0?1:squares.has(z)?2:0;}
  let tr=qs.length===1?-t.traces[qs[0].i]:t.traces[qs[0].i]*t.traces[qs[1].i];if(ct!==p*p+tr)throw Error("direct Kummer count mismatch");
  rows.push({label,p,split:qs.length===2,chart:ct,trace:tr});
 }
}
const bi=x=>x.map(BigInt),gMul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],pow=(a,n)=>{let b=[1n,0n];while(n--)b=gMul(b,a);return b},norm=x=>x[0]*x[0]+x[1]*x[1],sqrt=n=>{if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x;x=y;}},isSq=n=>n>=0n&&sqrt(n)**2n===n;
function gaussSq(z){let [a,b]=z,r=sqrt(norm(z));return r*r===norm(z)&&(r+a)%2n===0n&&(r-a)%2n===0n&&isSq((r+a)/2n)&&isSq((r-a)/2n)}
const jj=(a,b)=>eq(gMul(pow(bi(a.c4),3),bi(b.delta)),gMul(pow(bi(b.c4),3),bi(a.delta)));
let twists=[];
for(let h of full.asaiFull.filter(h=>!full.full.some(g=>JSON.stringify(g.coeff)===JSON.stringify(h.coeff)))){
 let found=false;
 for(let g of full.full.filter(g=>g.labels.some(l=>h.labels.includes(l.label)))){
  let a=h.invariants,b=g.invariants;if(!jj(a,b))continue;
  let z=gMul(gMul(bi(a.c6),bi(b.c4)),gMul(bi(b.c6),bi(a.c4)));
  let relation=gaussSq(z)?1:gaussSq(gMul(z,[2n,0n]))?2:0;
  if(!relation)continue;
  twists.push({coeff:h.coeff,labels:h.labels,label:g.labels[0].label,twist:relation,gaussRepresentative:z.map(String),normDelta:a.normDelta,referenceNormDelta:b.normDelta});found=true;break;
 }
 if(!found)throw Error("unexplained Asai-only match");
}
return {certificates:out,chartChecks:rows,twists};
}

import fs from "node:fs/promises";
import {createHash} from "node:crypto";
const manifest=JSON.parse(await fs.readFile(new URL("./sources.json",import.meta.url),"utf8"));
async function source(path){
 const res=await fetch("https://raw.githubusercontent.com/"+manifest.repository+"/"+manifest.commit+"/"+path);
 if(!res.ok)throw Error("source unavailable: "+path+" "+res.status);
 const bytes=Buffer.from(await res.arrayBuffer());
 const sha=createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");
 if(sha!==manifest.files[path])throw Error("Git blob SHA mismatch: "+path);
 return bytes.toString("utf8");
}
const raw=await source("newforms/newforms.1.1-100000"),field=await source("fieldinfo/fieldinfo-1"),dim=await source("dims/dimtabeis.1.all.newdims");
const {input,forms,dimlines}=parseForms(raw,field,dim);
const newspace=await Promise.all(Object.keys(manifest.files).filter(p=>p.startsWith("newspace-data/")).map(async p=>({level:p.split("/").at(-1),content:await source(p),sha:manifest.files[p]})));
const s=search(input),val=validate(input,s),v=certify(input,val,forms,dimlines,newspace);
console.log(JSON.stringify({box:s.total,training:input.training,stageAsai:s.counts,stageLabelled:s.labelledCounts,initialHits:s.hits.length,validation:val.stats,labels:val.allLabelCounts,...v},null,2));
