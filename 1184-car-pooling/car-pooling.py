class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        loc=[0]*1001
        for trip in trips:
            p,f,t=trip
            loc[f]+=p
            loc[t]-=p
        pre=0
        for i in loc:
            pre+=i
            if pre>capacity:
                return False
        return True