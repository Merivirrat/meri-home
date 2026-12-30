const rows=[{"p":2,"w":1,"N":2,"roots":1,"t":0},{"p":3,"w":0,"N":3,"roots":1,"t":0},{"p":5,"w":4,"N":5,"roots":2,"t":-1},{"p":5,"w":1,"N":5,"roots":2,"t":-1},{"p":7,"w":5,"N":7,"roots":2,"t":-3},{"p":7,"w":2,"N":7,"roots":2,"t":3},{"p":11,"w":6,"N":11,"roots":2,"t":1},{"p":11,"w":5,"N":11,"roots":2,"t":-1},{"p":13,"w":12,"N":13,"roots":2,"t":-1},{"p":13,"w":1,"N":13,"roots":2,"t":-1},{"p":19,"w":17,"N":19,"roots":2,"t":-1},{"p":19,"w":2,"N":19,"roots":2,"t":1},{"p":23,"w":20,"N":23,"roots":2,"t":4},{"p":23,"w":3,"N":23,"roots":2,"t":-4},{"p":29,"w":25,"N":29,"roots":2,"t":-1},{"p":29,"w":4,"N":29,"roots":2,"t":-1},{"p":43,"w":0,"N":43,"roots":1,"t":0},{"p":47,"w":24,"N":47,"roots":2,"t":7},{"p":47,"w":23,"N":47,"roots":2,"t":-7},{"p":59,"w":44,"N":59,"roots":2,"t":-8},{"p":59,"w":15,"N":59,"roots":2,"t":8},{"p":83,"w":55,"N":83,"roots":2,"t":1},{"p":83,"w":28,"N":83,"roots":2,"t":-1},{"p":89,"w":82,"N":89,"roots":2,"t":-14},{"p":89,"w":7,"N":89,"roots":2,"t":-14}];
function classify(row){
 const {p,w,N,t}=row;if(p===2)return null;
 const mod=x=>((x%p)+p)%p;
 const g=[12,mod(3-w),mod(-1),1];
 const evalp=(f,x)=>f.reduceRight((s,c)=>mod(s*x+c),0);
 const der=[g[1],2*g[2],3];
 const roots=[];for(let x=0;x<p;x++)if(evalp(g,x)===0)roots.push(x);
 if(roots.some(x=>evalp(der,x)===0))return {...row,skipped:true};
 const split=roots.length===3;if(roots.length!==0&&roots.length!==3)throw Error("bad cubic");
 if(split!==(t%2===0))throw Error("parity mismatch");
 if(split && (1-t+N)%4!==0)throw Error("C3 split mismatch");
 return {...row,order:split?1:3};
}
const actual=rows.map(classify).filter(Boolean),counts={1:0,3:0,skipped:0};for(const r of actual){if(r.skipped)counts.skipped++;else counts[r.order]++}console.log(JSON.stringify({good:actual.length,counts,skipped:actual.filter(r=>r.skipped)},null,2));