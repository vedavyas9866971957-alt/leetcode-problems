class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        
        def recur(n,k,t):
            if n==1:
                if t==1:
                    return 1
                return 0
            no=k-2**(n-2)  
            if no<1:
                return recur(n-1,k,t)
            return recur(n-1,no,t^1)
        return recur(n,k,0)