class Solution:
    def isPalindrome(self,s,start,end):
        end-=1
        while start<=end:
            if s[start]!=s[end]:
                return False
            start+=1
            end-=1

        return True

    def partition(self, s: str) -> List[List[str]]:
        n=len(s)
        res=[]

        self.myFun(s,0,0,n,res,[])
        return res

    def myFun(self,s,start,end,n,res,temp):
        if end>=n:
            if self.isPalindrome(s,start,end):
                temp.append(s[start:end])
                res.append(temp[:])
                temp.pop()
                return True
            
            return False

        if start!=end and self.isPalindrome(s,start,end):
            temp.append(s[start:end])
            self.myFun(s,end,end+1,n,res,temp)
            temp.pop()

        self.myFun(s,start,end+1,n,res,temp)
    