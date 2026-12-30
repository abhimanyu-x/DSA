class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        grid=[]
        for i in range(n):
            row=[]
            for j in range(n):
                row.append((i*n)+j)
            grid.append(row)
        
        i=j=0
        pos=0
        for k in commands:
            if k=="UP":
                pos=grid[i-1][j]
                i-=1
            elif k=="DOWN":
                pos=grid[i+1][j]
                i+=1
            elif k=="RIGHT":
                pos=grid[i][j+1]
                j+=1
            else:
                pos=grid[i][j-1]
                j-=1
        
        return pos
