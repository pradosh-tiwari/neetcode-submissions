class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l,r,n=0,0,len(s)
        long=0
        chset=set()

        for r in range(len(s)):

            while s[r] in chset:
                chset.remove(s[l])
                l+=1
            chset.add(s[r])

            long=max(long, r-l+1)
        return long             