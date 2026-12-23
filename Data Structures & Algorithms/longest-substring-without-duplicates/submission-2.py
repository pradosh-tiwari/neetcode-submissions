class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        long=0

        for i in range(len(s)):
            ch_set=set()
            for j in range(i, len(s)):

                if s[j] in ch_set:
                    break
                ch_set.add(s[j]) 

            long=max(long, len(ch_set))

        return long    
