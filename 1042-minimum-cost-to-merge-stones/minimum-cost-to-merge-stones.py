class Solution:
    def mergeStones(self, stones: list[int], k: int) -> int:
        n=len(stones)
        if (n-1)%(k-1)!=0:
            return -1
        prefix=[0]*(n+1)
        for i in range(n):
            prefix[i+1]=prefix[i]+stones[i]
        dp=[[0]*n for _ in range(n)]
        for length in range(k,n+1):
            for i in range(n-length+1):
                j=i+length-1
                best=float("inf")
                for p in range(i,j,k-1):
                    best=min(best,dp[i][p]+dp[p+1][j])
                if (j-i)%(k-1)==0:
                    best+=prefix[j+1]-prefix[i]
                dp[i][j]=best
        return dp[0][n-1]

                