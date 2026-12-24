from collections import Counter
class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        mp=Counter(nums)
        s=0
        for i in mp:
            if mp[i]%k==0:
                s+=mp[i]*i
        
        return s