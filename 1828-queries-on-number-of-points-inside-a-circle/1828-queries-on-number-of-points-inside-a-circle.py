class Solution:
    def countPoints(self, points: list[list[int]], queries: list[list[int]]) -> list[int]:
        q=queries
        p=points
        k=[]
        for i in q:
            c=0
            for j in p:
                if (j[0]-i[0])**2 +(j[1]-i[1])**2 <=(i[2])**2:
                    c+=1
            k.append(c)
        
        return k
