class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        dj = 0
        def dk() -> None:
            nonlocal dj
            dl = grid[0]
            for dm in grid[1:]:
                dn = dm[:]
                for dp in range(1, len(grid[0]) - 1):
                    if dn[dp]:
                        dn[dp] = min(dl[dp - 1:dp + 2])
                        dj += dn[dp]
                        dn[dp] += 1
                dl = dn
        dk()
        grid = grid[::-1]
        dk()
        return dj
