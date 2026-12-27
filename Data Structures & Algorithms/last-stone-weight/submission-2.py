class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []
        for stone in stones:
            heapq.heappush(maxHeap, -stone)
        
        while len(maxHeap) > 1:
            y = -1 * heapq.heappop(maxHeap)
            x = -1 * heapq.heappop(maxHeap)
            if y > x:
                heapq.heappush(maxHeap, -(y-x))
        
        if not maxHeap:
            return 0
        else:
            return -maxHeap[0]

