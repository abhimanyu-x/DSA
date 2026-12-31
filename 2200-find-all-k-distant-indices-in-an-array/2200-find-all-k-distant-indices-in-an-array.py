class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        x=set()
        for i in range(len(nums)):
            for j in range(len(nums)):
                if abs(i-j)<=k and nums[j]==key:
                    x.add(i)
        
        return list(x)