class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        res=[]
        pl=1
        for i in range(n):
            res.append(pl)
            pl=pl*nums[i]

        pr=1
        for i in range(n-1,-1,-1):
            res[i]=res[i]*pr
            pr=pr*nums[i]

        return res    


        