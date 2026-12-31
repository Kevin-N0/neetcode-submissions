class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Hash Map, Bucket Sort, Frequencies bound by n, O(n), O(n)

        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        freq_buckets = [[] for _ in range(len(nums) + 1)]

        for num, cnt in counts.items():
            freq_buckets[cnt].append(num)

        
        res = []
        for i in range(len(freq_buckets) - 1, 0, -1):
            for num in freq_buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        

        