class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_len = len(nums)
        res = [1] * nums_len

        prefix_prod = 1
        for i in range(nums_len):
            res[i] = prefix_prod
            prefix_prod *= nums[i]
        
        postfix_prod = 1
        for i in range(nums_len - 1, -1, -1):
            res[i] *= postfix_prod
            postfix_prod *= nums[i]
        return res

        
