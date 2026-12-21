class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        has=defaultdict(int)

        for i in range(len(numbers)-1):
            diff=target-numbers[i]
            #print(diff)
            if diff in has:
                #print([has[diff]+1,i+1])
                return [has[diff]+1,i+1]
            
            has[numbers[i]]=i

        return []    
