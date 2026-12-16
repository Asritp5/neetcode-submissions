class Solution:
    def myFun(self,s,dp,index,n):
        if index>=n:
            return 1

        if dp[index]!=-1:
            return dp[index]

        if s[index]=='0':
            return 0

        count=0
        if index+1>=n or (index+1<n and s[index+1]!='0'):
            count+=self.myFun(s,dp,index+1,n)

        if index+1<n and int(s[index])*10+int(s[index+1])<=26:
            count+=self.myFun(s,dp,index+2,n)

        dp[index]=count
        return count

    def numDecodings(self, s: str) -> int:
        n=len(s)
        dp=[-1]*n
        return self.myFun(s,dp,0,n)
