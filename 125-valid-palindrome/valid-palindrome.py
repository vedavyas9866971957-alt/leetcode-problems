class Solution:
    def isPalindrome(self, s: str) -> bool:
        res=[]
        for c in s:
            if c.isalnum():
                if c.isdigit():
                    res.append(c)
                else:
                    res.append(c.lower())
        
        left=0
        right=len(res)-1
        while(right>left):
            if res[left]!=res[right]:
                return False
            left+=1
            right-=1
        return True

