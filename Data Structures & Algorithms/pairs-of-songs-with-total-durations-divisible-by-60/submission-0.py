class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        freq=[0]*60
        ans=0
        for t in time:
            r=t%60
            need=(60-r)%60
            ans+=freq[need]
            freq[r]+=1
        return ans