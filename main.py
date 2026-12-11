#!/usr/bin/env python3
"""Exact batched 0/1 knapsack solver.

Reads every /input/<id>.in file and writes the answers to
/output/<id>.out, one maximum value per line.

For each case the cheapest exact method whose size bound is met is used:

  * capacity DP        n * W <= 2,000,000
  * value DP           n * sum(values) <= 2,000,000
  * meet in the middle n <= 30
  * take everything    sum(weights) <= W

Zero-value items are dropped.  Zero-weight items are always taken, and
items heavier than the capacity are discarded because no feasible subset
can contain them.
"""

import bisect
import os


IN_DIR = "/input"
OUT_DIR = "/output"
DP_LIMIT = 2_000_000


def capacity_dp(items, cap):
    """Maximum value using at most cap weight, indexed by capacity."""
    dp = [0] * (cap + 1)
    best = dp
    limit = cap
    for weight, value in items:
        # Descending rooms make this an in-place 0/1 update.  The old
        # snapshot copy cost O(cap) memory traffic per item and was slower.
        for room in range(limit, weight - 1, -1):
            candidate = best[room - weight] + value
            if candidate > best[room]:
                best[room] = candidate
    return best[limit]


def value_dp(items, cap, total_value):
    """Maximum value using at most cap weight, indexed by achieved value."""
    unreachable = cap + sum(weight for weight, _ in items) + 1
    least_weight = [unreachable] * (total_value + 1)
    least_weight[0] = 0
    reachable = 0

    for weight, value in items:
        for current_value in range(reachable, -1, -1):
            current_weight = least_weight[current_value]
            if current_weight <= cap:
                new_weight = current_weight + weight
                if new_weight <= cap:
                    target = current_value + value
                    if new_weight < least_weight[target]:
                        least_weight[target] = new_weight
        reachable += value

    for current_value in range(reachable, -1, -1):
        if least_weight[current_value] <= cap:
            return current_value
    return 0


def subset_pairs(items, cap):
    """All (weight, value) pairs of subsets with weight at most cap."""
    pairs = [(0, 0)]
    for weight, value in items:
        room = cap - weight
        additions = []
        for pair_weight, pair_value in pairs:
            if pair_weight <= room:
                additions.append((pair_weight + weight, pair_value + value))
        pairs.extend(additions)
    return pairs


def meet_in_the_middle(items, cap):
    """Enumerate two halves and join them through a prefix maximum."""
    middle = len(items) // 2
    left = subset_pairs(items[:middle], cap)
    right = subset_pairs(items[middle:], cap)
    right.sort()

    weights = []
    best_values = []
    best = 0
    for weight, value in right:
        if value > best:
            best = value
        weights.append(weight)
        best_values.append(best)

    answer = 0
    for weight, value in left:
        index = bisect.bisect_right(weights, cap - weight) - 1
        if index >= 0:
            candidate = value + best_values[index]
            if candidate > answer:
                answer = candidate
    return answer


def solve_case(items, cap):
    """Return the maximum value of a subset with total weight at most cap."""
    base = 0
    usable = []
    total_weight = 0
    total_value = 0

    for weight, value in items:
        if value == 0:
            continue
        if weight == 0:
            base += value
        elif weight <= cap:
            usable.append((weight, value))
            total_weight += weight
            total_value += value

    if not usable:
        return base
    if total_weight <= cap:
        return base + total_value

    n = len(usable)
    options = []

    if n * cap <= DP_LIMIT:
        options.append((n * cap, 0))
    if n * total_value <= DP_LIMIT:
        options.append((n * total_value, 1))
    if n <= 30:
        half = (n + 1) // 2
        options.append(((1 << half) * 8, 2))

    if not options:
        # The problem bounds guarantee this is unreachable, but retain an
        # exact fallback rather than silently returning a wrong answer.
        options.append((n * cap, 0))
        options.append((n * total_value, 1))

    method = min(options)[1]
    if method == 0:
        answer = capacity_dp(usable, cap)
    elif method == 1:
        answer = value_dp(usable, cap, total_value)
    else:
        answer = meet_in_the_middle(usable, cap)
    return base + answer


def solve_batch(data):
    """Solve all cases in one input file and return their answers as strings."""
    numbers = iter(map(int, data.split()))
    try:
        case_count = next(numbers)
    except StopIteration:
        return []

    answers = []
    for _ in range(case_count):
        n = next(numbers)
        cap = next(numbers)
        items = [(next(numbers), next(numbers)) for _ in range(n)]
        answers.append(str(solve_case(items, cap)))
    return answers


def main():
    try:
        names = sorted(name for name in os.listdir(IN_DIR) if name.endswith(".in"))
    except OSError:
        return
    if not names:
        return

    os.makedirs(OUT_DIR, exist_ok=True)
    for name in names:
        with open(os.path.join(IN_DIR, name), "rb") as handle:
            answers = solve_batch(handle.read())
        output_name = os.path.join(OUT_DIR, name[:-3] + ".out")
        with open(output_name, "w", encoding="ascii", newline="\n") as handle:
            handle.write("\n".join(answers))
            if answers:
                handle.write("\n")


if __name__ == "__main__":
    main()
