class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Hash Map, Bucket Sort
        count_map = {}
        for num in nums:
            count_map[num] = count_map.get(num, 0) + 1
        
        freq_bucket = [[] for _ in range(len(nums) + 1)]
        for num, cnt in count_map.items():
            freq_bucket[cnt].append(num)
        
        res = []
        for num in range(len(freq_bucket) - 1, 0, -1):
            for n in freq_bucket[num]:
                res.append(n)
                if len(res) == k:
                    return res

            



        