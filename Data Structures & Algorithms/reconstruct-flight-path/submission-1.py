class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj=defaultdict(list)

        for fro,to in tickets:
            adj[fro].append(to)

        for key in adj.keys():
            adj[key].sort(reverse=True)

        res=[]
        def dfs(node):
            while adj[node]:
                adjNode=adj[node].pop()
                dfs(adjNode)
            res.append(node)
        
        dfs("JFK")
        
        return res[::-1]                