class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        t,b=0,n-1
        l,r=0,n-1
        an=[[0] * n for _ in range(n)]
        vl=1
        while(t<=b and l<=r):
            for i in range(l,r+1):
                an[t][i]=vl
                vl+=1
            t+=1
            for i in range(t,b+1):
                an[i][r]=vl
                vl+=1
            r-=1
            if t<=b:
                for i in range(r,l-1,-1):
                    an[b][i]=vl
                    vl+=1
                b-=1
            if l<=r:
                for i in range(b,t-1,-1):
                    an[i][l]=vl
                    vl+=1
                l+=1
        return an
