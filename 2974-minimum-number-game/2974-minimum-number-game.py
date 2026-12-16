class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        k=[]
        for i in range(len(nums)//2):
            a=min(nums)
            nums.remove(a)
            b=min(nums)
            nums.remove(b)
            k.append(b)
            k.append(a)
        
        return k