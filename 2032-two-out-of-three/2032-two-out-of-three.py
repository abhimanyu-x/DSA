class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        k=[]
        for i in nums1:
            if i in nums2 or i in nums3:
                k.append(i)

        for i in nums2:
            if (i in nums1 or i in nums3) and i not in k:
                k.append(i)

        for i in nums3:
            if (i in nums1 or i in nums2) and i not in k:
                k.append(i)

        return list(set(k))