class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        rk = len(nums)
        if rk <= 2:
            return rk
        rl = 2
        rm = -(nums[0] <= nums[1])
        rn = rm + 1
        for ro in range(2, rk):
            if nums[ro - 1] <= nums[ro]:
                continue
            rp = ro - rm
            if rp > rl:
                rl = rp
            if nums[ro - 2] <= nums[ro] or (ro + 1 < rk and nums[ro - 1] <= nums[ro + 1]):
                rm = rn
            else:
                rm = ro - 1
            rn = ro
        if rm < 0:
            return rk
        rp = rk - rm
        return rp if rp > rl else rl
