"use strict";
const assert=require("node:assert/strict");
const mod=(x,p)=>((x%p)+p)%p, coeff=[[3,4],[0,-10],[-9,8],[7,-1],[-6,-2],[0,4],[1,0]];
function ops(p,i){const zero=a=>a[0]===0&&a[1]===0,add=(a,b)=>[mod(a[0]+b[0],p),mod(a[1]+b[1],p)],neg=a=>[mod(-a[0],p),mod(-a[1],p)],mul=(a,b)=>[mod(a[0]*b[0]-a[1]*b[1],p),mod(a[0]*b[1]+a[1]*b[0],p)];const el=i===null?Array.from({length:p*p},(_,j)=>[j%p,Math.floor(j/p)]):Array.from({length:p},(_,j)=>[j,0]);const inv=a=>el.find(x=>{let r=mul(a,x);return r[0]===1&&r[1]===0});let f=i===null?coeff.map(x=>x.map(y=>mod(y,p))):coeff.map(([a,b])=>[mod(a+i*b,p),0]);return {zero,add,neg,mul,el,inv,f}}
function count(p,i){const {add,mul,el,f}=ops(p,i),freq=new Map();for(const y of el){let s=mul(y,y).join(",");freq.set(s,(freq.get(s)||0)+1)}let n=2;for(const x of el){let y=[0,0];for(let k=6;k>=0;k--)y=add(mul(y,x),f[k]);n+=freq.get(y.join(","))||0}return n;}
function gcddeg(p,i){const {zero,add,neg,mul,inv,f}=ops(p,i);const trim=a=>{while(a.length&&zero(a.at(-1)))a.pop();return a};let a=f,b=trim(f.slice(1).map((x,j)=>mul(x,[j+1,0])));const rem=(a,b)=>{a=a.map(x=>[...x]);while(a.length>=b.length){let n=a.length-b.length,c=mul(a.at(-1),inv(b.at(-1)));for(let j=0;j<b.length;j++)a[n+j]=add(a[n+j],neg(mul(c,b[j])));trim(a)}return a};while(b.length){[a,b]=[b,rem(a,b)]}return a.length-1;}
assert.equal(count(3,null),16);assert.equal(count(13,5),20);for(const [p,i,n] of [[3,null,0],[13,5,0],[5,2,0],[5,3,4],[37,6,4],[37,31,0]])assert.equal(gcddeg(p,i),n);
const pow=(a,n,p)=>{let r=1;while(n--)r=r*a%p;return r};
assert.equal(new Set(Array.from({length:4},(_,i)=>pow(2,i,5))).size,4);assert.equal(new Set(Array.from({length:36},(_,i)=>pow(2,i,37))).size,36);
assert.deepEqual([pow(2,3,5),pow(2,27,37),pow(2,26,37),pow(2,22,37)],[3,6,3,21]);
let valid=[],remain=[];for(let k=0;k<4;k++)for(let j=0;j<36;j++)if(mod(k+j,4)===1){valid.push([k,j]);if([12,24].includes(mod(27*k+26*j,36)))remain.push([k,j,mod(27*k+22*j,36)])}
assert.equal(valid.length,36);assert.deepEqual(remain,[[2,3,12],[2,15,24]]);assert.equal(1-9*3,-26);
console.log("point counts, branch gcds, 36 ray characters, and norm -26 verified");
