class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        m,n=len(intervals),len(queries)
        intervals.sort()
        index1=0
        res={}
        heap=[]

        for q in sorted(queries):
            while index1<m and q>=intervals[index1][0]:
                size=intervals[index1][1]-intervals[index1][0]+1
                heapq.heappush(heap,(size,intervals[index1][1]))

                index1+=1

            
            while heap and heap[0][1]<q:
                heapq.heappop(heap)

            if heap:
                res[q]=heap[0][0]
            else:
                res[q]=-1    
            
        return [res[q] for q in queries]                    