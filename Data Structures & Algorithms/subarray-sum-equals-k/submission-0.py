class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix={0:1}
        count=0
        s=0
        for i in range(len(nums)):
            s+=nums[i]
            if s-k in prefix:
                count+=prefix[(s-k)]
            if s not in prefix:
                prefix[s]=1
            else:
                prefix[s]+=1
        return count