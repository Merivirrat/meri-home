// Node.js (no dependencies). Exact small-field point counts, not a general recognition proof.
const mod=(x,p)=>((x%p)+p)%p;
function count(p,i) {
  let n=1;
  for(let x=0;x<p;x++) for(let y=0;y<p;y++)
    if(mod(y*y-x*x*x-i*x-1,p)===0) n++;
  return n;
}
function countInert(p){
  const add=(x,y)=>[mod(x[0]+y[0],p),mod(x[1]+y[1],p)];
  const mul=(x,y)=>[mod(x[0]*y[0]-x[1]*y[1],p),mod(x[0]*y[1]+x[1]*y[0],p)];
  const id=x=>x[0]+p*x[1], sq=new Map();
  for(let a=0;a<p;a++)for(let b=0;b<p;b++){
    const k=id(mul([a,b],[a,b]));sq.set(k,(sq.get(k)||0)+1);
  }
  let n=1;
  for(let a=0;a<p;a++)for(let b=0;b<p;b++){
    let x=[a,b], v=add(add(mul(mul(x,x),x),mul([0,1],x)),[1,0]);
    n+=sq.get(id(v))||0;
  }
  return n;
}
const checks=[];
for(const p of [13,17,29,37,41,53,61,73,89,97]){
  const i=Array.from({length:p},(_,x)=>x).find(x=>x*x%p===p-1);
  const A=p+1-count(p,i), B=p+1-count(p,p-i);
  const e=[A*B,p*(A*A+B*B)-2*p*p,p*p*A*B,p**4];
  const U=(e[1]+2*p*p)/p;
  if(U+2*e[0] !== (A+B)**2||U-2*e[0] !== (A-B)**2) throw Error("square check");
  if(p===13 && (A!==6||B!==-2||String(e)!=="-12,182,-2028,28561")) throw Error("p=13");
  checks.push({p,split:true,i,A,B,e});
}
for(const p of [3,7,11,19,23,31,43]){
  const n=countInert(p), a=p*p+1-n;
  if(p===3 && (n!==13||a!==-3)) throw Error("p=3");
  checks.push({p,split:false,n,a,positiveAsai:[1,-a,0,a*p*p,-(p**4)]});
}
console.log(JSON.stringify(checks,null,2));
