class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Reverse String
        # TC: O(n)
        # SC: O(n)
        new_str = ""
        for c in s:
            if c.isalnum():
                new_str += c.lower()
        return new_str == new_str[::-1]