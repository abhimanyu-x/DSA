class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        smol=sum(nums[:k])
        larg=sum(nums[-k:])
        return abs(larg-smol)