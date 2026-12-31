import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = {}
        for n in nums:
            if n in seen:
                seen[n]+=1
            else:
                seen[n] = 1
        heap = []

        for s in seen:
            heapq.heappush(heap,(seen[s],s))
            if len(heap) > k:
                heapq.heappop(heap)

        return [s for f,s in heap]
