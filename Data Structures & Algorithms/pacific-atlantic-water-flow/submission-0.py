class Solution:
    def dfs(self,heights,x,y,seen,dirs,m,n):
        if (x,y) in seen:
            return 

        seen.add((x,y))

        for dx,dy in dirs:
            x1,y1=x+dx,y+dy

            if 0<=x1<m and 0<=y1<n and (x1,y1) not in seen\
            and heights[x1][y1]>=heights[x][y]:
                self.dfs(heights,x1,y1,seen,dirs,m,n)

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m,n=len(heights),len(heights[0])

        dirs=[(-1,0),(0,-1),(0,1),(1,0)]

        pacific=set()
        for i in range(m):
            self.dfs(heights,i,0,pacific,dirs,m,n)

        for i in range(n):
            self.dfs(heights,0,i,pacific,dirs,m,n)

        atlantic=set()
        for i in range(m):
            self.dfs(heights,i,n-1,atlantic,dirs,m,n)

        for i in range(n):
            self.dfs(heights,m-1,i,atlantic,dirs,m,n)

        return list(pacific & atlantic)    