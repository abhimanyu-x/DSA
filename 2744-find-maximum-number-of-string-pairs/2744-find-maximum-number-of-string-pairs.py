class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        x=set()
        c=0
        for i in words:
            if i[::-1] in x:
                c+=1
            x.add(i)
        
        return c