import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def get_hours(rate):
            s=0
            for i in piles:
                s+=math.ceil((i/rate))
            return s
            
        l=1
        r=max(piles)
        s=[]

        while l<=r:
            m=(l+r)//2
            curHours=get_hours(m)
            # print(m,curHours)
            if curHours<=h:
                r=m-1
                s.append(m)
            else:
                l=m+1
        return s.pop()
            




        


                
        