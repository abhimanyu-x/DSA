class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        k=nums.copy()
        for i in nums:
            k.append(int(str(i)[::-1]))
        
        return len(set(k))