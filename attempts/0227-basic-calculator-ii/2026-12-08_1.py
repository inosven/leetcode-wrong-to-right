# LC 227 Basic Calculator II
# https://leetcode.com/problems/basic-calculator-ii/
# 日期: 2026-12-08 | 章节: 栈与队列 | 结果: B | 用时: 10min（复习，单栈）

class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        s = s.replace(' ','')
        n = len(s)
        i =0
        while i < n:
            if s[i].isdigit():
                num = 0
                while i <n and  s[i].isdigit():
                    num = num*10 + int(s[i])
                    i+=1
                stack.append(num)
            elif s[i] == '+' or s[i] == '-':
                stack.append(s[i])
                i+=1
            else:
                stack.append(s[i])
                i+=1
                b = int(s[i])
                op = stack.pop()
                a = stack.pop()
                if op == '*':
                    stack.append(a*b)
                elif op == '/':
                    stack.append(int(a/b))
                i+=1
        
        ans = stack[0]
        j = 1
        
        while j < len(stack):
            op = stack[j]
            j+=1
            if j >= len(stack):
                return ans
            b = int(stack[j])
            if op =="+":
                ans+=b
            elif op =='-':
                ans-=b
            j+=1
        return ans
