class Solution:
    def convertDateToBinary(self, date: str) -> str:
        x=date.split("-")
        k=[]
        for i in x:
            k.append(bin(int(i))[2::])
        
        return "-".join(k)
        
