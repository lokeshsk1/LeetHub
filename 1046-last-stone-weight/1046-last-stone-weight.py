class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        

        pq = [-i for i in stones]
        heapq.heapify(pq)

        while len(pq) > 1:

            # print(pq)

            one = - heapq.heappop(pq)
            two = - heapq.heappop(pq)

            if one != two:
                heapq.heappush(pq, - (one - two))

        return 0 if not pq else heapq.heappop(pq) * -1
