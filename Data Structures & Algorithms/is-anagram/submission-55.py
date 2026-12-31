class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Hash Table (using array)
        if len(s) != len(t):
            return False
        
        counts = [0] * 26
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
        
        for val in counts:
            if val != 0:
                return False
        
        return True
            
        