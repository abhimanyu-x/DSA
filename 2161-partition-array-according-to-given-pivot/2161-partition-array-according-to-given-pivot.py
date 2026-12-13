class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        a=[]
        b=[]
        c=[]
        for i in nums:
            if i<pivot:
                a.append(i)
        for i in nums:
            if i==pivot:
                b.append(i)
        for i in nums:
            if i>pivot:
                c.append(i)
        
        return a+b+c