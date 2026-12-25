class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        k=[]
        for i in words:
            k.extend(i.split(separator))
        
        while "" in k:
            k.remove("")
        return k