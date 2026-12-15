class Node:
    def __init__(self):
        self.arr=[None]*26
        self.flag=False

class Trie:
    def __init__(self):
        self.root=Node()

    def add(self,wrd):
        node=self.root

        for ch in wrd:
            index=ord(ch)-ord('a')

            if not node.arr[index]:
                node.arr[index]=Node()
            node=node.arr[index]
        node.flag=True

    def search(self,wrd,l,r):
        node=self.root

        for i in range(l,r+1):
            ch=wrd[i]
            index=ord(ch)-ord('a')

            if not node.arr[index]:
                return False
            node=node.arr[index]

        return node.flag

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie=Trie()
        n=len(s)
        for wrd in wordDict:
            trie.add(wrd)

        dp=[False]*(n+1)
        dp[0]=True

        for i in range(n):
            if not dp[i]:
                continue

            for j in range(i,n):
                if trie.search(s,i,j):
                    dp[j+1]=True
                
        return dp[-1]            


                
