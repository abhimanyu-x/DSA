class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        k=[]
        for i in range(len(nums)):
            l=i+1
            r=len(nums)-1
            while l<r:
                s=nums[i]+nums[l]+nums[r]
                if s==0:
                    k.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                elif s<0:
                    l+=1
                else:
                    r-=1
        
        k=list(set(tuple(i) for i in k))
        return k
