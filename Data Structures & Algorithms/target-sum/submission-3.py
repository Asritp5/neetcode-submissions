class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total=sum(nums)
        
        if total<target:
            return 0

        n=len(nums)
        prev=[0]*(2*total+1)

        prev[nums[0]+total]=1
        prev[-nums[0]+total]+=1

        for i in range(1,n):
            cur=[0]*(2*total+1)
            for j in range(2*total+1):
                if prev[j]!=0:
                    cur[j-nums[i]]+=prev[j]
                    cur[j+nums[i]]+=prev[j]
            prev=cur

        return prev[target+total]            
