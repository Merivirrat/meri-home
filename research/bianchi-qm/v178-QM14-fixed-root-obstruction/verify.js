const add=(...ps)=>ps.reduce((a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n)),[]),sc=(a,k)=>a.map(x=>x*BigInt(k)),mul=(a,b)=>{let r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r},eq=(a,b)=>add(a,sc(b,-1)).every(x=>x===0n),pow=(a,n)=>Array(n).fill(a).reduce(mul,[1n]);
const f=[2n,-6n,3n,4n,4n],j2=[0n,0n,2n,2n,1n];const p=add(sc(pow(j2,2),16),sc(j2,-13),[8n]);
const M1=[-2n,1n],M2=[-1n,4n];const trans=add(...f.map((a,i)=>sc(mul(pow(M1,i),pow(M2,4-i)),a)));
const q=f.map(v=>-v).reverse(),[a,b,c,d,e]=q,I=12n*a*e-3n*b*d+c*c,J=72n*a*c*e+9n*b*c*d-27n*a*d*d-27n*b*b*e-2n*c*c*c;
// 3f = 3(2r²+r−1)²+2(3r−1)²+1.
const pos=eq(sc(f,3),add(sc(pow([-1n,1n,2n],2),3),sc(pow([-1n,3n],2),2),[1n]));
const npoints=p=>{let n=1;for(let x=0;x<p;x++)for(let y=0;y<p;y++)if((y*y-x*(x*x-18*x+49))%p===0)n++;return n};
const counts=[3,5,11,13].map(npoints);
if(!eq(p,mul(pow([2n,3n,2n],2),f))||!eq(trans,sc(f,49))||!pos||I!==177n||J!==3726n||-27n*I!==-59n*3n**4n||-27n*J!==-138n*3n**6n||counts.toString()!=="4,4,16,12")throw Error("identity failure");
console.log({factor:true,mobius:true,positive:true,I:String(I),J:String(J),counts});