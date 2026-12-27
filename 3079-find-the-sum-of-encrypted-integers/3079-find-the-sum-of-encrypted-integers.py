class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        s=0
        for i in nums:
            k=max(str(i))
            x=k*len(str(i))
            s+=int(x)
        
        return s
