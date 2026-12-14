class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        final={}
        for num in nums:
            final[num]=1+ final.get(num,0)

        arr=[]
        for n,c in final.items():
            arr.append([c,n])
        arr.sort()
        
        res=[]
        while len(res)<k:
            res.append(arr.pop()[1])
        
        return res