class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        if intervals == []:
            intervals.append(newInterval)
            return intervals

        inserted = False
        pending = False
        
        for i in range(len(intervals)):

            if newInterval[0] >= intervals[i][0] and newInterval[1] <= intervals[i][1]:
                return intervals

            if newInterval[0] > intervals[i][0] and newInterval[0] <= intervals[i][1]:
                intervals[i][1] = newInterval[1]
                inserted = True
                if i < len(intervals)-1:
                    if intervals[i+1][0] <= intervals[i][1]:
                        pending = True
                break

        if inserted == False:
            for i in range(len(intervals)-1):
                if newInterval[0] > intervals[i][0] and newInterval[0] <= intervals[i+1][0]:
                    intervals.insert(i+1,newInterval)
                    inserted = True
                    pending = True

        if inserted == False:
            if newInterval[0] <= intervals[0][0]:
                if newInterval[1] > intervals[i][1]:
                    pending = True
                    inserted = True
                    intervals[0][0] = newInterval[0]
                    intervals[0][1] = newInterval[1]
                else:
                    intervals.insert(0,newInterval)
                    pending = True
                    inserted = True

            else:
                intervals.append(newInterval)

        if pending == True:
            i = 0
            while i < len(intervals)-1:           
                if intervals[i+1][0] <= intervals[i][1]:
                    temp = intervals.pop(i+1)
                    if temp[1] > intervals[i][1]:
                        intervals[i][1] = temp[1]
                else:
                    i += 1

        return intervals

            