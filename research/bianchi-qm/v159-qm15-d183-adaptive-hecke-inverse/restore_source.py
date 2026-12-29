#!/usr/bin/env python3
"""Fetch only local trace inputs; upstream arrays are not redistributed."""
import argparse,ast,hashlib,pathlib,urllib.request
PIN="73d00de01edf963b8ed144f0ac8a9f9460155a96"
SHA="8dc1233924182a35514c085d99fd8fa619f8307f"
URL=f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{PIN}/newforms/newforms.183.1-100"
ROWS=[
 (7,"9.1","a","422f1df43514fa998823f28ed7f829a10e54bcf2b6f9ca3602e3695aa4903e20"),
 (8,"9.1","b","d94538ea114bc12979199c936fd81c3cf667d361db181c598c769c89073767f5"),
 (9,"16.1","a","d933f3c44fd5e36fa1013570ec3228e900beebfd76efc72cc1c0ba06c6346e15"),
 (10,"16.1","b","6c5639f8363607e7caa5ba98a430ee367b422f77ab6c0b78291037795af75816"),
 (11,"16.5","a","aaa1e3e949ad06b5ba2df4a37fdfb6016c0f29a866e63beda8f4859e0e8ff59f"),
 (12,"16.5","b","80ec8083c2050d1f11d1b97cc10096c2b51fac01b2d6d86ae350a79a2e27a25a"),
]
p=argparse.ArgumentParser();p.add_argument("--raw",type=pathlib.Path);p.add_argument("--out",type=pathlib.Path,required=True);a=p.parse_args()
data=a.raw.read_bytes() if a.raw else urllib.request.urlopen(URL,timeout=60).read()
assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==SHA
a.out.mkdir(parents=True,exist_ok=True)
for i,lev,suffix,digest in ROWS:
    row=data.splitlines()[i-1];assert hashlib.sha256(row).hexdigest()==digest
    fields=row.decode().split();assert fields[:3]==["2.0.183.1",lev,suffix]
    assert fields[4:7]==["2","-15","0"]
    vals=ast.literal_eval(fields[-1]);assert len(vals)==100 and all(type(v) is int for v in vals)
    (a.out/f"local-input-{i}.gp").write_text(f"vals={vals}; acquired=[];\n")
    print("verified",i,lev,suffix,len(vals))
print("source Git SHA",SHA)
