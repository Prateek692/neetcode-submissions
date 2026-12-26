class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append([val])
        if len(self.stack) == 1 or val < self.stack[-2][1]:
            self.stack[-1].append(val)
        else:
            self.stack[-1].append(self.stack[-2][1])

    def pop(self) -> None:
        self.stack = self.stack[:-1]

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
        
