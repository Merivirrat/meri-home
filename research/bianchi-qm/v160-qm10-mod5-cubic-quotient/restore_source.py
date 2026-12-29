import argparse,ast,hashlib,pathlib,json,urllib.request
p=argparse.ArgumentParser();p.add_argument("--raw",type=pathlib.Path);p.add_argument("--out",type=pathlib.Path,required=True);a=p.parse_args()
url="https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.170.1-100"
data=a.raw.read_bytes() if a.raw else urllib.request.urlopen(url,timeout=60).read()
assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()=="11aa30de574d5e41e5096e67032809283487a335"
row=data.splitlines()[0].decode().split();assert row[:3]==["2.0.680.1","9.1","a"]
vals=ast.literal_eval(row[-1]);assert len(vals)==26 and all(type(v) is int for v in vals)
assert hashlib.sha256(json.dumps(vals,separators=(",",":")).encode()).hexdigest()=="1a3043c4f966aad045ce8f770d3c006cfd382fa79f56939ce816085d6679dd6b"
a.out.write_text("vals="+str(vals)+";\n");print("Verified pinned 26 Hecke coefficients; local input only.")
