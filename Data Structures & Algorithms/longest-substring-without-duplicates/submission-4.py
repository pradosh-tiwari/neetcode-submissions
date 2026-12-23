class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l,r,n=0,0,len(s)
        long=0
        chdict={}

        for r in range(len(s)):

            if s[r] in chdict:
                l=max(chdict[s[r]]+1,l)

            chdict[s[r]]=r

            long=max(long, r-l+1)
        return long             