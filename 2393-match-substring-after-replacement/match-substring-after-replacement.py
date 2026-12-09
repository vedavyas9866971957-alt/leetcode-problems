from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        dic = defaultdict(set)
        for o, n in mappings:
            dic[o].add(n)
        
        n, m = len(s), len(sub)
        
        # Slide the starting point 'l' of the window across 's'
        for l in range(n - m + 1):
            match = True
            # Check each character in 'sub' against the window in 's'
            for r in range(m):
                s_char = s[l + r]
                sub_char = sub[r]
                
                # If characters don't match directly and cannot be replaced, break
                if s_char != sub_char and s_char not in dic[sub_char]:
                    match = False
                    break
            
            if match:
                return True
                
        return False
