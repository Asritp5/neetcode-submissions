class Solution:
    def myFun(self,dp,matrix,dirs,i,j,m,n):
        if dp[i][j]!=-1:
            return dp[i][j]

        max_val=0
        for dx,dy in dirs:
            x,y=i+dx,j+dy
            if 0<=x<m and 0<=y<n and matrix[x][y]>matrix[i][j]:
                val=self.myFun(dp,matrix,dirs,x,y,m,n)
                max_val=max(max_val,val)

        dp[i][j]=max_val+1
        return dp[i][j]

    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n=len(matrix),len(matrix[0])

        dp=[[-1]*n for _ in range(m)]
        dirs=[(-1,0),(0,-1),(0,1),(1,0)]

        max_val=0
        for i in range(m):
            for j in range(n):
                if dp[i][j]==-1:
                    val=self.myFun(dp,matrix,dirs,i,j,m,n)
                    max_val=max(max_val,val)

        return max_val