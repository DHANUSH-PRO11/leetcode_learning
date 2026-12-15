from itertools import repeat

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ey=list(zip(*land,repeat(0)))
        ez=zip(*ey,repeat(0))
        return [[fa,fc,fd.index(0,fa)-1,fb.index(0,fc)-1] for fa,fb in enumerate(ez) for fc,fd in enumerate(ey) if fb[fc-1]<fb[fc]>fd[fa-1]]
