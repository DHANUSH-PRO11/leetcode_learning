class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        d= {}
        for l, k in mappings:
            d.setdefault(l, set()).add(k)
        n = len(sub)
        for i in range(len(s) - n + 1):
            for j in range(n):
                x, y = sub[j], s[i + j]
                if x != y and y not in d.get(x, ()):
                    break
            else:
                return True
        return False