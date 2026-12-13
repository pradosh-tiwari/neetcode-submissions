class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        op=[]
        for i in range(len(nums)-1):
            new_tar=target-nums[i]
            s=i+1
            for j in range(s,len(nums)):
                if new_tar== nums[j]:
                    op.append(i)
                    op.append(j)
        return op
        