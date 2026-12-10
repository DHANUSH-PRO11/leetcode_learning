class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        m = {}
        for i in range(len(nums)):
            m[nums[i]] = i
        for o, n in operations:
            id = m[o]
            del m[o]
            m[n] = id
            nums[id] = n
        return nums