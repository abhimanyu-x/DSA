class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos=[]
        neg=[]
        for i in nums:
            if i>0:
                pos.append(i)
            else:
                neg.append(i)
        
        k=[]
        for i in range(len(pos)):
            k.append(pos[i])
            k.append(neg[i])
        
        return k