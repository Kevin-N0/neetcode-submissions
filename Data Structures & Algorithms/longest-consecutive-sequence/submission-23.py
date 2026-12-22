class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Brute Force
        # TC: O(n^2)
        # SC: O(n)
        # res = 0
        # nums_set = set(nums)
        # for num in nums:
        #     longest_streak, curr = 0, num
        #     while curr in nums_set:
        #         longest_streak += 1
        #         curr += 1
        #     res = max(res, longest_streak)
        # return res

        # Sorting
        # TC: O(n log n)
        # SC: O(n)
        if not nums:
            return 0
        nums.sort()

        res = 0
        curr = nums[0]
        longest_streak = 0
        i = 0
        
        while i < len(nums):
            if curr != nums[i]:
                curr = nums[i]
                longest_streak = 0
            while i < len(nums) and nums[i] == curr:
                i += 1
            longest_streak += 1
            curr += 1
            res = max(res, longest_streak)
        return res


         