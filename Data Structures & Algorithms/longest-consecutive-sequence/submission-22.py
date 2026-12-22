class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Hash Set
        # TC: O(n)
        # SC: O(n)
        nums_set = set(nums)
        longest_streak = 0
        for num in nums_set:
            if num - 1 not in nums_set:
                length = 1
                while num + length in nums_set:
                    length += 1
                longest_streak = max(longest_streak, length)
        return longest_streak