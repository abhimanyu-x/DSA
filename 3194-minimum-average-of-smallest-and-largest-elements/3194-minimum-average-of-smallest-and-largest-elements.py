class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        a=[]
        for i in range(len(nums)//2):
            ma=max(nums)
            nums.remove(ma)
            mi=min(nums)
            nums.remove(mi)
            a.append((mi+ma)/2)
        
        return min(a)