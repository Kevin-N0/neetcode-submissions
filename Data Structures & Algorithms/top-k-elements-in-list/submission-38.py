class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # HashMap / Sorting, TC: O(n log n), SC: O(n)
        nums_map ={}
        for num in nums:
            nums_map[num] = nums_map.get(num, 0) + 1
        
        arr = []
        for num, cnt in nums_map.items():
            arr.append([cnt, num])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        
        return res

        