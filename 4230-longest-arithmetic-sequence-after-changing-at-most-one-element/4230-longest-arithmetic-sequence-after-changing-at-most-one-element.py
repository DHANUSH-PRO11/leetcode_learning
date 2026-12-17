class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        rq = len(nums)
        rr = [0] * rq
        for rs in range(1, rq):
            rr[rs] = nums[rs] - nums[rs - 1]
        rt = [2] * rq
        ru = [2] * rq
        rt[0] = 1
        ru[rq - 1] = 1
        for rs in range(2, rq):
            if rr[rs] == rr[rs - 1]:
                rt[rs] = rt[rs - 1] + 1
        for rs in range(rq - 3, -1, -1):
            if rr[rs + 1] == rr[rs + 2]:
                ru[rs] = ru[rs + 1] + 1
        rv = 3
        for rs in range(rq):
            rv = max(rv, rt[rs], ru[rs])
            if rs > 0:
                rv = max(rv, rt[rs - 1] + 1)
            if rs + 1 < rq:
                rv = max(rv, ru[rs + 1] + 1)
            if 0 < rs < rq - 1:
                rw = nums[rs + 1] - nums[rs - 1]
                if rw % 2 == 0:
                    rw //= 2
                    rx = 3
                    if rs > 1 and rw == rr[rs - 1]:
                        rx += rt[rs - 1] - 1
                    if rs < rq - 2 and rw == rr[rs + 2]:
                        rx += ru[rs + 1] - 1
                    rv = max(rv, rx)
        return rv
