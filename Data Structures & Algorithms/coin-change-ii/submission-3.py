class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n=len(coins)
        
        cur=[0]*(amount+1)
        cur[0]=1
        for i in range(n):
            for j in range(amount+1):
                if j>=coins[i]:
                    cur[j]+=cur[j-coins[i]]
                       
        return cur[-1]