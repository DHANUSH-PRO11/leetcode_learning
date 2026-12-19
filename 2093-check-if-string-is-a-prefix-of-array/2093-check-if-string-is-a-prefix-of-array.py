class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        tl = 0
        tm = len(s)
        for tn in words:
            if not s.startswith(tn, tl):
                return False
            tl += len(tn)
            if tl == tm:
                return True
        return False
