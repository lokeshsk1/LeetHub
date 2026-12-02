class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        

        intervals.sort(key = lambda x : x[0])

        i = 0
        j = 1

        while j < len(intervals):

            if intervals[j][0] <= intervals[i][1]:
                intervals[i][1] = max(intervals[i][1], intervals[j][1])
                j += 1
            else:
                i += 1
                intervals[i] = intervals[j]
        
        return intervals[:i+1]