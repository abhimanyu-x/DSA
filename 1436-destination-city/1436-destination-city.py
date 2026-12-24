class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        a=set()
        b=set()
        for i in paths:
            a.add(i[0])
            b.add(i[1])

        return (b-a).pop()