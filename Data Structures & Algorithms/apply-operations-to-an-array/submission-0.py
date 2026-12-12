class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                nums[i]=nums[i]*2
                nums[i-1]=0
        k=0
        for num in nums:
            if num!=0:
                nums[k]=num
                k+=1
        while k<len(nums):
            nums[k]=0
            k+=1
        return nums
