import sys, os, glob
from math import gcd, isqrt

def _sieve(limit=1000):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if bs[i]:
            bs[i*i:limit+1:i] = b"\x00" * ((limit - i*i)//i + 1)
    return [i for i in range(limit + 1) if bs[i]]

SMALL = _sieve()
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_cache = {}

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def _rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    y = 2
    c = 1
    m = 128
    while True:
        g = 1
        r = 1
        q = 1
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1
        y += 1
        q = 1

def _factor_into(n, out):
    if n == 1:
        return
    cached = _cache.get(n)
    if cached is not None:
        out.extend(cached)
        return
    if is_prime(n):
        _cache[n] = (n,)
        out.append(n)
        return
    d = _rho(n)
    before = len(out)
    _factor_into(d, out)
    _factor_into(n // d, out)
    _cache[n] = tuple(sorted(out[before:]))

_full = {}

def factor(n):
    if n < 2:
        return []
    hit = _full.get(n)
    if hit is not None:
        return list(hit)
    original = n
    out = []
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            break
    if n > 1:
        _factor_into(n, out)
    out.sort()
    _full[original] = tuple(out)
    return out

def solve_text(text):
    nums = [int(t) for t in text.split()]
    return "\n".join(" ".join(map(str, factor(n))) for n in nums) + ("\n" if nums else "")

def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        for path in inputs:
            stem = os.path.basename(path)[:-3]
            with open(path, "r") as fh:
                result = solve_text(fh.read())
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", stem + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))

if __name__ == "__main__":
    main()
