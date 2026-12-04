class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Optimal - Prefix & Suffix In-Place
        # TC: O(n + n) -> O(n)
        # SC: O(1) aux | O(n) total (with res)
        # Note: Division: Just say "Normally we could take the total product and divide by nums[i] while counting zeros, but since division is disallowed, I'll use prefix and suffix products instead.
        nums_len = len(nums)
        res = [1] * nums_len

        prefix_prod = 1
        for i in range(nums_len):
            res[i] = prefix_prod
            prefix_prod *= nums[i]
        
        suffix_prod = 1
        for i in range(nums_len - 1, -1, -1):
            res[i] *= suffix_prod
            suffix_prod *= nums[i]
        
        return res
        
        