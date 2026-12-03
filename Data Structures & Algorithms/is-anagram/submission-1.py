from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        group1=Counter(s)
        group2=Counter(t)
        for key,val in group1.items():
            if key not in group2 or group2[key]!=val:
                return False
        for key,val in group2.items():
            if key not in group1 or group1[key]!=val:
                return False
        return True