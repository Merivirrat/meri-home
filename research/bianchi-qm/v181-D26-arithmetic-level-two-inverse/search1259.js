const rows=[[3,0,3,0],[3,1,3,-1],[2,-1,4,-4],[5,0,5,0],[5,1,5,0],[7,0,7,2],[7,1,7,2],[17,11,17,-1],[17,7,17,1],[23,18,23,-1],[23,6,23,1],[37,22,37,-4],[37,16,37,-4],[43,35,43,1],[43,9,43,1],[53,46,53,-7],[53,8,53,7],[61,37,61,-9],[61,25,61,-9],[67,63,67,-7],[67,5,67,-7],[71,58,71,-13],[71,14,71,13],[73,55,73,12],[73,19,73,12]];
const md=(x,p)=>((x%p)+p)%p;
function sieve(row){let [p,a,N,t]=row;if(p===2||p===3&&a===0||a===-1)return null;
const sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),allow=[p];
for(let j=0;j<p;j++){const s=j*j%p,f=md(-2*s*s*s+19*s*s-24*s-169,p);if(!s||!f){allow.push(j);continue;}if(!sq.has(f))continue;
let nr=0;for(let z=0;z<p;z++)if(md(z**4+(4*s-26)*z*z+8*s*z+169-28*s,p)===0)nr++;
if((t%2===0)===(nr!==1)&&((1-t+N)%4===0)===(nr===4))allow.push(j);}
return {p,a,t,allow}}
const tables=rows.map(sieve).filter(Boolean).sort((a,b)=>a.allow.length/a.p-b.allow.length/b.p);
const raw=[],cnt=Array(tables.length).fill(0);
for(let u=0;u<=6;u++)for(let v=-6;v<=6;v++)if(u>0||u===0&&v>0)for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++)if(x||y){let i=0;for(;i<tables.length;i++){let {p,a,allow}=tables[i],n=md(x+y*a,p),d=md(u+v*a,p);if(!allow.some(j=>j===p?d===0:md(j*d,p)===n)&&!(n===0&&d===0))break;cnt[i]++}if(i===tables.length)raw.push([x,y,u,v])}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
let uniq=new Map;for(let [x,y,u,v] of raw){let D=u*u+u*v+315*v*v, A=x*(u+v)+315*y*v,B=y*u-x*v,g=gcd(gcd(A,B),D);A/=g;B/=g;D/=g; if(A<0||A===0&&B<0){A=-A;B=-B}uniq.set([A,B,D].join(","),[A,B,D])}console.log({tables:tables.map(z=>[z.p,z.a,z.allow.length]),cnt,raw:raw.length,uniq:[...uniq.values()]});
