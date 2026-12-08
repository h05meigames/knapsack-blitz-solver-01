# 0/1 Knapsack Blitz — exact solver (Python 3.13, stdlib only).
#
# Reads the batch from /input/<id>.in, writes one answer per case to
# /output/<id>.out.  stdin is closed and stdout is not read, so all I/O
# is through those files.  Local use: python3 main.py <in> <out>.
#
# Every case meets at least one of four bounds, so per case we pick the
# cheapest exact method:
#   (4) usable items all fit          -> sum of values
#   (1) n * W <= 2,000,000            -> DP over capacity
#   (2) n * total value <= 2,000,000  -> DP over value (min weight)
#   (3) n <= 30                       -> meet in the middle
# Items heavier than W are never usable; zero-value items never help.
import os
import sys
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    # dp[c] = best value with capacity exactly c (<= c after max scan).
    # Slice-assignment comprehension: the zip/max loop runs at C speed
    # instead of a Python-level per-cell loop (measured ~2x faster).
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, W, total_v):
    # dp[x] = min weight achieving value exactly x.
    # Same slice-assignment comprehension as dp_capacity.
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _subsets(items):
    res = [(0, 0)]
    for w, v in items:
        res += [(ww + w, vv + v) for ww, vv in res]
    return res


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    # Prune right to Pareto-optimal (weight asc, value strictly rising).
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if w > W:
            continue
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w1, v1 in left:
        if w1 > W:
            continue
        i = bisect_right(rw, W - w1) - 1
        if i >= 0 and v1 + rv[i] > ans:
            ans = v1 + rv[i]
    return ans


def solve_case(items, W):
    # items: usable only (weight <= W), value > 0.
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    cost_w = n * W
    cost_v = n * total_v
    if n <= 30 and cost_w > 2000000 and cost_v > 2000000:
        return meet_in_middle(items, W)
    if cost_w <= cost_v:
        return dp_capacity(items, W)
    return dp_value(items, W, total_v)


def main():
    if os.path.isdir("/input"):
        names = os.listdir("/input")
        name = names[0]
        in_path = "/input/" + name
        base = name[:-3] if name.endswith(".in") else name
        out_path = "/output/" + base + ".out"
    elif len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_path, out_path = "/dev/stdin", "/dev/stdout"
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    p = 0
    t = nums[p]
    p += 1
    answers = []
    for _ in range(t):
        n_in = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        for _ in range(n_in):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(str(solve_case(items, W)))
    data = ("\n".join(answers) + "\n").encode()
    with open(out_path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
