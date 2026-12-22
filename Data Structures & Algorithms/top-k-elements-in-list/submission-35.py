class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # HM/Sorting: O(n log n), O(n)
        # count_map = {}
        # for num in nums:
        #     count_map[num] = count_map.get(num, 0) + 1
        # arr = []
        # for num, cnt in count_map.items():
        #     arr.append([cnt, num])
        # arr.sort()
        # res = []
        # while len(res) < k:
        #     res.append(arr.pop()[1])
        # return res
        
        # HM/Buckets: O(n), O(n)
        count_map = {}
        for num in nums:
            count_map[num] = count_map.get(num, 0) + 1
        
        freq_buckets = [[] for _ in range(len(nums) + 1)]
        for num, cnt in count_map.items():
            freq_buckets[cnt].append(num)
        
        res = []
        for i in range(len(freq_buckets) - 1, 0, -1):
            for num in freq_buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res




        