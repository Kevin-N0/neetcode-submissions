class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # BF
        # TC: O(n^2), SC: O(1)
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]
        # return []

        # Hashmap
        # TC: O(n); SC: O(n)
        prev_map = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in prev_map:
                return [prev_map[diff], i]
            prev_map[n] = i
        return []
