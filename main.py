import os
from bisect import bisect_right

def _pareto(items, W, cap=2000):
    front = [(0, 0)]
    for wt, val in items:
        cand = [(w + wt, v + val) for w, v in front if w + wt <= W]
        if not cand:
            continue
        merged = sorted(front + cand)
        out = []
        best = -1
        for w, v in merged:
            if v > best:
                out.append((w, v))
                best = v
        front = out
        if len(front) > cap:
            return None
    return front[-1][1]

def _cap_dp(items, W):
    dp = [0] * (W + 1)
    if W < 128:
        for wt, val in items:
            for c in range(W, wt - 1, -1):
                nv = dp[c - wt] + val
                if nv > dp[c]:
                    dp[c] = nv
    else:
        for wt, val in items:
            shifted = dp[:W + 1 - wt]
            dp[wt:] = [a if a >= b + val else b + val for a, b in zip(dp[wt:], shifted)]
    return dp[W]

def _val_dp(items, W, total_v):
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wt, val in items:
        if val == 0:
            continue
        shifted = dp[:total_v + 1 - val]
        dp[val:] = [a if a <= b + wt else b + wt for a, b in zip(dp[val:], shifted)]
    ans = 0
    for v, wgt in enumerate(dp):
        if wgt <= W and v > ans:
            ans = v
    return ans

def _mitm(items, W):
    n = len(items)
    h = n // 2
    left = items[:h]
    right = items[h:]
    def subs(part):
        s = [(0, 0)]
        for wt, val in part:
            s = s + [(w + wt, v + val) for w, v in s]
        s.sort()
        out = []
        best = -1
        for w, v in s:
            if v > best:
                out.append((w, v))
                best = v
        return out
    A = subs(left)
    B = subs(right)
    bw = [w for w, _ in B]
    bv = [v for _, v in B]
    best = 0
    for w, v in A:
        if w > W:
            continue
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            tot = v + bv[i]
            if tot > best:
                best = tot
    return best

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = os.listdir(in_dir)
    inp = None
    for name in names:
        if name.endswith('.in'):
            inp = name
            break
    if inp is None:
        inp = names[0]
    with open(os.path.join(in_dir, inp), 'rb') as f:
        data = f.read().split()
    nums = list(map(int, data))
    if not nums:
        answers = []
    else:
        t = nums[0]
        idx = 1
        answers = []
        for _ in range(t):
            if idx + 1 >= len(nums):
                answers.append(0)
                break
            n_in = nums[idx]
            W = nums[idx + 1]
            idx += 2
            base = idx
            idx += 2 * n_in
            if n_in == 0 or W == 0:
                answers.append(0)
                continue
            ws = nums[base:idx:2]
            vs = nums[base + 1:idx:2]
            items = [(w, v) for w, v in zip(ws, vs) if w <= W and v > 0]
            if not items:
                answers.append(0)
                continue
            sum_w = 0
            sum_v = 0
            for w, v in items:
                sum_w += w
                sum_v += v
            if sum_w <= W:
                answers.append(sum_v)
                continue
            # group by weight: keep top floor(W/w) values per weight
            items = sorted((w, -v) for w, v in items)
            pruned = []
            prev_w = None
            cnt = 0
            limit = 0
            for w, nv in items:
                if w != prev_w:
                    prev_w = w
                    cnt = 0
                    limit = W // w
                if cnt < limit:
                    pruned.append((w, -nv))
                    cnt += 1
            items = pruned
            sum_w = 0
            sum_v = 0
            for w, v in items:
                sum_w += w
                sum_v += v
            if sum_w <= W:
                answers.append(sum_v)
                continue
            n = len(items)
            ans = _pareto(items, W)
            if ans is not None:
                answers.append(ans)
                continue
            cap_cost = n * W
            val_cost = n * sum_v
            if cap_cost <= 2000000:
                answers.append(_cap_dp(items, W))
            elif val_cost <= 2000000:
                answers.append(_val_dp(items, W, sum_v))
            elif n <= 30:
                answers.append(_mitm(items, W))
            elif cap_cost <= val_cost and W <= 2000000:
                answers.append(_cap_dp(items, W))
            elif val_cost < cap_cost and sum_v <= 2000000:
                answers.append(_val_dp(items, W, sum_v))
            elif n <= 40:
                answers.append(_mitm(items, W))
            else:
                # last resort: uncapped pareto (should not happen per spec)
                a2 = _pareto(items, W, cap=10000)
                answers.append(a2 if a2 is not None else _cap_dp(items, min(W, sum_w)) if W <= 2000000 else 0)
    out_id = inp[:-3] if inp.endswith('.in') else inp
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_id + '.out'), 'w') as f:
        if answers:
            f.write('\n'.join(map(str, answers)) + '\n')

if __name__ == '__main__':
    main()
