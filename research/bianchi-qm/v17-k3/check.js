// Node.js: node check.js > replay.json
// All integer operations in this bounded test are exact (< 2^53).
function calculate() {
const mod=(x,p)=>((x%p)+p)%p;
let rows=[];
for(let p=3;p<=199;p+=2){
 if(Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(d=>p%d===0)||[5,17].includes(p))continue;
 const sq=new Set(Array.from({length:p},(_,i)=>i*i%p));
 const leg=n=>{n=mod(n,p);return n===0?0:sq.has(n)?1:-1};
 let affine=0;
 for(let u=0;u<p;u++)for(let v=0;v<p;v++){
  let R=mod(u*u*u-3*u*v*v+u-v+1,p),I=mod(3*u*u*v-v*v*v+u+v,p);
  affine+=1+leg(R*R+I*I);
 }
 if(p%4===1){
  let r=Array.from({length:p},(_,i)=>i).find(i=>i*i%p===p-1);
  let count=t=>{let s=0,z=1;for(let x=0;x<p;x++){
   let n=mod(x*x*x+(1+t)*x+1,p);s+=leg(n);z+=Number(n===0);
  }return [-s,z]};
  let [a,t]=count(r),[b,w]=count(p-r);
  if(affine!==p*p+a*b)throw Error("split "+p);
  rows.push({p,type:"split",i:r,a,b,trace:a*b,affine,torsion:t*w,projective:p*p+1+2*p+a*b+p*t*w,poly:[1,-a*b,p*(a*a+b*b-2*p),-p*p*a*b,p**4]});
 }else{
  let squares=new Set();
  for(let u=0;u<p;u++)for(let v=0;v<p;v++)squares.add(mod(u*u-v*v,p)*p+mod(2*u*v,p));
  let s=0,t=1;
  // Independent enumeration of F_{p^2} squares and elliptic points.
  for(let u=0;u<p;u++)for(let v=0;v<p;v++){
   let R=mod(u*u*u-3*u*v*v+u-v+1,p),I=mod(3*u*u*v-v*v*v+u+v,p),n=R*p+I;
   if(n===0)t++;else s+=squares.has(n)?1:-1;
  }
  let a=-s;
  if(affine!==p*p-a)throw Error("inert "+p);
  rows.push({p,type:"inert",a,trace:-a,affine,torsion:t,projective:p*p+1-a+p*t,poly:[1,a,0,-a*p*p,-(p**4)]});
 }
}
return rows;
}
console.log(JSON.stringify(calculate(), null, 2));
