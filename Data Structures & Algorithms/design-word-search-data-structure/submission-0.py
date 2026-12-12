class Node:
    def __init__(self):
        self.arr=[None]*26
        self.flag=False

class WordDictionary:

    def __init__(self):
        self.root=Node()    

    def addWord(self, word: str) -> None:
        node=self.root

        for ch in word:
            index=ord(ch)-ord('a')
            if not node.arr[index]:
                node.arr[index]=Node()
            node=node.arr[index]

        node.flag=True        

    def searchWord(self,word,index,n,node):
        if index==n:
            return node.flag

        if word[index]=='.':
            for i in range(26):
                if node.arr[i]:
                    if self.searchWord(word,index+1,n,node.arr[i]):
                        return True
            return False
        else:                
            i=ord(word[index])-ord('a')
            if not node.arr[i]:
                return False
            return self.searchWord(word,index+1,n,node.arr[i])

        
    def search(self, word: str) -> bool:
        return self.searchWord(word,0,len(word),self.root)

