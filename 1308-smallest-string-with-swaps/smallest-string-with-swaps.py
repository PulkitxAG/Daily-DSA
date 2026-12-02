class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            px = find(x)
            py = find(y)
            if px != py:
                parent[px] = py
        for a, b in pairs:
            union(a, b)
        from collections import defaultdict
        groups = defaultdict(list)
        for i in range(n):
            root = find(i)
            groups[root].append(i)
        ans = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            indices.sort()
            for i, ch in zip(indices, chars):
                ans[i] = ch
        return "".join(ans)