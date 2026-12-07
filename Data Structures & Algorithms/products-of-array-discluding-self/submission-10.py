class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Brute Force
        # TC: O(n^2)
        # SC: O(1) extra space; O(n) space for output array are you eating now
        # num_len = len(nums)
        # res = [0] * num_len
        # for i in range(num_len):
        #     prod = 1
        #     for j in range(num_len):
        #         if i == j:
        #             continue
        #         prod *= nums[j]
        #     res[i] = prod
        # return res OK
        
        # Prefix & Suffix Arrays 
        # TC: O(n + n + n) -> O(n)
        # SC: O(n + n) -> O(n) aux | O(n + n + n) -> O(n) total (with res)
        nums_len = len(nums)
        res = [0] * nums_len
        prefix_prods = [0] * nums_len
        suffix_prods = [0] * nums_len

        prefix_prods[0] = 1
        suffix_prods[nums_len - 1] = 1

        for i in range(1, nums_len):
            prefix_prods[i] = nums[i - 1] * prefix_prods[i - 1]
        for i in range(nums_len - 2, -1, -1):
            suffix_prods[i] = nums[i + 1] * suffix_prods[i + 1]
        for i in range(nums_len):
            res[i] = prefix_prods[i] * suffix_prods[i]
        return res





        