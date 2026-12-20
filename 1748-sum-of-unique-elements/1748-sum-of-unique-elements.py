class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        mp={}
        for i in nums:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        s=0
        for i in mp:
            if mp[i]==1:
                s+=i

        return s