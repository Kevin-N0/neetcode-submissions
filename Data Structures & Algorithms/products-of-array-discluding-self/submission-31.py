class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_len = len(nums)
        prefix, suffix, res = [0] * nums_len, [0] * nums_len, [0] * nums_len
        prefix[0], suffix[-1] = 1, 1
        
        for i in range(1, nums_len):
            prefix[i] = prefix[i - 1] * nums[i - 1]
        for i in range(nums_len -2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        for i in range(nums_len):
            res[i] = prefix[i] * suffix[i]
        return res
