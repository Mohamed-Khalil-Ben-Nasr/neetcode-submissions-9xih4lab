class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = defaultdict(int)
        for task in tasks:
            freq[task] += 1
        
        minHeap = []
        for f in freq.values():
            heapq.heappush(minHeap, -f)

        queue = deque([])
        curTime = 0
        while minHeap or queue:
            while queue and queue[0][0] <= curTime:
                readyAt, f = queue.popleft()
                heapq.heappush(minHeap, f)

            if minHeap:
                f = heapq.heappop(minHeap)
                f += 1
                if f < 0:
                    queue.append([curTime + n + 1, f])
            
            curTime += 1
        
        return curTime