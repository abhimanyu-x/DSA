class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
        nums.sort()
        x=[]
        n=len(nums)
        for i in range(0,n,3):
            x.append(nums[i:i+3])
        
        c=0
        for i in x:
            if i[2]-i[0]>k:
                return []
        
        return x
