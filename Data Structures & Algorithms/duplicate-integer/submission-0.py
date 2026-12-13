class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
 #       set_all=set(nums)
 #       if len(set_all)!=len(nums):
 #           return True
 #       return False    
        seen= set()

        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False        