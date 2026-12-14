class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        for i in nums:
            pdt=1
            for j in nums:
                if i!=j:
                    pdt=pdt*j
            res.append(pdt)
        
        return res