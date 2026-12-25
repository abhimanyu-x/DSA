class Solution:
    def busyStudent(self, startTime: list[int], endTime: list[int], queryTime: int) -> int:
        c=0
        for i in range(len(startTime)):
            for j in range(startTime[i],endTime[i]+1):
                if j==queryTime:
                    c+=1
                    break
        
        return c