from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        t_dict = Counter(t)
        s_dict = Counter(s)

        return s_dict == t_dict
        if len(s) != len(t):
            return False

