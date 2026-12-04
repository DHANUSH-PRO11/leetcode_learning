class Solution:
    def asteroidCollision(self, a: list[int]) -> list[int]:
        res= []
        for ast in a:
            s = True
            while res and res[-1] > 0 and ast < 0:
                if res[-1] < -ast:
                    res.pop()
                elif res[-1] == -ast:
                    res.pop()
                    s = False
                    break
                else:
                    s = False
                    break
            if s:
                res.append(ast)
        return res