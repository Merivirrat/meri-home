"""Exact integer check of the uniform trace-order rank bound in §6."""
from fractions import Fraction
from math import comb
for h in range(1, 101):
    direct = sum(comb(h, k) * 9 ** (h-k) *
                 sum((2*j+1)**2 for j in range(k+1))
                 for k in range(h+1)) - h * 9 ** (h-1)
    closed = (10**h * (1 + Fraction(9*h, 10) +
                       Fraction(2*h*(h-1), 25) +
                       Fraction(h*(h-1)*(h-2), 750)) - h*9**(h-1))
    assert direct == closed
    if h <= 10:
        print(h, direct, 18**h)
print("PASS closed expression at h=1..100")
