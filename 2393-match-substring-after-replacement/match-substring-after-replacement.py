class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = {}
        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)
        n = len(s)
        m = len(sub)
        for i in range(n - m + 1):
            j = 0
            while j < m:
                if s[i + j] == sub[j]:
                    j += 1
                elif s[i + j] in mp.get(sub[j], set()):
                    j += 1
                else:
                    break
            if j == m:
                return True
        return False
