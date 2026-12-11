#!/usr/bin/env python3
"""0/1 knapsack, exact, batched: fastest per case under the bounty's four bounds.

Reads /input/<id>.in, writes /output/<id>.out (one answer per line).
Bounds a case meets (RULES.txt): n*W <= 2e6 (capacity DP) | n*sum(v) <= 2e6
(value DP) | n <= 30 (meet in the middle) | sum(w) <= W (take all).
"""
import os
import sys
from array import array

IN_DIR = "/input"
OUT_DIR = "/output"


def _solve_case(items, cap):
    """Max total value of a subset of items within cap. items: list of (w, v)."""
    if cap < 0:
        return 0
    total_v = 0
    total_w = 0
    usable = []
    base = 0
    for w, v in items:
        if v == 0:
            continue
        if w == 0:
            base += v          # never costs capacity: always taken
            continue
        if w <= cap:
            usable.append((w, v))
            total_v += v
            total_w += w
    if not usable:
        return base
    if total_w <= cap:          # bound 4: everything fits
        return base + total_v

    n = len(usable)
    # Estimated work of each exact method; run the cheapest the bounds allow.
    options = []
    if cap <= 2000000 and n * cap <= 2000000:
        options.append((n * cap, "cap"))
    if n * total_v <= 2000000:
        options.append((n * total_v + total_v, "val"))
    if n <= 30:
        options.append((2 << (n // 2), "mitm"))
    if not options:                      # outside every bound: pick by size
        if n <= 40:
            options.append((2 << (n // 2), "mitm"))
        elif cap <= 2000000:
            options.append((n * cap, "cap"))
        else:
            options.append((n * total_v + total_v, "val"))
    options.sort()
    how = options[0][1]

    if how == "cap":
        dp = array("q", bytes(8 * (cap + 1)))
        for w, v in usable:
            for c in range(cap, w - 1, -1):
                t = dp[c - w] + v
                if t > dp[c]:
                    dp[c] = t
        return base + dp[cap]

    if how == "val":
        dp = array("q", [-1]) * (total_v + 1)
        dp[0] = 0
        for w, v in usable:
            limit = total_v - v
            for val in range(limit, -1, -1):
                cur = dp[val]
                if cur >= 0:
                    nw = cur + w
                    if nw <= cap:
                        nv = val + v
                        prev = dp[nv]
                        if prev < 0 or nw < prev:
                            dp[nv] = nw
        best = total_v
        while best > 0 and dp[best] < 0:
            best -= 1
        return base + best

    # meet in the middle
    mid = n // 2
    left = _subset_sums(usable[:mid], cap)
    right = _subset_sums(usable[mid:], cap)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
        rw.append(w)
        rv.append(best)
    import bisect
    ans = 0
    for w, v in left:
        room = cap - w
        if room < 0:
            continue
        i = bisect.bisect_right(rw, room) - 1
        if i >= 0:
            t = v + rv[i]
            if t > ans:
                ans = t
    return base + ans


def _subset_sums(items, cap):
    sums = [(0, 0)]
    for w, v in items:
        add = []
        for sw, sv in sums:
            nw = sw + w
            if nw <= cap:
                add.append((nw, sv + v))
        sums.extend(add)
    return sums


def main():
    try:
        files = [f for f in os.listdir(IN_DIR) if f.endswith(".in")]
    except FileNotFoundError:
        return
    if not files:
        return
    name = files[0]
    with open(os.path.join(IN_DIR, name), "rb") as fh:
        raw = fh.read().split()
    if not raw:
        out = b""
    else:
        vals = list(map(int, raw))   # one C-level pass instead of int() per token
        pos = 0
        t = vals[pos]; pos += 1
        lines = []
        for _ in range(t):
            if pos + 1 >= len(vals):
                break
            n = vals[pos]; cap = vals[pos + 1]; pos += 2
            items = []
            for _ in range(n):
                items.append((vals[pos], vals[pos + 1])); pos += 2
            lines.append(str(_solve_case(items, cap)))
        out = ("\n".join(lines) + "\n").encode()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
