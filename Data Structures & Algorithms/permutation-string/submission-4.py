class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        d1 = defaultdict(int)
        for c in s1:
            d1[c] += 1
        
        d2 = defaultdict(int)
        i = 0
        for j in range(len(s2)):
            d2[s2[j]] += 1

            if (j - i + 1) < len(s1):
                continue

            found = True
            for c in d1.keys():
                if c not in d2 or d1[c] != d2[c]:
                    found = False
                    break
            
            if found:
                return True
            
            d2[s2[i]] -= 1
            i += 1
        
        return False

