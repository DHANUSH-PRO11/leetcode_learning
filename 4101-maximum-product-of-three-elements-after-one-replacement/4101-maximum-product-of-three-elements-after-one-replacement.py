class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = max(nums)
        b = min(nums)
        if a >= -b:
            g = a
            nums.remove(a)
        else:
            g = -b
            nums.remove(b)
        s = max(max(nums), -min(nums))
        return g * s * 100000