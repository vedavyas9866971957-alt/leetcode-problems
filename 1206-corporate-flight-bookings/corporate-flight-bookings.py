class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans=[0]*(n+1)
        for f,t,s in bookings:
            ans[f-1]+=s
            ans[t]-=s

        for i in range(1,n):
            ans[i]+=ans[i-1]
        ans.pop()
        return ans