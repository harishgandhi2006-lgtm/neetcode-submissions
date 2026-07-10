class Solution:
    def add(self,x, y): return x + y
    def subtract(self,x, y): return x - y
    def multiply(self,x, y): return x * y
    def divide(self,x, y): return int(x / y)
    def evalRPN(self, tokens: List[str]) -> int:
    

        calc_operations = {
        "+": self.add,
        "-": self.subtract,
        "*": self.multiply,
        "/": self.divide
        }
        stack = []
        for i in range(len(tokens)):
            if tokens[i] in calc_operations:
                y = stack.pop()
                x = stack.pop()
                stack.append(calc_operations[tokens[i]](x,y))
            else:
                stack.append(int(tokens[i]))
        return int(stack[-1])
            


