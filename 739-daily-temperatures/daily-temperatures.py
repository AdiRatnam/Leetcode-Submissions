class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temp = temperatures
        res = [0]*len(temp)
        s = [len(temp) - 1]
        for i in range(len(temp)-2, -1, -1):
            while(len(s)!=0 and temp[s[-1]] <= temp[i]):
                s.pop()
            if len(s)!= 0:
                res[i] = s[-1] - i
            s.append(i)
        return res

        