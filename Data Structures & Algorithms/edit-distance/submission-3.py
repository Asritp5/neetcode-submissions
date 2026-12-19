class Solution:        
    def minDistance(self, word1: str, word2: str) -> int:
        m,n=len(word1),len(word2)

        if m==0 or n==0:
            return max(m,n)

        prev=[0]*(n+1)
        
        for i in range(n+1):
            prev[i]=i

        for i in range(1,m+1):
            cur=[0]*(n+1)
            cur[0]=i
            for j in range(1,n+1):
                if word1[i-1]==word2[j-1]:
                    cur[j]=prev[j-1]
                else:
                    val1=prev[j-1]
                    val2=prev[j]
                    val3=cur[j-1]
                    cur[j]=min(val1,val2,val3)+1
            prev=cur     

        return prev[-1]               