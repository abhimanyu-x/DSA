class Solution:
    def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
        s=0
        for i in range(len(points)-1):
            dx=abs(points[i+1][0]-points[i][0])
            dy=abs(points[i+1][1]-points[i][1])

            s+=max(dx,dy)
        
        return s