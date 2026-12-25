class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        if not intervals:
            return [newInterval]
        arr = []
        n = len(intervals)
        insert = False
        for i in range(n):
            start = intervals[i][0]
            if (insert == False and start>newInterval[0]):
                arr.append(newInterval)
                insert = True
            arr.append(intervals[i])
        if insert == False:
            arr.append(newInterval)

        #new interval is inserted now we write the code of merge interval
        s1 = arr[0][0]
        e1 = arr[0][1]
        res = []
        for i in range(1,len(arr)):
            s2 = arr[i][0]
            e2 = arr[i][1]
            if e1>=s2:
                s1 = s1
                e1 = max(e1,e2)
            else:
                res.append([s1,e1])
                s1 = s2
                e1 = e2
        res.append([s1,e1])
        return res


