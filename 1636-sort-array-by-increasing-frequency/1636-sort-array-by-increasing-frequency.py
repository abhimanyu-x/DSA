class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        mp={}
        for i in nums:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        mp=dict(sorted(mp.items(),key=lambda x:(x[1],-x[0])))
        k=[]
        for i in mp:
            k.extend([i]*mp[i])
        
        return k
