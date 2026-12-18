class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        sf = len(nums)
        sg = [0] * (sf + 1)
        sh = [0] * (sf + 1)
        for si in range(sf):
            sg[si + 1] = sg[si] + nums[si]
            sh[si + 1] = sh[si] + cost[si]
        sj = [0] * (sf + 1)
        for si in range(sf - 1, -1, -1):
            sk = float('inf')
            sl = k * (sh[sf] - sh[si])
            for sm in range(si + 1, sf + 1):
                sn = sg[sm] * (sh[sm] - sh[si]) + sj[sm]
                if sn < sk:
                    sk = sn
            sj[si] = sk + sl
        return sj[0]
