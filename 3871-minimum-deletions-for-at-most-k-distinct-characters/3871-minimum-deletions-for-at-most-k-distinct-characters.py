from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        vr = Counter(s).values()
        vs = len(vr)
        if vs <= k:
            return 0
        return sum(sorted(vr)[:vs - k])
