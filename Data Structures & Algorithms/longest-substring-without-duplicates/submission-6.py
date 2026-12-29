class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        a=set()
        res=0
        for r in range(len(s)):
            while s[r] in a:
                a.remove(s[l])
                l+=1
            a.add(s[r])
            res=max(res,r-l+1)
        return res
            

            
            

                  