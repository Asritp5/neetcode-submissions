class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n=len(hand)
        if n%groupSize:
            return False

        c=Counter(hand)
        hand=list(c.keys())
        heapq.heapify(hand)

        while hand:
            
            min_val=hand[0]
            value=min_val
            for i in range(groupSize):
                if c[value]<=0:
                    return False
                c[value]-=1
                if c[value]==0:
                    if value!=hand[0]:
                        return False
                    heapq.heappop(hand)    
                value+=1
            
        return True    