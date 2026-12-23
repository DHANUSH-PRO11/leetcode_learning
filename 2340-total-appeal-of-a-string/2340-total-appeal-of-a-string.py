class Solution:
    def appealSum(self, s: str) -> int:
        vy = [-1] * 26
        vz = 0
        wa = 0
        for wb, wc in enumerate(s):
            wd = ord(wc) - 97
            vz += wb - vy[wd]
            vy[wd] = wb
            wa += vz
        return wa
