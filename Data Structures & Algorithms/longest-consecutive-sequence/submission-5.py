class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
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
            while i < len(nums) and curr == nums[i]:
                i += 1
            longest_streak += 1
            curr += 1
            res = max(res, longest_streak)
        
        
        return res
            
            

        