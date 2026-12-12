class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        k=[]
        for i in arr:
            if i==0:
                k.append(0)
                k.append(0)
            else:
                k.append(i)
        
        arr[:]=k[:len(arr)]