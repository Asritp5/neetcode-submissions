class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total=sum(nums)
        
        if total<target:
            return 0

        n=len(nums)
        dp=[[0]*(2*total+1)for _ in range(n)]

        dp[0][nums[0]+total]=1
        dp[0][-nums[0]+total]+=1

        for i in range(1,n):
            for j in range(2*total+1):
                if dp[i-1][j]!=0:
                    dp[i][j-nums[i]]+=dp[i-1][j]
                    dp[i][j+nums[i]]+=dp[i-1][j]


        return dp[-1][target+total]            
