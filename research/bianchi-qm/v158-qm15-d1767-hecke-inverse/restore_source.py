#!/usr/bin/env python3
"""Restore only the numerical input for the exact Hecke-field certificate.
No upstream data are redistributed."""
import argparse, ast, hashlib, pathlib, urllib.request
PIN="73d00de01edf963b8ed144f0ac8a9f9460155a96"
PATH="newforms/newforms.1767.1-15"
SHA="00b47fa611191f0402dd58e6e6e91314d62ee1d7"
URL=f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{PIN}/{PATH}"
P=argparse.ArgumentParser()
P.add_argument("--raw",type=pathlib.Path,help="Optional local copy of the exact pinned blob")
P.add_argument("--out",type=pathlib.Path,required=True)
P.add_argument("--with-acquired",action="store_true",help="Also add the four previously certified v68 scalar probes")
a=P.parse_args()
data=a.raw.read_bytes() if a.raw else urllib.request.urlopen(URL,timeout=60).read()
assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==SHA
rawrow=data.splitlines()[4]
assert hashlib.sha256(rawrow).hexdigest()=="5d33309f08b3523027820c2144429dcb445151739a2d30de90939d1ec8678756"
row=rawrow.decode("utf-8").split()
assert row[:3]==["2.0.1767.1","9.1","a"],row[:3]
vals=ast.literal_eval(row[-1])
assert len(vals)==26 and all(type(v) is int for v in vals)
# Own exact v68 extra mixed/principal Hecke probe results; not required.
acquired=[[157,45,10],[173,44,10],[197,88,-20],[241,49,-18]] if a.with_acquired else []
a.out.write_text("vals="+str(vals)+";\nacquired="+str(acquired)+";\n")
print("verified pinned Git blob",SHA,"line 5, label"," ".join(row[:3]),
      "stored",len(vals),"optional v68 probes",len(acquired))
