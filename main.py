"""Minimum Spanning Tree Blitz solver.

Reads one case from /input/<id>.in, writes the answer to /output/<id>.out
(under the kit's local process driver, the MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR directories instead).

Kruskal with union-find, tuned for CPU time (the rank key):

- The whole input is parsed in one C-speed pass (map(int, data.split())).
- Edges are ordered by weight with sorted(range(m), key=ws.__getitem__):
  the key extraction and the comparisons both run in C on plain ints,
  which beats sorting (weight, u, v) tuples or packed big ints -- most
  visibly on the many-equal-weights tests, where the keys are tiny ints.
- The union-find loop uses iterative path halving with union by size,
  and stops as soon as n - 1 edges are taken. A fast path unions
  directly when both endpoints are already roots (the common case
  while the forest is mostly singletons), skipping two find loops.
- Exact Python ints throughout -- weights go up to 2**62 - 1 and the
  answer can pass 2**63. Loops (u == v) are never taken into the tree;
  repeated edges are handled naturally by the sort.
- Answer is -1 when fewer than n - 1 edges are taken, i.e. the graph is
  not connected (including a vertex on no edge, or fewer than n - 1
  edges in total, checked before sorting).
"""
import os


def main():
    # The grader stages one case per run: in its sandbox at /input and
    # /output; under the kit's local process driver at the directories
    # named by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    names = sorted(nm for nm in os.listdir(in_dir) if nm.endswith('.in'))
    name = names[0]
    with open(in_dir + '/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        # A tree on n vertices needs n - 1 edges; fewer means disconnected.
        ans = -1
    else:
        # nums is [n, m, u0, v0, w0, u1, v1, w1, ...].
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(m), key=ws.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            ru = parent[u]
            rv = parent[v]
            if ru == u and rv == v:
                # Fast path: both endpoints are already roots, so no find
                # loop is needed. This is the common case while the forest
                # is still mostly singletons, and it skips two while loops.
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += ws[i]
                    taken += 1
                    if taken == need:
                        break
                continue
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open(out_dir + '/' + name[:-3] + '.out', 'wb') as f:
        f.write(str(ans).encode() + b'\n')


main()
