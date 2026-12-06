class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        g = defaultdict(list)
        i= defaultdict(int)

        for start, end in pairs:
            g[start].append(end)
            i[start] += 1
            i[end] -= 1    

        s= pairs[0][0] 
        for node in i:
            if i[node] == 1:
                s = node
                break

        path = []
        def dfs(curr):
            while g[curr]:
                nextNode = g[curr].pop()
                dfs(nextNode)
                path.append((curr, nextNode))

        dfs(s)
        return path[::-1]