"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        node_to_new={}
        visited=set()

        queue=deque([node,])

        while queue:
            n=queue.popleft()
            visited.add(n)
            
            temp=[]
            if n not in node_to_new:
                node_to_new[n]=Node(n.val)

            for nei in n.neighbors:
                if nei not in node_to_new:
                    node_to_new[nei]=Node(nei.val)     
                if nei not in visited:
                    visited.add(nei)
                    queue.append(nei)
                temp.append(node_to_new[nei])

            node_to_new[n].neighbors=temp 

        return node_to_new[node]