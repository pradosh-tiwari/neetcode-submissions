class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()

        longest=1
        cur_long=1

        for i in range(1, len(nums)):
            if nums[i]==nums[i-1]:
                continue

            if nums[i]==nums[i-1]+1: 
                cur_long= cur_long+1
            else:
                longest=max(longest,cur_long)
                cur_long=1
                print(longest)

        return max(longest,cur_long)
        