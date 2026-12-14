class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        k=[]
        for i in nums:
            if i%2==0:
                k.append(0)
            else:
                k.append(1)
        
        return sorted(k)