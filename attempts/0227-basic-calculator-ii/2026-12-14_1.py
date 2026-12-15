class Solution:
    def calculate(self, s: str) -> int:
        precedence = {'+':1, '-':1, '*':2, '/':2}
        
        def cal():
            op = ops.pop()
            b = nums.pop()
            a = nums.pop()

            if op == '+':
                val = a + b
            elif op == '-':
                val = a - b
            elif op == '*':
                val = a * b
            elif op == '/':
                val = int(a / b)
            nums.append(val)

        s = s.replace(' ','')

        n = len(s)
        i = 0

        ops = []
        nums = []
        while i < n:
            if s[i] == '(':
                ops.append(s[i])
                i+=1
            elif s[i] == ')':
                while ops and ops[-1]!='(':
                    cal()
                i+=1
                ops.pop()
            elif s[i].isdigit():
                num = 0
                while i < n and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i+=1
                nums.append(num)
            elif s[i] in precedence:
                if s[i] == '-':
                    if i == 0 or (i > 0 and s[i-1] == '('):
                        nums.append(0)

                while ops and ops[-1]!= '(' and precedence[s[i]] <= precedence[ops[-1]]:
                    cal()
                ops.append(s[i])
                i+=1
        
        while ops:
            cal()

        return nums[-1]
