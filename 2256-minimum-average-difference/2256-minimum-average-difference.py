
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        s2, s1, r, dif, n = 0, 0, 0, 1e9, len(nums)
        for num in nums:
            s2 += num

        for i in range(n):
            s1 += nums[i]
            s2 -= nums[i]

            a1 = s2//(n-1-i) if i != n-1 else 0
            a2 = s1//(i+1)

            if abs(a1-a2) < dif:
                dif = abs(a1-a2)
                r = i
        return r