class Solution:
    def calculate(self, s: str) -> int:
        nums = []
        ops = []
        s = s.replace(" ","")
        n = len(s)
        precedence = {"+":1, "-":1, "*":2, "/":2}

        def cal():
            b = nums.pop()
            a = nums.pop()
            op = ops.pop()

            if op == "+":
                val = a + b
            elif op == "-":
                val = a - b
            elif op == "*":
                val = a * b                    
            elif op == "/":
                val = int(a / b)        
            nums.append(val)
        
        i = 0 
        while i < n:
            if s[i] =="(":
                ops.append(s[i])
                i+=1
            elif s[i] == ")":
                while ops and ops[-1]!="(":
                    cal()
                ops.pop()
                i+=1
            elif s[i].isdigit():
                num = 0
                while i < n and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i+=1
                nums.append(num)
            elif s[i] in precedence:
                if s[i] == "-":
                    if i == 0 or s[i-1] == "(":
                        nums.append(0)
                while ops and ops[-1]!="(" and precedence[s[i]] <= precedence[ops[-1]]:
                    cal()
                ops.append(s[i])
        while ops:
            cal()

        return nums[-1]
