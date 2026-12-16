class Solution:
    def myFun(self,coins,dp,amount,index,n):
        if amount==0:
            return 1

        if index>=n:
            return 0

        if dp[index][amount]!=-1:
            return dp[index][amount]
        
        val=0
        if amount>=coins[index]:
            val=self.myFun(coins,dp,amount-coins[index],index,n)
            val+=self.myFun(coins,dp,amount,index+1,n)

        dp[index][amount]=val
        return dp[index][amount]        
    def change(self, amount: int, coins: List[int]) -> int:
        n=len(coins)
        coins.sort()
        dp=[[-1]*(amount+1)for _ in range(n)]
        return self.myFun(coins,dp,amount,0,n)
