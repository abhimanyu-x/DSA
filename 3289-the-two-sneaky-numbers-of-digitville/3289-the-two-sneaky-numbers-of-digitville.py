class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        s=set()
        k=[]
        for i in nums:
            if i not in s:
                s.add(i)
            else:
                k.append(i)
        
        return k