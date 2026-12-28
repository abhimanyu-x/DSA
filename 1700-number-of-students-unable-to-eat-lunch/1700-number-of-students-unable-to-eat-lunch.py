class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        if sorted(students)==sorted(sandwiches):
            return 0
        
        k=students.copy()
        i=0
        while k:
            if sandwiches[i] not in k:
                return len(k)
            if k[0]!=sandwiches[i]:
                k.append(k[0])
                k.pop(0)
            else:
                k.pop(0)
                i+=1