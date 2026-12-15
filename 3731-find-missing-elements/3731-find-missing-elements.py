class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        a=min(nums)
        b=max(nums)
        k=[]
        for i in range(a,b):
            if i not in nums:
                k.append(i)
        
        return k