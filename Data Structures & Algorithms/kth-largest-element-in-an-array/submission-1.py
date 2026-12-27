class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # kth largest => minHeap with size = k
        minHeap = []
        for num in nums:
            heapq.heappush(minHeap, num)
        
        while len(minHeap) > k:
            heapq.heappop(minHeap)
        
        return minHeap[0]