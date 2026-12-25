class Solution:
    def flipLights(self, n: int, a: int) -> int:
        n=min(n,3)
        if a==0:
            return 1
        elif a==1:
            return [2,3,4][n-1]
        elif a==2:
            return [2,4,7][n-1]
        else:
            return [2,4,8][n-1]