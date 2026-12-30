class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        s=[]
        intervals.sort()
        for i,j in intervals:
            if not s:
                s.append([i,j])
            else:
                if i<=s[-1][1]:
                    a,b=s.pop()
                    s.append([min(i,a), max(j,b)])
                else:
                    s.append([i,j])
        
        return s