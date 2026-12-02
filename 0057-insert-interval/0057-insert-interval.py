class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        n = newInterval
        res = []
        
        for i in range(len(intervals)):

            if n[1] < intervals[i][0]:
                # print(i, 1)
                res.append(n)
                return res + intervals[i:]
            elif n[0] > intervals[i][1]:
                # print(i, 2)
                res.append(intervals[i])
            else:
                # print(i, 3)
                n[0] = min(intervals[i][0], n[0])
                n[1] = max(intervals[i][1], n[1])
        
        res.append(n)
        return res
