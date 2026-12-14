class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        for i,a in enumerate(nums):
            pdt=1
            for j,b in enumerate(nums):
                if i!=j:
                    pdt=pdt*b
            res.append(pdt)
        
        return res