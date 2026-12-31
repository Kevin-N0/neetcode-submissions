class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Hash Map / Sorting, O(n log n), O(1)
        count_map = {}

        for num in nums:
            count_map[num] = count_map.get(num, 0) + 1
        
        arr = []
        for num, cnt in count_map.items():
            arr.append([cnt, num])
        arr.sort()
        
        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        
        return res
        