class Solution:
    def myFun(self,dp,s,t,index1,index2):
        if index1<0 or index2<0:
            return 0

        if dp[index1][index2]!=-1:
            return dp[index1][index2]

        if index2==0:
            if s[index1]==t[0]:
                dp[index1][0]=1
            else:
                dp[index1][0]=0

            dp[index1][0]+=self.myFun(dp,s,t,index1-1,0)    
            return dp[index1][0]

        take=0
        if s[index1]==t[index2]:
            take=self.myFun(dp,s,t,index1-1,index2-1)
        not_take=self.myFun(dp,s,t,index1-1,index2)

        dp[index1][index2]=take+not_take
        return dp[index1][index2]

    def numDistinct(self, s: str, t: str) -> int:
        m,n=len(s),len(t)

        dp=[[-1]*n for _ in range(m)]

        self.myFun(dp,s,t,m-1,n-1)
        
        return dp[-1][-1]