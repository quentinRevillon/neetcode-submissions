class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        curr = []
        m, n = len(grid), len(grid[0])

        def update(i, j, v):
            grid[i][j] = v
            curr.append((i,j,v))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    curr.append((i,j,0))

        while curr:
            i, j, v = curr.pop(0)
            if i+1 < m and grid[i+1][j] == 2**31-1:
                update(i+1, j, v+1)

            if j+1 < n and grid[i][j+1] == 2**31-1:
                update(i, j+1, v+1)

            if j-1 >= 0 and grid[i][j-1] == 2**31-1:
                update(i, j-1, v+1)

            if i-1>=0 and grid[i-1][j] == 2**31-1:
                update(i-1, j, v+1)

        