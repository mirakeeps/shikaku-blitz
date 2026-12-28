import os
import sys
sys.setrecursionlimit(10000)


def solve(data):
    nums = list(map(int, data.split()))
    R, C = nums[0], nums[1]
    grid = nums[2:]
    clues = []  # (r, c, area)
    for i, v in enumerate(grid):
        if v:
            clues.append((i // C, i % C, v))
    K = len(clues)
    # clue prefix sums for "exactly one clue in rectangle" queries
    ps = [[0] * (C + 1) for _ in range(R + 1)]
    for r in range(R):
        row = ps[r]
        nxt = ps[r + 1]
        base = r * C
        s = 0
        for c in range(C):
            if grid[base + c]:
                s += 1
            nxt[c + 1] = row[c + 1] + s
    # candidate rectangles per clue: (mask, r1, c1, r2, c2)
    cand = []
    for (cr, cc, area) in clues:
        lst = []
        h = 1
        while h * h <= area:
            if area % h == 0:
                shapes = ((h, area // h),) if h * h == area else ((h, area // h), (area // h, h))
                for (hh, ww) in shapes:
                    if hh <= R and ww <= C:
                        seg = (1 << ww) - 1
                        r_lo = max(0, cr - hh + 1)
                        r_hi = min(cr, R - hh)
                        c_lo = max(0, cc - ww + 1)
                        c_hi = min(cc, C - ww)
                        for r1 in range(r_lo, r_hi + 1):
                            r2 = r1 + hh
                            top = ps[r1]
                            bot = ps[r2]
                            for c1 in range(c_lo, c_hi + 1):
                                c2 = c1 + ww
                                if bot[c2] - top[c2] - bot[c1] + top[c1] == 1:
                                    mask = 0
                                    m = seg << c1
                                    for r in range(r1, r2):
                                        mask |= m << (r * C)
                                    lst.append((mask, r1, c1, r2, c2))
            h += 1
        cand.append(lst)
    full = (1 << (R * C)) - 1
    chosen = [None] * K
    # exact cover: rows are candidate rectangles; branch on the uncovered
    # cell with the fewest rows that still fit (MRV), which forces moves
    # and detects dead cells early.
    rows_by_cell = [[] for _ in range(R * C)]
    for idx, lst in enumerate(cand):
        for cd in lst:
            m = cd[0]
            entry = (cd[0], idx, cd)
            while m:
                b = m & -m
                rows_by_cell[b.bit_length() - 1].append(entry)
                m ^= b

    def search(occupied):
        if occupied == full:
            return True
        # find uncovered cell with fewest fitting rows (count first,
        # capped at the best so far; build options only for the winner)
        best_cell = -1
        best_n = 1 << 30
        m = full & ~occupied
        while m:
            b = m & -m
            m ^= b
            cell = b.bit_length() - 1
            n = 0
            for (mask, idx, cd) in rows_by_cell[cell]:
                if not mask & occupied:
                    n += 1
                    if n >= best_n:
                        break
            else:
                if n == 0:
                    return False
                if n < best_n:
                    best_n = n
                    best_cell = cell
                    if n == 1:
                        break
        for (mask, idx, cd) in rows_by_cell[best_cell]:
            if not mask & occupied:
                chosen[idx] = cd
                if search(occupied | mask):
                    return True
        return False

    search(0)
    labels = [0] * (R * C)
    for idx, cd in enumerate(chosen):
        _, r1, c1, r2, c2 = cd
        for r in range(r1, r2):
            base = r * C
            for c in range(c1, c2):
                labels[base + c] = idx
    out = []
    for r in range(R):
        out.append(' '.join(map(str, labels[r * C:(r + 1) * C])))
    return '\n'.join(out) + '\n'


def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        result = solve(data)
        out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + out_name, 'w') as f:
            f.write(result)
    elif len(sys.argv) > 1:
        with open(sys.argv[1], 'rb') as f:
            sys.stdout.write(solve(f.read()))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
