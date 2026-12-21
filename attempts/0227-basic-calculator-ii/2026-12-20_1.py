class Solution:
    def calculate(self, s: str) -> int:
        precedence = {'+':1, '-':1, '*':2, '/':2}

        ops = []
        nums = []

        s= s.replace(' ', '')
        n = len(s)

        def cal():
            b = nums.pop()
            a = nums.pop()
            op = ops.pop()
            if op == '+':
                val = a + b
            elif op == '-':
                val = a - b
            elif op == '*':
                val = a * b
            elif op == '/':
                val = int(a / b)
            nums.append(val)

        i = 0

        while i < n:
            if s[i].isdigit():
                num = 0
                while i < n and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i+=1
                nums.append(num)
            else:
                while ops and precedence[s[i]] <= precedence[ops[-1]]:
                    cal()
                ops.append(s[i])
                i+=1
        while ops:
            cal()

        return nums[-1]
