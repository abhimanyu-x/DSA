class Solution:
    def minOperations(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        elif len(nums)==2:
            if nums[1]>nums[0]:
                return 0
            else:
                return (nums[0]+1)-nums[1]
        
        else:
            s=0
            for i in range(1,len(nums)):
                if nums[i]<=nums[i-1]:
                    s+=(nums[i-1]+1)-nums[i]
                    nums[i]=nums[i-1]+1
            
            return s