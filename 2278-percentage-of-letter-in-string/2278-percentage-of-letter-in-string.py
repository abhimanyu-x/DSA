class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        x=s.count(letter)
        return floor((x/len(s))*100)