# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ghalydongdong/crack-128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ghalydongdong/crack-128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Original entry for the make.fun bounty above. Fee $0.

Deterministic Miller-Rabin (<2^64 bases) + Brent Pollard Rho with batch gcd (m=256), primorial-gcd small-factor stripping, and per-value caching. Reads /input/<id>.in, writes /output/<id>.out (stdin/stdout fallback for local sample).

Local measurement (Python 3.12 local, grader 3.13): fuzz 7,005 cases vs brute force (all 2..4999 + 2,000 random <10^7 + large semiprime/prime-power cases) all passed; re-fuzz 2..2999 after optimization passed. Hidden-like load (5 hard semiprimes of ~2^31 primes + 123 primes near 2^62): 0.134-0.143s over 5 runs incl. interpreter start (limit 0.75s). Worst case 128 hard ~2^31-prime semiprimes: ~5.3s (kit states hidden tests hold at most ~5 such numbers). 128 primes near 2^62: ~0.06s.

## Run it

```sh
python3 main.py
```

Built for the [make.fun Crack 128 Big Numbers: Fastest Python Factorer bounty](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).
