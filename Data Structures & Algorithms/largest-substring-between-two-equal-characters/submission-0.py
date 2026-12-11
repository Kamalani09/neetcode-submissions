class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        f={}
        ans=-1
        for i,v in enumerate(s):
            if v in f:
                ans=max(ans,i-f[v]-1)
            else:
                f[v]=i
        return ans