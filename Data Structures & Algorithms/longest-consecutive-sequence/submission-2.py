class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        f=set(nums)
        nums=list(f)
       
        res=0
        for i in nums:
            if (i-1) in f:
                continue
            else:
                c=0
                r=i
                while r in f:
                    c+=1
                    r+=1
                res=max(res,c)
        return res
            
            
        