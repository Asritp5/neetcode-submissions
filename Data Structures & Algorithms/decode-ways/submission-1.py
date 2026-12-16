class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        dp=[0]*(n+1)
        dp[-1]=1

        for i in range(n-1,-1,-1):
            if s[i]=='0':
                continue

            val=dp[i+1]
            if i+1<n and int(s[i])*10+int(s[i+1])<=26:
                val+=dp[i+2]

            dp[i]=val    

        return dp[0]    