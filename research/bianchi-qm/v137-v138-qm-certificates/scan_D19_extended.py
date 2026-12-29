"""Reproduce all field-19 results (first 100 traces, rational eigensystems).

Usage: python scan_D19_extended.py newforms.19.1-15000 > catalog-D19-extended.csv
Pinned input: JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96,
newforms/newforms.19.1-15000, blob 7471bdf4e62a258a012d0d99c18905ea3de1d7f5.
Requires sympy.
"""
import ast
import csv
import hashlib
import math
import pathlib
import sys

import sympy as s

raw = pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "7471bdf4e62a258a012d0d99c18905ea3de1d7f5"
seq = []
for p in s.primerange(2, 2000):
    k = int(s.kronecker_symbol(-19, p))
    if k == 1:
        seq.extend([(p,p,1), (p,p,1)])
    elif k == 0:
        seq.append((p,p,0))
    else:
        seq.append((p*p,p,-1))
seq.sort()

def U(a, q, m):
    x, y = 2, a
    for _ in range(2, m+1):
        x, y = y, a*y-q*x
    return y if m else x

def square_q_l(d, ell):
    if d == 0:
        return False  # zero discriminant is not an exclusion
    v = 0
    while d % ell == 0:
        d //= ell
        v += 1
    return v % 2 == 0 and (d % 8 == 1 if ell == 2 else s.legendre_symbol(d % ell, ell) == 1)

def difference(k,p,q,a,b,m):
    if k == 1:
        return U(a,p,m)-U(b,p,m)
    if k == -1:
        return U(a,q,m)-2*p**m
    return U(a,p,2*m)-2*p**m

def joined(items):
    return ";".join(map(str,items))

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["label","bc","cm","gcd_split","gcd_all","factors","after_norm","after_square","n_nonzero"])
n = 0
for line in raw.decode().splitlines():
    v = line.split()
    if not v:
        continue
    try:
        a = ast.literal_eval(v[-1])
    except (ValueError,SyntaxError):
        continue
    if not isinstance(a,list) or not all(isinstance(x,int) for x in a):
        continue
    a = a[:100]
    N = int(v[1].split(".")[0])
    g = gs = nz = 0
    tests = []
    good = []
    for j,(q,p,k) in enumerate(seq[:len(a)]):
        if N % p == 0:
            continue  # conservatively skip both split primes over p if either is bad
        assert a[j]**2 <= 4*q
        good.append((p,a[j]**2-4*q))
        if k == 1:
            if j+1 >= len(a) or seq[j+1] != seq[j] or (j>0 and seq[j-1] == seq[j]):
                continue
            b = a[j+1]
        else:
            b = None
        test = (k,p,q,a[j],b)
        tests.append(test)
        d = difference(*test,12)
        g = math.gcd(g,p*d)
        nz += d != 0
        if k == 1:
            gs = math.gcd(gs,p*d)
    factors = sorted(s.factorint(g)) if g else []
    norm = [ell for ell in factors
            if all(p == ell or difference(k,p,q,u,b,math.gcd(12,ell+1)) % ell == 0
                   for k,p,q,u,b in tests)]
    schur = [ell for ell in norm if all(p == ell or not square_q_l(d,ell) for p,d in good)]
    writer.writerow(["-".join(v[:3]),v[5],v[6],gs,g,joined(factors),joined(norm),joined(schur),nz])
    n += 1
assert n == 3983
