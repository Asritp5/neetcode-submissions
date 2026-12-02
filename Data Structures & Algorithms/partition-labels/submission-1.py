class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n=len(s)
        lastIndex={}

        for i in range(n):
            lastIndex[s[i]]=i

        res=[]

        index=0
        while index<n:
            last=lastIndex[s[index]]
            i=index+1
            while i<=last:
                last=max(last,lastIndex[s[i]])
                i+=1
            res.append(last-index+1)
            index=i

        return res    


