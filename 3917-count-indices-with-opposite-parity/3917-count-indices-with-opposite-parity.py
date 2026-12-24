class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        k=[]
        for i in range(len(nums)):
            c=0
            for j in range(i+1,len(nums)):
                if nums[i]%2==0:
                    if nums[j]%2==1:
                        c+=1
                else:
                    if nums[j]%2==0:
                        c+=1
            k.append(c)
        
        return k