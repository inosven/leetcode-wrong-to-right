# LC 772 Basic Calculator III（227/772 共用）
# https://leetcode.com/problems/basic-calculator-iii/
# 日期: 2026-12-08 | 章节: 栈与队列 | 结果: A | 用时: 0（时间记在 227）

class Solution:
    def calculate(self, s: str) -> int:
        precedence = {"+":1,"-":1,"*":2,"/":2}
        nums=[]
        ops=[]

        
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

        i = 0 
        s = s.replace(' ','')
        n = len(s)
        while i < n:
            if s[i] == '(':
                ops.append(s[i])
                i+=1
            elif s[i] ==')':
                while ops and ops[-1] != '(':
                    cal()
                ops.pop()
                i+=1
            elif s[i].isdigit():
                num = int(s[i])
                while i+1 < n and s[i+1].isdigit():
                    num = num*10 + int(s[i+1])
                    i+=1
                nums.append(num)
                i+=1
            else:
                if s[i] == '-':
                    if i==0 or s[i-1] == '(':
                        nums.append(0)
                while ops and ops[-1]!='(' and precedence[s[i]] <= precedence[ops[-1]]:
                    cal()
                
                ops.append(s[i])
                i+=1
        
        while ops:
            cal()

        return nums[-1]
