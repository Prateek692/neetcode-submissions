class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for i in operations:  
            if i =="+":
                a = score[-1]
                b = score[-2]
                score.append(a+b)
                
            elif i =="D":
                a = score[-1]
                score.append(a*2)
            elif i =="C":
                score.pop()
            else:
                score.append(int(i))  
            
        
        res = 0
        for i in score:
            res += i
        
        return res
            
        
        