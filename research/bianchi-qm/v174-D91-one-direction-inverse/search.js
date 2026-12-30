// Local direction sieve for D91 v60, using only known Hecke traces and cubic resolvent.
// This is a finite control; singular/bad reduction residues are retained as unknown.
const rows=[{"p":29,"w":27,"N":29,"roots":2,"t":-5},{"p":29,"w":3,"N":29,"roots":2,"t":-5},{"p":31,"w":20,"N":31,"roots":2,"t":-7},{"p":31,"w":12,"N":31,"roots":2,"t":7},{"p":53,"w":48,"N":53,"roots":2,"t":5},{"p":53,"w":6,"N":53,"roots":2,"t":5},{"p":59,"w":43,"N":59,"roots":2,"t":8},{"p":59,"w":17,"N":59,"roots":2,"t":-8},{"p":73,"w":55,"N":73,"roots":2,"t":-13},{"p":73,"w":19,"N":73,"roots":2,"t":13},{"p":79,"w":72,"N":79,"roots":2,"t":-3},{"p":79,"w":8,"N":79,"roots":2,"t":-3},{"p":83,"w":51,"N":83,"roots":2,"t":7},{"p":83,"w":33,"N":83,"roots":2,"t":-7},{"p":97,"w":76,"N":97,"roots":2,"t":3},{"p":97,"w":22,"N":97,"roots":2,"t":-3},{"p":107,"w":56,"N":107,"roots":2,"t":2},{"p":107,"w":52,"N":107,"roots":2,"t":2},{"p":127,"w":67,"N":127,"roots":2,"t":18},{"p":127,"w":61,"N":127,"roots":2,"t":18},{"p":179,"w":167,"N":179,"roots":2,"t":19},{"p":179,"w":13,"N":179,"roots":2,"t":19},{"p":223,"w":128,"N":223,"roots":2,"t":21},{"p":223,"w":96,"N":223,"roots":2,"t":-21},{"p":227,"w":162,"N":227,"roots":2,"t":-14},{"p":227,"w":66,"N":227,"roots":2,"t":14},{"p":241,"w":174,"N":241,"roots":2,"t":23},{"p":241,"w":68,"N":241,"roots":2,"t":-23},{"p":271,"w":235,"N":271,"roots":2,"t":30},{"p":271,"w":37,"N":271,"roots":2,"t":-30},{"p":293,"w":184,"N":293,"roots":2,"t":29},{"p":293,"w":110,"N":293,"roots":2,"t":-29},{"p":337,"w":229,"N":337,"roots":2,"t":-7},{"p":337,"w":109,"N":337,"roots":2,"t":-7},{"p":347,"w":182,"N":347,"roots":2,"t":-16},{"p":347,"w":166,"N":347,"roots":2,"t":-16},{"p":389,"w":291,"N":389,"roots":2,"t":8},{"p":389,"w":99,"N":389,"roots":2,"t":8},{"p":409,"w":297,"N":409,"roots":2,"t":-3},{"p":409,"w":113,"N":409,"roots":2,"t":3},{"p":443,"w":423,"N":443,"roots":2,"t":31},{"p":443,"w":21,"N":443,"roots":2,"t":31},{"p":461,"w":259,"N":461,"roots":2,"t":20},{"p":461,"w":203,"N":461,"roots":2,"t":-20},{"p":491,"w":256,"N":491,"roots":2,"t":14},{"p":491,"w":236,"N":491,"roots":2,"t":14},{"p":509,"w":450,"N":509,"roots":2,"t":-1},{"p":509,"w":60,"N":509,"roots":2,"t":1}];
function run(row){
 const {p,w:a,t:trace}=row,mod=x=>((x%p)+p)%p,inv=a=>{a=mod(a);for(let i=1;i<p;i++)if(mod(a*i)===1)return i;throw Error("nonunit")},c0=3,c1=mod(-a-5),c2=mod(a-2);
 const tr=v=>mod(3*v[0]+(2-a)*v[1]+(-9-a)*v[2]);
 const add=(a,b)=>a.map((v,i)=>mod(v+b[i])),scale=(a,k)=>a.map(v=>mod(v*k));
 const mul=(a,b)=>{let c=Array(5).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);for(let k=4;k>=3;k--){let v=c[k];c[k-1]=mod(c[k-1]-v*c2);c[k-2]=mod(c[k-2]-v*c1);c[k-3]=mod(c[k-3]-v*c0)}return c.slice(0,3)};
 const bas=[[1,0,0],[0,1,0],[0,0,1]],one=bas[0];
 const det=v=>{const [x,y,z]=bas.map(e=>mul(v,e));return mod(x[0]*(y[1]*z[2]-y[2]*z[1])-y[0]*(x[1]*z[2]-x[2]*z[1])+z[0]*(x[1]*y[2]-x[2]*y[1]))};
 const e1=[mod((a-2)*inv(3)),1,0],e2=[mod((9+a)*inv(3)),0,1];
 const trim=x=>{x=x.map(mod);while(x.length&&x.at(-1)===0)x.pop();return x};
 const rem=(f,g)=>{f=trim(f);g=trim(g);let lead=inv(g.at(-1));while(f.length>=g.length){let d=f.length-g.length,k=mod(f.at(-1)*lead);for(let j=0;j<g.length;j++)f[j+d]=mod(f[j+d]-k*g[j]);f=trim(f)}return f};
 const gcd=(f,g)=>{while(g.length)[f,g]=[g,rem(f,g)];return trim(f)};
 const g=[c0,c1,c2,1];if(gcd(g,[c1,2*c2,3]).length!==1)return null;
 const sq=new Map;for(let i=0;i<p;i++)sq.set(i*i%p,i);
 const roots=[];for(let T=0;T<p;T++)if(mod(T*T*T+c2*T*T+c1*T+c0)===0)roots.push(T);const dRed=[mod(-a),mod(2*a-6),4];const ev=(coeff,t)=>coeff.reduceRight((s,c)=>mod(s*t+c),0);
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
const num=[];for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++)num.push([x,y]);
const dens=[];for(let x=-6;x<=6;x++)for(let y=-6;y<=6;y++)if(x>0||x===0&&y>0)dens.push([x,y]);
for(const T of tables){const md=v=>((v%T.p)+T.p)%T.p;T.nv=Uint16Array.from(num,([x,y])=>md(x+y*T.a));T.dv=Uint16Array.from(dens,([x,y])=>md(x+y*T.a));T.masks=Array.from({length:T.p},(_,d)=>{let m=new Uint8Array(T.p);if(d===0){if(T.allow.includes(T.p))m.fill(1);m[0]=1}else for(const t of T.allow)if(t!==T.p)m[md(t*d)]=1;return m})}
const survivors=[],passcounts=Array(tables.length).fill(0);
for(let j=0;j<dens.length;j++){const masks=tables.map(T=>T.masks[T.dv[j]]);for(let k=0;k<num.length;k++){let i=0;for(;i<tables.length;i++){if(!masks[i][tables[i].nv[k]])break;passcounts[i]++}if(i===tables.length)survivors.push([num[k],dens[j]])}}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a}
const distinct=new Map;for(const [[x,y],[u,v]] of survivors){const d=u*u+u*v+23*v*v,s=x*(u+v)+23*y*v,t=-x*v+y*u,h=gcd(gcd(s,t),d);distinct.set([s/h,t/h,d/h].join(","),[s/h,t/h,d/h]);}
const out={num:num.length,dens:dens.length,pairs:num.length*dens.length,passed_raw:survivors.length,distinct:[...distinct.values()],passcounts,filters:tables.map(x=>[x.p,x.a,x.allow.length])};
console.log(JSON.stringify(out,null,2));