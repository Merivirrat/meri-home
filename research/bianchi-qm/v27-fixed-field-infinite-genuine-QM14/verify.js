"use strict";
const assert=require("node:assert/strict");
const a=8575n,b=428n,c=-852355n,d=91592n;
assert.equal(-107n*c*c*b*b*b,(a*a*a-26n*a*a*b-343n*a*b*b)*d*d);
assert.equal(b%107n,0n); assert.notEqual(b%(107n**2n),0n); assert.notEqual(a%107n,0n);
const count=p=>{let n=1;for(let x=0;x<p;x++)for(let y=0;y<p;y++)if(((y*y-x*x*x+26*x*x+343*x)%p+p)%p===0)n++;return n};
for(const [p,n] of [[11,12],[13,18],[23,24]]) {assert.equal(count(p),n);assert.equal(72%n,0);assert(Array.from({length:p},(_,w)=>w).some(w=>(w*w+107)%p===0));}
console.log("curve equation, 107 valuation, split primes and finite group orders verified");

const mod=(a,p)=>((a%p)+p)%p;
function inv(a,p){for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw Error("zero");}
function add(P,Q,p){if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q;if(x===u&&mod(y+v,p)===0)return null;let m=x===u?mod((3*x*x-52*x-343)*inv(2*y,p),p):mod((v-y)*inv(u-x,p),p);let z=mod(m*m+26-x-u,p);return [z,mod(m*(x-z)-y,p)];}
for(const [p,order] of [[11,3],[13,6],[23,3]]){for(let w=0;w<p;w++)if((w*w+107)%p===0){const P=[mod(8575*inv(428,p),p),mod(-852355*w*inv(91592,p),p)];let Q=null;for(let n=1;n<=order;n++){Q=add(P,Q,p);assert.equal(Q===null,n===order);}}}
console.log("exact residue orders 3,6,3 verified at both signs");
