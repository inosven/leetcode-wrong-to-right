class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        
        heap = []
        for num, c in counts.items():
            heapq.heappush(heap,(-c,num))

        ans = []
        i = 0
        while i < k:
            _, num = heapq.heappop(heap)
            ans.append(num)
            i+=1
        
        return ans
