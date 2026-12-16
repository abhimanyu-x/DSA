class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        seats.sort()
        students.sort()
        s=0
        for i in range(len(seats)):
            s+=abs(seats[i]-students[i])
        
        return s