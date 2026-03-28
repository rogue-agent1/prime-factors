#!/usr/bin/env python3
"""Prime factorization."""
import sys

def factorize(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors

def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: prime_factors.py <number> [--check]"); sys.exit(1)
    n = int(sys.argv[1])
    if '--check' in sys.argv:
        print(f"{n} is {'prime' if is_prime(n) else 'not prime'}")
    else:
        f = factorize(n)
        from collections import Counter
        c = Counter(f)
        expr = ' × '.join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(c.items()))
        print(f"{n} = {expr}")
