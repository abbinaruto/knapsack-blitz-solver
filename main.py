"""0/1 Knapsack Blitz entry for
u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.

Reads the test's batch from /input/<id>.in (the only file in /input) and
writes one maximum total value per case to /output/<id>.out.

Method picked per case, using the bound the case is guaranteed to meet:
  * total weight of usable items <= W: take everything;
  * n <= 30: meet-in-the-middle over two halves;
  * n * W small: dense DP over capacities, C-speed map/max inner step;
  * n * total value small: dense DP over values (min weight per value);
  * otherwise: sparse Pareto-frontier DP (never expected: every case
    meets one of the four bounds above).
Python 3.13, standard library only, no network.
"""
import os
from bisect import bisect_right

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve_weight_dp(items, W):
    """Max value with capacity W; items are (weight, value), usable only."""
    dp = [0] * (W + 1)
    for w, v in items:
        if w > W or v <= 0:
            continue
        # dp[c] = max(dp[c], dp[c-w] + v) for c in w..W, C-level map step.
        dp[w:] = list(map(max, dp[w:], map(v.__add__, dp[: W + 1 - w])))
    return dp[W]


def solve_value_dp(items, W, sumv):
    """Min weight per value; answer is the largest value fitting in W."""
    INF = W + 1
    dp = [INF] * (sumv + 1)
    dp[0] = 0
    for w, v in items:
        if v <= 0:
            continue
        dp[v:] = list(map(min, dp[v:], map(w.__add__, dp[: sumv + 1 - v])))
    for value in range(sumv, -1, -1):
        if dp[value] <= W:
            return value
    return 0


def _subsets(items, W):
    """All (weight, value) pairs of a half, pruned to Pareto-optimal."""
    states = [(0, 0)]
    for w, v in items:
        states += [(sw + w, sv + v) for sw, sv in states if sw + w <= W]
    states.sort()
    pruned = []
    best = -1
    for sw, sv in states:
        if sv > best:
            pruned.append((sw, sv))
            best = sv
    return pruned


def solve_mitm(items, W):
    """Meet-in-the-middle for n <= 30."""
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def solve_frontier(items, W):
    """Sparse Pareto-frontier DP; fallback for cases outside the bounds."""
    states = [(0, 0)]
    for w, v in items:
        if w > W or v <= 0:
            continue
        merged = states + [(sw + w, sv + v) for sw, sv in states if sw + w <= W]
        merged.sort()
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                pruned.append((sw, sv))
                best = sv
        states = pruned
    return states[-1][1] if states else 0


def solve_case(items, W):
    """items: list of (weight, value); returns the max total value."""
    if W <= 0 or not items:
        return 0
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = sum(w for w, _ in usable)
    if total_w <= W:
        return sum(v for _, v in usable)
    n = len(usable)
    if n <= 30:
        return solve_mitm(usable, W)
    sumv = sum(v for _, v in usable)
    cost_w = n * W
    cost_v = n * sumv
    if cost_w <= 2_000_000 and cost_w <= cost_v:
        return solve_weight_dp(usable, W)
    if cost_v <= 2_000_000:
        return solve_value_dp(usable, W, sumv)
    # Defensive: a case outside both dense bounds with a small n is still
    # exact by meet-in-the-middle (2^17 subsets at n = 34).
    if n <= 34:
        return solve_mitm(usable, W)
    if cost_w <= 20_000_000:
        return solve_weight_dp(usable, W)
    return solve_frontier(usable, W)


def main():
    names = os.listdir(INPUT_DIR)
    if len(names) != 1:
        raise SystemExit(f"expected exactly one file in {INPUT_DIR}, got {names}")
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(INPUT_DIR, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    if not data:
        raise SystemExit("empty input")
    t, pos = data[0], 1
    out_lines = []
    for _ in range(t):
        n, w = data[pos], data[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((data[pos], data[pos + 1]))
            pos += 2
        out_lines.append(str(solve_case(items, w)))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as fh:
        fh.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()
