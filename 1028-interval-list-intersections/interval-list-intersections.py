class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        a = firstList
        b = secondList

        n = len(a)
        m = len(b)

        i = 0
        j = 0
        res = []

        while i < n and j < m:
            start1 = a[i][0]
            end1 = a[i][1]

            start2 = b[j][0]
            end2 = b[j][1]

            if start1 <= start2:
                if end1 >= start2:
                    s = max(start1, start2)
                    e = min(end1, end2)
                    res.append([s, e])

            else:
                if end2 >= start1:
                    s = max(start1, start2)
                    e = min(end1, end2)
                    res.append([s, e])

            if end1 <= end2:
                i += 1
            else:
                j += 1

        return res