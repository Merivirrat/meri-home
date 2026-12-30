// Local direction sieve for v36, using only known Hecke traces and cubic resolvent.
// This is a finite control; singular/bad reduction residues are retained as unknown.
const rows=[{"p":7,"w":6,"N":7,"t":3},{"p":7,"w":2,"N":7,"t":3},{"p":11,"w":9,"N":11,"t":-1},{"p":11,"w":3,"N":11,"t":5},{"p":73,"w":51,"N":73,"t":-4},{"p":73,"w":23,"N":73,"t":-5},{"p":83,"w":46,"N":83,"t":-7},{"p":83,"w":38,"N":83,"t":14},{"p":101,"w":75,"N":101,"t":11},{"p":101,"w":27,"N":101,"t":11},{"p":131,"w":106,"N":131,"t":-7},{"p":131,"w":26,"N":131,"t":-17},{"p":149,"w":91,"N":149,"t":5},{"p":149,"w":59,"N":149,"t":-20},{"p":197,"w":151,"N":197,"t":-1},{"p":197,"w":47,"N":197,"t":8},{"p":199,"w":129,"N":199,"t":-10},{"p":199,"w":71,"N":199,"t":4},{"p":251,"w":199,"N":251,"t":11},{"p":251,"w":53,"N":251,"t":-13},{"p":271,"w":228,"N":271,"t":-22},{"p":271,"w":44,"N":271,"t":-19},{"p":313,"w":274,"N":313,"t":0},{"p":313,"w":40,"N":313,"t":33},{"p":347,"w":329,"N":347,"t":13},{"p":347,"w":19,"N":347,"t":-10},{"p":367,"w":304,"N":367,"t":-23},{"p":367,"w":64,"N":367,"t":-11},{"p":389,"w":221,"N":389,"t":16},{"p":389,"w":169,"N":389,"t":-10}];
function run(row){
 const {p,w:a,t:trace}=row,mod=x=>((x%p)+p)%p,inv=a=>{a=mod(a);for(let i=1;i<p;i++)if(mod(a*i)===1)return i;throw Error("nonunit")},c0=mod(-89-10*a),c1=mod(1-2*a),c2=1;
 const tr=v=>mod(3*v[0]-v[1]+(-1+4*a)*v[2]);
 const add=(a,b)=>a.map((v,i)=>mod(v+b[i])),scale=(a,k)=>a.map(v=>mod(v*k));
 const mul=(a,b)=>{let c=Array(5).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);for(let k=4;k>=3;k--){let v=c[k];c[k-1]=mod(c[k-1]-v);c[k-2]=mod(c[k-2]-v*c1);c[k-3]=mod(c[k-3]-v*c0)}return c.slice(0,3)};
 const bas=[[1,0,0],[0,1,0],[0,0,1]],one=bas[0];
 const det=v=>{const [x,y,z]=bas.map(e=>mul(v,e));return mod(x[0]*(y[1]*z[2]-y[2]*z[1])-y[0]*(x[1]*z[2]-x[2]*z[1])+z[0]*(x[1]*y[2]-x[2]*y[1]))};
 const e1=[inv(3),1,0],e2=[mod((1-4*a)*inv(3)),0,1];
 const trim=x=>{x=x.map(mod);while(x.length&&x.at(-1)===0)x.pop();return x};
 const rem=(f,g)=>{f=trim(f);g=trim(g);let lead=inv(g.at(-1));while(f.length>=g.length){let d=f.length-g.length,k=mod(f.at(-1)*lead);for(let j=0;j<g.length;j++)f[j+d]=mod(f[j+d]-k*g[j]);f=trim(f)}return f};
 const gcd=(f,g)=>{while(g.length)[f,g]=[g,rem(f,g)];return trim(f)};
 const g=[c0,c1,c2,1];if(gcd(g,[c1,2,3]).length!==1)return null;
 const sq=new Map;for(let i=0;i<p;i++)sq.set(i*i%p,i);
 const roots=[];for(let T=0;T<p;T++)if(mod(T*T*T+T*T+c1*T+c0)===0)roots.push(T);const dRed=p===1451?null:[mod((-5890-175*a)*inv(1451)),mod((-1370-122*a)*inv(1451)),mod((-259-4*a)*inv(1451))];const ev=(coeff,t)=>coeff.reduceRight((s,c)=>mod(s*t+c),0);
 const countBG=h=>{const tt=mod(9*h*h-32),n=mod(3*h-4),f=trim([-(tt**3)*(4+3*h),6*tt**3,3*tt**2*(28-9*h),-4*tt**2,3*tt*(28+9*h),6*tt,n]);
 if(f.length<6||gcd(f,trim(f.slice(1).map((x,i)=>x*(i+1)))).length!==1)return null;
 let npts=0;const ev=x=>f.reduceRight((s,c)=>mod(s*x+c),0);for(let x=0;x<p;x++){let y=ev(x);npts+=y===0?1:sq.has(y)?2:0}
 npts+=f.length%2===0?1:sq.has(f.at(-1))?2:0;
 return (p+1-npts)/2};
 const allow=[],unknown=[],strict=[];
 for(let q=0;q<=p;q++){
   const b=q===p?e1:add(scale(e1,q),e2),N=det(b),T=mod(tr(mul(b,b))*inv(2));if(!N||!T){allow.push(q);unknown.push(q);continue;}
   const v=add(one,scale(b,mod(T*inv(N))));
   if(tr(v)!==3%p||det(v)!==1)throw Error("param identities");
   if(roots.length===3&&dRed&&roots.some(T=>{const z=ev(dRed,T),vv=ev(v,T);return z!==0&&vv!==0&&!sq.has(mod(vv*inv(z)))}))continue;
   const e=mod((9-tr(mul(v,v)))*inv(2)),r=mod(e-3);
   if(!r){allow.push(q);unknown.push(q);continue;}
   if(!sq.has(r))continue;
   const j=mod(4*inv(r)),h=sq.get(mod(-6*j));if(h===undefined)continue;
   const counts=[countBG(h),countBG(mod(-h))];
   if(counts.includes(null)){allow.push(q);unknown.push(q);continue;}
   if(counts.some(x=>Math.abs(x)===Math.abs(trace))){allow.push(q);strict.push(q);}
 }
 return {p,a,trace,allow,unknown,strict};
}
const tables=rows.map(run).filter(Boolean).sort((a,b)=>(a.allow.length/(a.p+1))-(b.allow.length/(b.p+1)));
const num=[];for(let x=-90;x<=90;x++)for(let y=-90;y<=90;y++)num.push([x,y]);
const dens=[];for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++)if(x>0||x===0&&y>0)dens.push([x,y]);
for(const T of tables){const md=v=>((v%T.p)+T.p)%T.p;T.nv=Uint16Array.from(num,([x,y])=>md(x+y*T.a));T.dv=Uint16Array.from(dens,([x,y])=>md(x+y*T.a));T.masks=Array.from({length:T.p},(_,d)=>{let m=new Uint8Array(T.p);if(d===0){if(T.allow.includes(T.p))m.fill(1);m[0]=1}else for(const t of T.allow)if(t!==T.p)m[md(t*d)]=1;return m})}
const survivors=[],passcounts=Array(tables.length).fill(0);
for(let j=0;j<dens.length;j++){const masks=tables.map(T=>T.masks[T.dv[j]]);for(let k=0;k<num.length;k++){let i=0;for(;i<tables.length;i++){if(!masks[i][tables[i].nv[k]])break;passcounts[i]++}if(i===tables.length)survivors.push([num[k],dens[j]])}}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a}
const distinct=new Map;for(const [[x,y],[u,v]] of survivors){const d=u*u+u*v+5*v*v,s=x*(u+v)+5*y*v,t=-x*v+y*u,h=gcd(gcd(s,t),d);distinct.set([s/h,t/h,d/h].join(","),[s/h,t/h,d/h]);}
const out={num:num.length,dens:dens.length,pairs:num.length*dens.length,passed_raw:survivors.length,distinct:[...distinct.values()],passcounts,filters:tables.map(x=>[x.p,x.a,x.allow.length])};
console.log(JSON.stringify(out,null,2));