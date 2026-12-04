import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = Counter(nums)

        heap = []
        for key, v in count.items():

            if len(heap) < k:
                heapq.heappush(heap, (v, key))
            else:
                heapq.heappushpop(heap, (v, key))
        
        return [key for v, key in heap]

            