class Solution:
    def longestPalindrome(self, s: str) -> str:
    
        left=0
        right=0
        maxl=1
        for c in range(len(s)-1):
            l=r=c
            while(l>=0 and r<len(s) and s[l]==s[r]):
                if r-l+1>maxl:
                    maxl=r-l+1
                    left=l
                    right=r
                l-=1
                r+=1
            l=c
            r=c+1
            while(l>=0 and r<len(s) and s[l]==s[r]):
                if r-l+1>maxl:
                    maxl=r-l+1
                    left=l
                    right=r
                l-=1
                r+=1
            
        return s[left:right+1]