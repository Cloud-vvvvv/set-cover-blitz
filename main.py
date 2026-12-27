import sys
sys.setrecursionlimit(10000)

def solve_one(U, sets):
    full = (1 << U) - 1
    # dedupe, drop empty
    uniq = []
    seen = set()
    union = 0
    for m in sets:
        union |= m
        if m and m not in seen:
            seen.add(m)
            uniq.append(m)
    if union != full:
        return -1
    # remove dominated sets (subset of another)
    uniq.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in uniq:
        dominated = False
        for k in kept:
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            kept.append(m)
    sets = kept
    M = len(sets)
    if M == 1:
        return 1
    # element -> set indices
    elem_sets = [[] for _ in range(U)]
    for i, m in enumerate(sets):
        mm = m
        while mm:
            b = mm & -mm
            elem_sets[b.bit_length() - 1].append(i)
            mm ^= b
    # co-cover mask per element: elements sharing some set with e (for packing LB)
    co = [0] * U
    for e in range(U):
        c = 0
        for i in elem_sets[e]:
            c |= sets[i]
        co[e] = c

    # greedy upper bounds with deterministic tie variations
    def greedy(weight):
        uncovered = full
        cnt = 0
        while uncovered:
            best_i = -1
            best_key = None
            for i, m in enumerate(sets):
                g = (m & uncovered).bit_count()
                if g == 0:
                    continue
                key = (g, weight[i])
                if best_key is None or key > best_key:
                    best_key = key
                    best_i = i
            uncovered &= ~sets[best_i]
            cnt += 1
        return cnt

    best = greedy([0] * M)
    # a few perturbed greedies (cheap, M<=64)
    import random
    rng = random.Random(1234567 + U * 131 + M)
    for _ in range(8):
        w = [rng.random() for _ in range(M)]
        c = greedy(w)
        if c < best:
            best = c
    # simple lower bound check: if greedy hits packing bound, done
    def packing_lb(uncovered):
        # greedily pick elements pairwise not co-coverable
        cnt = 0
        rest = uncovered
        while rest:
            # pick element with smallest co-cover intersection (stronger packing)
            pick = -1
            pick_size = 10 ** 9
            r = rest
            while r:
                b = r & -r
                e = b.bit_length() - 1
                s = (co[e] & rest).bit_count()
                if s < pick_size:
                    pick_size = s
                    pick = e
                    if s == 1:
                        break
                r ^= b
            cnt += 1
            rest &= ~co[pick]
        return cnt

    if packing_lb(full) >= best:
        return best

    memo = {}
    # order sets by size desc for branching
    def dfs(uncovered, chosen):
        nonlocal best
        if uncovered == 0:
            if chosen < best:
                best = chosen
            return
        if chosen + 1 >= best:
            # still need at least 1 more; cannot improve unless uncovered==0
            return
        prev = memo.get(uncovered)
        if prev is not None and prev <= chosen:
            return
        memo[uncovered] = chosen
        # lower bounds
        max_gain = 0
        for m in sets:
            g = (m & uncovered).bit_count()
            if g > max_gain:
                max_gain = g
        need = -(-uncovered.bit_count() // max_gain)
        if chosen + need >= best:
            return
        if chosen + need >= best - 2 and chosen + packing_lb(uncovered) >= best:
            return
        # branch on uncovered element with fewest covering sets
        branch_elem = -1
        branch_sets = None
        r = uncovered
        while r:
            b = r & -r
            e = b.bit_length() - 1
            cand = [i for i in elem_sets[e] if sets[i] & uncovered]
            if branch_sets is None or len(cand) < len(branch_sets):
                branch_elem = e
                branch_sets = cand
                if len(cand) <= 2:
                    break
            r ^= b
        # try candidates by gain desc
        branch_sets.sort(key=lambda i: -(sets[i] & uncovered).bit_count())
        for i in branch_sets:
            dfs(uncovered & ~sets[i], chosen + 1)
            if chosen + 1 >= best:
                return

    dfs(full, 0)
    return best

def main():
    import os
    raw = None
    out_path = None
    try:
        names = [n for n in os.listdir('/input') if n.endswith('.in')]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open('/input/' + name, 'rb') as f:
            raw = f.read()
        out_path = '/output/' + name[:-3] + '.out'
    else:
        raw = sys.stdin.buffer.read()
    data = list(map(int, raw.split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    idx = 1
    n = len(data)
    for _ in range(t):
        if idx >= n:
            break
        U = data[idx]; M = data[idx + 1]; idx += 2
        sets = []
        for _ in range(M):
            k = data[idx]; idx += 1
            mask = 0
            for _ in range(k):
                mask |= 1 << data[idx]; idx += 1
            sets.append(mask)
        out.append(str(solve_one(U, sets)))
    text = "\n".join(out) + ("\n" if out else "")
    if out_path:
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == "__main__":
    main()
