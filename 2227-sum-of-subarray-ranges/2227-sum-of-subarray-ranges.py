class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        to = []
        tp = []
        tq = 0
        tr = 0
        ts = 0
        for tt in nums:
            tu = 1
            while to and to[-1][0] <= tt:
                tv, tw = to.pop()
                tq -= tv * tw
                tu += tw
            tq += tt * tu
            to.append((tt, tu))

            tu = 1
            while tp and tp[-1][0] >= tt:
                tv, tw = tp.pop()
                tr -= tv * tw
                tu += tw
            tr += tt * tu
            tp.append((tt, tu))

            ts += tq - tr
        return ts
