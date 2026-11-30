# LC 772 Basic Calculator III (Premium)
# https://leetcode.com/problems/basic-calculator-iii/
# 日期: 2026-11-30 | 章节: 栈与队列 | 结果: B | 用时: 15min（227/772 共用一份代码）

class Solution:
    def calculate(self, s: str) -> int:
        precedence = {"+":1,"-":1,"*":2,"/":2}

        ops = []
        nums = []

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

        s = s.replace(" ", "")
        n = len(s)
        i = 0
        
        while i < n:
            if s[i] == '(':
                ops.append(s[i])
                i+=1
            elif s[i] == ')':
                while ops and ops[-1]!= '(':
                    cal()
                i+=1
            elif s[i].isdigit():
                num = int(s[i])
                while i+1 < n and s[i+1].isdigit():
                    num = num*10 + int(s[i+1])
                    i+=1
                i+=1
                nums.append(num)
            else:
                if s[i] == '-':
                    if i==0 or (i-1>=0 and i-1=='('):
                        nums.append(0)
                    while ops and precedence[s[i]] <= precedence[ops[-1]] and ops[-1]!='(':
                        cal()
                i+=1
        while ops:
            cal()

        return nums[-1]
