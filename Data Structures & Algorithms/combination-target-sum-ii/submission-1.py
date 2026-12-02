class Solution:
    def myFun(self,candidates,target,index,n,temp,res):
        
        if target==0:
            res.append(temp[:])
            return 

        if index>=n:
            return 

        if target>=candidates[index]:
            temp.append(candidates[index])
            self.myFun(candidates,target-candidates[index],index+1,n,temp,res)
            temp.pop()
        
            index+=1
            while index>0 and index<n and candidates[index-1]==candidates[index]:
                index+=1
            self.myFun(candidates,target,index,n,temp,res)    
        
        return 
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        n=len(candidates)

        candidates.sort()
        res=[]
        self.myFun(candidates,target,0,n,[],res)

        return res