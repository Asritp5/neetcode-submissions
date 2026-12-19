class Solution:
    def myFun(self,dp,word1,word2,index1,index2):
        if index1<0 and index2<0:
            return 0

        if index1<0 or index2<0:
            if index1<0:
                return abs(index2)+1
            return abs(index1)+1

        if dp[index1][index2]!=-1:
            return dp[index1][index2]
            
        if word1[index1]==word2[index2]:
            val=self.myFun(dp,word1,word2,index1-1,index2-1)
            dp[index1][index2]=val
        else:
            val1=self.myFun(dp,word1,word2,index1-1,index2)
            val2=self.myFun(dp,word1,word2,index1-1,index2-1)
            val3=self.myFun(dp,word1,word2,index1,index2-1)
            dp[index1][index2]=min(val1,val2,val3)+1

        return dp[index1][index2]    
            
    def minDistance(self, word1: str, word2: str) -> int:
        m,n=len(word1),len(word2)

        if m==0 or n==0:
            return max(m,n)

        dp=[[-1]*n for _ in range(m)]

        self.myFun(dp,word1,word2,m-1,n-1)

        return dp[-1][-1]
