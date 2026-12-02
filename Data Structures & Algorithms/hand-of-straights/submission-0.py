class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n=len(hand)
        c=Counter()

        for h in hand:
            c[h]+=1

        min_val=min(hand)
        max_val=max(hand)

        while n>0:

            while c[min_val]<=0 and min_val<=max_val:
                min_val+=1
            
            c[min_val]-=1
            value=min_val+1
            for _ in range(groupSize-1):
                if c[value]<=0:
                    return False
                c[value]-=1
                value+=1
            n-=groupSize

        return True    