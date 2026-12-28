class Solution:
    def removeDuplicates(self, s: str) -> str:
        res = []
        res.append(s[0])
        print(res[-1])
        for i in range(1,len(s)):
            if res:
                if s[i] == res[-1]:
                    res.pop()
                else:
                    res.append(s[i])
            else:
                res.append(s[i])

        st = "".join(res)
        return st
            


            

        