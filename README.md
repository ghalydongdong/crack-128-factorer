# crack-128-factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ghalydongdong/crack-128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ghalydongdong/crack-128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast prime factorization for up to 128 integers below 2^62. Reads `/input/<id>.in` (stdin fallback) and writes prime factors in non-decreasing order, one line per input, to `/output/<id>.out`.

Method: small-factor stripping by trial division with sieved primes, deterministic Miller-Rabin for 64-bit integers, Brent's Pollard Rho with batched gcd, and result caching for repeated inputs.

Local measurement: a 128-number batch containing 25 hard semiprimes (products of ~31-bit primes) plus 103 random numbers below 2^62 ran in about 0.18 s per run on the development machine (Python 3.12). Fuzzed against brute-force factorization on 807 values including hard semiprimes and large primes, with product and ordering checks on every output line.

Run: `python3 main.py`
