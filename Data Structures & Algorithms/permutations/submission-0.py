class Solution:
    def myFun(self,temp,res,nums,boolean,n):
        if not True in boolean:
            res.append(temp[:])
            return 

        for i in range(n):
            if boolean[i]:
                boolean[i]=False
                temp.append(nums[i])
                self.myFun(temp,res,nums,boolean,n)
                temp.pop()
                boolean[i]=True

        return 
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        self.myFun([],res,nums,[True]*len(nums),len(nums))

        return res