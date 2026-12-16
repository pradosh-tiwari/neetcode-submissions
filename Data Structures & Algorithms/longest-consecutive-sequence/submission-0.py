class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        longest=0

        for n in nums:
            cur_long=1
            while n+1 in nums:
                n=n+1
                cur_long=cur_long+1
            longest=max(longest,cur_long)  

        return longest      