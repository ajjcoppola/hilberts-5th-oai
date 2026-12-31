"""Calibration for the one-sector bordism problem (open-problems/ONE_SECTOR_BORDISM.md, section 6).

The comb: on the circle R/Z with rotation g by 1/p, take N positive points k/N (p | N) and
N-1 negative points k/(N-1). The signed count is 1. The positive comb is honestly g-invariant.
The negative comb is moved by g to a set matched to itself point by point within 1/(p(N-1)).
So the signed set is carried to itself by tracks far shorter than the displacement 1/p,
yet its signed count is not divisible by p. Approximate equivariance with short tracks is
therefore not enough; an honest free action on the cycle is needed.
"""
from fractions import Fraction as Fr


def comb(n):
    return [Fr(k, n) for k in range(n)]


def rot(points, p):
    return sorted((x + Fr(1, p)) % 1 for x in points)


def circ(a, b):
    d = abs(a - b) % 1
    return min(d, 1 - d)


def bottleneck(a, b):
    n = len(a)
    return min(max(circ(a[i], b[(i + s) % n]) for i in range(n)) for s in range(n))


def main():
    ok = True
    for p in (2, 3, 5):
        for n in (4 * p, 20 * p, 100 * p):
            pos, neg = comb(n), comb(n - 1)
            count = len(pos) - len(neg)
            d_pos = bottleneck(sorted(pos), rot(pos, p))
            d_neg = bottleneck(sorted(neg), rot(neg, p))
            track = max(d_pos, d_neg)
            good = (count == 1 and d_pos == 0 and track == Fr(1, p * (n - 1)) and count % p != 0)
            ok &= good
            print(f"{'PASS' if good else 'FAIL'} p={p} N={n}: signed count {count}, "
                  f"track {track} = 1/(p(N-1)), displacement 1/{p}")
    # honest free orbit of a single point: count p, divisible by p
    for p in (2, 3, 5):
        orbit = [Fr(j, p) for j in range(p)]
        good = rot(orbit, p) == sorted(orbit) and len(orbit) % p == 0
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} p={p}: honest free orbit, count {len(orbit)}")
    if not ok:
        raise SystemExit(1)
    print("PASS sector_comb")


if __name__ == "__main__":
    main()
