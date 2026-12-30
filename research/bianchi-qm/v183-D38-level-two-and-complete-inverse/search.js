const rows=[[3,0,3,0],[3,1,3,-1],[2,-1,4,-4],[5,3,5,0],[7,6,7,2],[7,2,7,2],[13,11,13,4],[13,3,13,4],[23,17,23,-3],[23,7,23,3],[29,24,29,4],[29,6,29,-4],[31,23,31,3],[31,9,31,3],[37,21,37,-5],[37,17,37,-5],[53,43,53,-9],[53,11,53,9],[59,42,59,2],[59,18,59,-2],[61,35,61,-11],[61,27,61,-11],[79,68,79,-11],[79,12,79,-11],[83,82,83,3],[83,2,83,-3]];
const md=(x,p)=>((x%p)+p)%p;
function sieve(row){let [p,a,N,t]=row;if(p===2||p===3&&a===0||a===-1)return null;
const sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),allow=[p];
for(let j=0;j<p;j++){const s=j*j%p,f=md(-16*s*s*s-59*s*s-82*s-19,p);if(!s||!f){allow.push(j);continue;}if(!sq.has(f))continue;
let nr=0;for(let z=0;z<p;z++)if(md(z**4+10*z*z+8*z-3-16*s,p)===0)nr++;
if((t%2===0)===(nr!==1)&&((1-t+N)%4===0)===(nr===4))allow.push(j);}
return {p,a,t,allow}}
const tables=rows.map(sieve).filter(Boolean).sort((a,b)=>a.allow.length/a.p-b.allow.length/b.p);
const raw=[],cnt=Array(tables.length).fill(0);
for(let u=0;u<=6;u++)for(let v=-6;v<=6;v++)if(u>0||u===0&&v>0)for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++)if(x||y){let i=0;for(;i<tables.length;i++){let {p,a,allow}=tables[i],n=md(x+y*a,p),d=md(u+v*a,p);if(!allow.some(j=>j===p?d===0:md(j*d,p)===n)&&!(n===0&&d===0))break;cnt[i]++}if(i===tables.length)raw.push([x,y,u,v])}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
let uniq=new Map;for(let [x,y,u,v] of raw){let D=u*u+u*v+579*v*v, A=x*(u+v)+579*y*v,B=y*u-x*v,g=gcd(gcd(A,B),D);A/=g;B/=g;D/=g; if(A<0||A===0&&B<0){A=-A;B=-B}uniq.set([A,B,D].join(","),[A,B,D])}console.log({tables:tables.map(z=>[z.p,z.a,z.allow.length]),cnt,raw:raw.length,uniq:[...uniq.values()]});
