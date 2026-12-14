class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        s=0
        for i in operations:
            if i[0]=="-" or i[1]=="-":
                s-=1
            else:
                s+=1
        
        return s