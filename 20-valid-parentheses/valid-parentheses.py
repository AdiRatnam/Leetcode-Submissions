class Solution:
    def isValid(self, s: str) -> bool:
        check = []
        for i in s:
            if i in ["[", "{", "("]:
                check.append(i)
            else:
                if check and (
                    ( i == ']' and check[-1] == "[") or 
                    ( i == ')' and check[-1] == '(') or 
                    ( i == '}' and check[-1] == "{")
                    ):
                    check.pop()
                else:
                    return False
        if not check:
            return True
        else:
            return False