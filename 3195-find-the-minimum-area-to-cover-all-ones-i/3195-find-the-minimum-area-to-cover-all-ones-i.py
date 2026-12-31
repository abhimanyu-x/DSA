class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        maxrow=0
        maxcol=0
        minrow=float('inf')
        mincol=float('inf')
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    maxrow=max(i,maxrow)
                    maxcol=max(j,maxcol)
                    minrow=min(i,minrow)
                    mincol=min(j,mincol)
        h=maxrow-minrow+1
        w=maxcol-mincol+1
        return h*w