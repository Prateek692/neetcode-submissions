class Solution:
    def evaluate(self,a:str,b:str,c:str) -> int:
        if c == "*":
            return int(a) * int (b)
        elif c == "/":
            return int(a) / int(b)
        elif c == "-":
            return int(a) - int(b)
        else:
            return int(a) + int(b)
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        for i in range(len(tokens)):
            if tokens[i] in ["+","-","/","*"]:
                ans = self.evaluate(res[-2],res[-1],tokens[i])
                res = res[:-2]
                res.append(ans)
            else:
                res.append(tokens[i])
        return int(res[0])

        