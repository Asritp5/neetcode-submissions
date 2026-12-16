class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n=len(coins)
        coins.sort()

        prev=[0]*(amount+1)

        for i in range(amount+1):
            if i%coins[0]==0:
                prev[i]=1

        for i in range(1,n):
            cur=[0]*(amount+1)
            for j in range(amount+1):
                if j>=coins[i]:
                    cur[j]+=prev[j]
                    cur[j]+=cur[j-coins[i]]
                else:
                    cur[j]=prev[j]
            prev=cur        
        return prev[-1]