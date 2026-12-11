class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0
        for c in t:
            if j < n and s[j] == c:
                j += 1
            j = max(j, i + 1)
            if i < n and s[i] == c:
                i += 1
            if j >= n:
                return True
        return False