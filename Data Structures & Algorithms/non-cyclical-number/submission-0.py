class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n!=1 and n not in seen:
            seen.add(n)
            temp=n
            s=0
            while temp>0:
                digi=temp%10
                s+=digi**2
                temp=temp//10
            n=s
        return n==1