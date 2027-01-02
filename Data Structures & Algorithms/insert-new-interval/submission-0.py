class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []

        for i in range(len(intervals)):
            start, end = intervals[i]
            newStart, newEnd = newInterval

            # case 1: current interval is before new
            if end < newStart:
                result.append(intervals[i])
            # case 2: new interval is before current 
            elif start > newEnd:
                result.append(newInterval)
                return result + intervals[i:]
            # case 3: there is overlap
            else:
                newInterval = [
                    min(start, newStart),
                    max(end, newEnd)
                ]

        result.append(newInterval)  # appending incase we dont encounter an interval after newInterval
        return result
