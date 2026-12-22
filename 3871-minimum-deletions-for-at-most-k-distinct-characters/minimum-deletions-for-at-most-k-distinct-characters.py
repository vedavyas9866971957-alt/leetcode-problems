class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dic={}
        for ch in s:
            dic[ch]=dic.get(ch,0)+1
    
        counts = sorted(dic.values())
        return sum(counts[:len(counts) - k]) if len(counts) > k else 0
