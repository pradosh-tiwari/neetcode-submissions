class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean=[]
 
      #n="".join(s).lower()
        for s1 in s.lower():
            if s1.isalnum():
                clean.append(s1)

        #clean_rev=list(reversed(clean))

        return clean==clean[::-1]