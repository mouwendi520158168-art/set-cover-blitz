import os
import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    if U == 0:
        return 0
    # drop dominated sets (subset of another)
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        dominated = False
        for k in kept:
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            kept.append(m)
    masks = kept
    # element -> sets covering it
    elem_sets = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            elem_sets[b.bit_length() - 1].append(i)
            mm ^= b
    # co-occurrence mask per element (elements sharing some set)
    co = [0] * U
    for e in range(U):
        c = 0
        for i in elem_sets[e]:
            c |= masks[i]
        co[e] = c

    # greedy upper bound (few deterministic variants)
    def greedy(order_bias):
        uncovered = full
        cnt = 0
        while uncovered:
            best_i = -1
            best_gain = -1
            for i, m in enumerate(masks):
                gain = (m & uncovered).bit_count()
                if gain > best_gain or (gain == best_gain and order_bias):
                    best_gain = gain
                    best_i = i
            if best_gain <= 0:
                return 10 ** 9
            uncovered &= ~masks[best_i]
            cnt += 1
        return cnt

    best = min(greedy(False), greedy(True))
    seen = {}

    def packing_bound(uncovered):
        # maximal set of pairwise-incompatible elements = lower bound
        rest = uncovered
        cnt = 0
        while rest:
            b = rest & -rest
            e = b.bit_length() - 1
            cnt += 1
            rest &= ~co[e]
        return cnt

    def dfs(uncovered, depth):
        nonlocal best
        if not uncovered:
            if depth < best:
                best = depth
            return
        if depth + 1 >= best:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= depth:
            return
        seen[uncovered] = depth
        # lower bounds
        max_gain = 0
        for m in masks:
            g = (m & uncovered).bit_count()
            if g > max_gain:
                max_gain = g
        if max_gain == 0:
            return
        lb = -(-uncovered.bit_count() // max_gain)
        if depth + lb >= best:
            return
        if depth + packing_bound(uncovered) >= best:
            return
        # choose uncovered element with fewest covering sets
        chosen = None
        rest = uncovered
        while rest:
            b = rest & -rest
            e = b.bit_length() - 1
            rest ^= b
            cands = elem_sets[e]
            if chosen is None or len(cands) < len(chosen):
                chosen = cands
                if len(cands) <= 1:
                    break
        # branch, largest coverage first
        ordered = sorted(chosen, key=lambda i: -(masks[i] & uncovered).bit_count())
        for i in ordered:
            dfs(uncovered & ~masks[i], depth + 1)

    dfs(full, 0)
    return best

def main():
    # Graders give one test as /input/<id>.in and read /output/<id>.out;
    # fall back to stdin/stdout for local runs.
    in_path = None
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        in_path = os.path.join("/input", sorted(names)[0])
        with open(in_path, "rb") as f:
            raw = f.read()
    else:
        raw = sys.stdin.buffer.read()
    data = list(map(int, raw.split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            try:
                k = next(it)
            except StopIteration:
                k = 0
            mask = 0
            for _ in range(k):
                try:
                    e = next(it)
                except StopIteration:
                    break
                if 0 <= e < U:
                    mask |= 1 << e
            masks.append(mask)
        out.append(str(solve_one(U, masks)))
    text = "\n".join(out) + "\n"
    if in_path:
        base = os.path.basename(in_path)[:-3]
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", base + ".out"), "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == "__main__":
    main()
