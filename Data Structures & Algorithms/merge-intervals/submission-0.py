class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:        
        intervals.sort()    # intervals is unsorted
        
        result = [intervals[0]] 

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            lastEnd = result[-1][1]

            if start <= lastEnd: 
                result[-1][1] = max(end, lastEnd)
            else:
                result.append([start, end])

        return result