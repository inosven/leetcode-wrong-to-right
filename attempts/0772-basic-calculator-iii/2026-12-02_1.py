# LC 772 Basic Calculator III (Premium)
# https://leetcode.com/problems/basic-calculator-iii/
# 日期: 2026-12-02 | 章节: 栈与队列 | 结果: B | 用时: 0（与 227 共用一份代码，时间记在 227）

class Solution:
    def calculate(self, s: str) -> int:
        precedence = {"+":1,"-":1,"*":2,"/":2}

        ops = []
        nums = []

        s = s.replace(' ','')

        def cal():
            b = nums.pop()
            a = nums.pop()
            op = ops.pop()
            if op =="+":
                val = a + b
            elif op =="-":
                val = a - b
            elif op =="*":
                val = a * b
            elif op =="/":
                val = int(a / b)
            nums.append(val)

        n = len(s)

        i = 0
        while i < 0:
            if s[i] == '(':
                ops.append(s[i])
                i+=1
            elif s[i] == ')':
                while ops[-1]!='(':
                    cal()
                ops.pop()
                i+=1
            elif s[i].isdigit():
                num = int(s[i])
                while i+1<n and s[i+1].isdigit():
                    num = num*10 + int(s[i+1])
                    i+=1
                nums.append(num)
                i+=1
            else:
                if s[i] == '-':
                    if i == 0 or (i-1 >= 0 and s[i-1] =='('):
                        nums.append(0)
                while ops and ops[-1]!='(' and  precedence[s[i]] <= precedence[ops[-1]]:
                    cal()
                i+=1
        
        while ops:
            cal()
        
        return nums[-1]
