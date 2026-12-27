class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Hash Map
        # SC: O(n^2); where m is num of unique triplets, n is len of given array 
        # TC: O(n) - excludes space used for output list, O(n) used for freq. map, if output list is included space is O(n + m), which is O(n^2) worst case
        nums.sort()
        count_map = defaultdict(int)
        for num in nums:
            count_map[num] += 1
        res = []
        for i in range(len(nums)):
            count_map[nums[i]] -= 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, len(nums)):
                count_map[nums[j]] -= 1
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue                
                target = -(nums[i] + nums[j])
                if count_map[target] > 0:
                    res.append([nums[i], nums[j], target])
            for j in range(i + 1, len(nums)):
                count_map[nums[j]] += 1
        return res








        # Brute Force, where m is num of unique triplets, n is len of given array; 
        # O(n^3), O(m) - excludes space used for output list
        # res = set()
        # nums.sort()
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         for k in range(j + 1, len(nums)):
        #             if nums[i] + nums[j] + nums[k] == 0:
        #                 triplet = (nums[i], nums[j], nums[k])
        #                 res.add(triplet)
        # return [list(t) for t in res]