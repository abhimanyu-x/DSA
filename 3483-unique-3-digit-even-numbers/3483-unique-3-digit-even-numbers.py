from itertools import permutations
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        c=0
        x=set(permutations(digits,3))
        for i in x:
            if i[0]==0:
                continue
            else:
                k=int("".join(map(str,i)))
                if k%2==0:
                    c+=1
        
        return c