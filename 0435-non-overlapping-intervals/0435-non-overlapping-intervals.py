class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        
        intervals.sort(key = lambda x : x[1])

        i = 0
        res = 0

        for j in range(1, len(intervals)):

            if intervals[j][0] < intervals[i][1]:
                res += 1
            else:
                i = j
        
        return res