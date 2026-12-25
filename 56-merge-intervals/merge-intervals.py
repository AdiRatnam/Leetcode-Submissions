class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        s1 = intervals[0][0]
        e1 = intervals[0][1]
        res = []
        for i in range(1,len(intervals)):
            s2 = intervals[i][0]
            e2 = intervals[i][1]

            if e1>=s2:     #merge
                s1 = s1
                e1 = max(e1,e2)
                
            else:
                res.append([s1,e1])
                s1 = s2
                e1 = e2

        res.append([s1,e1]) # after completion append last interval that we got in above 2 lines which is untreated
        return res

            
            