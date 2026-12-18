class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        new=[abs(x) for x in nums]
        new.sort()
        for i in range(len(new)):
            new[i]=new[i]*new[i]
        return new
