class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        count1={}

        for i in range(len(s1)):
            count1[s1[i]]=1+count1.get(s1[i],0)

        need=len(count1)

        for j in range(len(s2)):

            count2={}
            curr=0
            for k in range (j,len(s2)):
                count2[s2[k]]=1+count2.get(s2[k],0)
                #print(j,k)
                if count1.get(s2[k],0)<count2[s2[k]]:
                    break
                if count1.get(s2[k],0)==count2[s2[k]]: 
                    curr+=1

                if curr==need:
                    return True

        return False            







        