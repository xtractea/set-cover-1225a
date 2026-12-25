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
    # dominance: keep only maximal sets (a subset is never better than its superset)
    masks.sort(key=lambda m: -m.bit_count())
    keep = []
    for m in masks:
        if not any(m | k == k for k in keep):
            keep.append(m)
    masks = keep
    # sets covering each element
    cover = [[] for _ in range(U)]
    for idx, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            cover[lsb.bit_length() - 1].append(idx)
            mm ^= lsb
    # co-coverable neighbourhood of each element (for packing lower bound)
    neigh = [0] * U
    for e in range(U):
        u = 0
        for idx in cover[e]:
            u |= masks[idx]
        neigh[e] = u

    # greedy upper bound (also try a few randomized restarts cheaply via
    # different tie-breaking orders to tighten it before branching)
    ub = None
    for order in (masks, masks[::-1]):
        unc = full
        cnt = 0
        while unc:
            best = max(order, key=lambda m: (m & unc).bit_count())
            unc &= ~best
            cnt += 1
        if ub is None or cnt < ub:
            ub = cnt
    best_ans = [ub]
    memo = {}

    def lower_bound(unc):
        # packing bound: greedily pick elements no two of which share a set
        cand = unc
        cnt = 0
        while cand:
            lsb = cand & -cand
            e = lsb.bit_length() - 1
            cnt += 1
            cand &= ~neigh[e]
        # max-cover bound
        maxcov = 0
        for m in masks:
            c = (m & unc).bit_count()
            if c > maxcov:
                maxcov = c
        if maxcov:
            need = -(-unc.bit_count() // maxcov)
            if need > cnt:
                cnt = need
        return cnt

    def dfs(unc, depth):
        if not unc:
            if depth < best_ans[0]:
                best_ans[0] = depth
            return
        if depth + lower_bound(unc) >= best_ans[0]:
            return
        prev = memo.get(unc)
        if prev is not None and prev <= depth:
            return
        memo[unc] = depth
        # branch on uncovered element with fewest covering sets (MRV)
        cand_e = -1
        cand_sets = None
        mm = unc
        while mm:
            lsb = mm & -mm
            e = lsb.bit_length() - 1
            mm ^= lsb
            cs = cover[e]
            if cand_sets is None or len(cs) < len(cand_sets):
                cand_e, cand_sets = e, cs
                if len(cs) <= 2:
                    break
        ordered = sorted(cand_sets, key=lambda i: -(masks[i] & unc).bit_count())
        for i in ordered:
            dfs(unc & ~masks[i], depth + 1)

    dfs(full, 0)
    return best_ans[0]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it)
            M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it)
            m = 0
            for _ in range(k):
                m |= 1 << next(it)
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    sys.stdout.write('\n'.join(out) + ('\n' if out else ''))


if __name__ == '__main__':
    main()
