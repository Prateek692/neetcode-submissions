class Solution:
    def isValid(self, s: str) -> bool:
        t = ""
        for i in s:
            if i in ['(','{','[']:
                t += i
            elif i == ')' and t !="":
                if t[-1] == '(':
                    t = t[:-1]
                else:
                    return False
            elif i == '}' and t !="":
                if t[-1] == '{':
                    t = t[:-1]
                else:
                    return False
            elif i == ']' and t !="":
                if t[-1] == '[':
                    t = t[:-1]
                else:
                    return False
            else:
                return False
            
        return t == ""
            
            




        