class Solution:
    def minNumberOperations(self, target: list[int]) -> int:
        s=0
        for i in range(1,len(target)):
            s+=max(0,target[i]-target[i-1])
        
        return target[0]+s