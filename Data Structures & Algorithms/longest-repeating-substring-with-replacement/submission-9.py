class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        long=0
        max_c=0
        for i in range(len(s)):  
            c=0
    
            for j in range(i,len(s)):
                if s[j]==s[i]:
                    c+=1
                    max_c=max(max_c,c)
                    #print(c)
                if  (j-i+1-c<=k):
                    long=max(long, j-i+1)
                    #print("long:",long)
                else: break
            #print(max_c)
            if max_c>=len(s)-k:
                #print(max_c)
                long=len(s)   

        return long        


        