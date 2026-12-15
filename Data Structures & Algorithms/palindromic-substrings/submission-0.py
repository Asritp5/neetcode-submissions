class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s)

        count=n

        for i in range(1,n):
            left,right=i-1,i
            while left>=0 and right<n and s[left]==s[right]:
                left-=1
                right+=1
                count+=1

        for i in range(1,n):
            left,right=i-1,i+1
            while left>=0 and right<n and s[left]==s[right]:
                left-=1
                right+=1
                count+=1

        return count        

