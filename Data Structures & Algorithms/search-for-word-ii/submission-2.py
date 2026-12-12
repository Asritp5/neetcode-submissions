class Node:
    def __init__(self):
        self.arr=[None]*26
        self.index=-1

class Trie:
    def __init__(self):
        self.root=Node()
    
    def add(self,words):
        n=len(words)

        for i in range(n):
            word=words[i]
            node=self.root

            for ch in word:
                index=ord(ch)-ord('a')

                if not node.arr[index]:
                    node.arr[index]=Node()
                node=node.arr[index]    
            node.index=i

class Solution:
    def find(self,node,board,i,j,m,n,indexes,dirs):
        if node.index!=-1:
            indexes.append(node.index)
            node.index=-1
                 
        for dx,dy in dirs:
            x1,y1=i+dx,j+dy

            if 0<=x1<m and 0<=y1<n and board[x1][y1]!=-1:
                index=ord(board[x1][y1])-ord('a')

                if node.arr[index]:
                    tmp=board[x1][y1]
                    board[x1][y1]=-1
                    self.find(node.arr[index],board,x1,y1,m,n,indexes,dirs)   
                    board[x1][y1]=tmp

        return 
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie=Trie()
        trie.add(words)

        m,n=len(board),len(board[0])
        
        indexes=[]
        dirs=[(-1,0),(0,1),(0,-1),(1,0)]
        for i in range(m):
            for j in range(n):
                index=ord(board[i][j])-ord('a')
                if trie.root.arr[index]:
                    tmp=board[i][j]
                    board[i][j]=-1
                    self.find(trie.root.arr[index],board,i,j,m,n,indexes,dirs)
                    board[i][j]=tmp
        res=[words[i] for i in indexes]
        return res
