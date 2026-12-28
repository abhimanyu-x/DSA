class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n=len(nums)
        nums.sort()
        k=[]
        for i in range(n):
            for j in range(i+1,n):
                l=j+1
                r=n-1
                while l<r:
                    s=nums[i]+nums[j]+nums[l]+nums[r]
                    if s==target:
                        k.append([nums[i],nums[j],nums[l],nums[r]])
                        l+=1
                        r-=1
                    elif s<target:
                        l+=1
                    else:
                        r-=1
                    
        k=list(set(tuple(i) for i in k))
        return k