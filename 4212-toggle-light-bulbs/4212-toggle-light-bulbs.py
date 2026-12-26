class Solution:
    def toggleLightBulbs(self, b: list[int]) -> list[int]:
        c=[0]*101
        for x in b:
            c[x]+=1
        a=[]
        for i in range(1,101):
            if c[i] & 1 :
                a.append(i)
        return a

