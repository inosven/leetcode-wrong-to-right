# LC 227 Basic Calculator II
# https://leetcode.com/problems/basic-calculator-ii/
# 日期: 2026-11-30 | 章节: 栈与队列 | 结果: B | 用时: 15min（复习；栈里存 数/符号，乘除当场算，加减最后汇总）

# 第一版
class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(' ','')
        n = len(s)
        stack = []
        mnd = ['*','/']
        pnm = ['+','-']
        i = 0
        while i < n:
            if s[i].isdigit():
                num = int(s[i])
                while i+1 < n and s[i+1].isdigit():
                    num = num*10 + int(s[i+1])
                    i+=1
                stack.append(num)
                i+=1
            elif s[i] in mnd:
                op = s[i]
                i+=1
                b = s[i]
                while i+1 < n and s[i+1].isdigit():
                    b = b*10 + int(s[i+1])
                    i+=1
                i+=1
                a = stack.pop()
                if op =="*":
                    val = a * b
                    stack.append(val)
                elif op == '/':
                    val = int(a/b)
                    stack.append(val)
            elif s[i] in pnm:
                stack.append(s[i])
                i+=1
                if i == n-1:
                    while stack:
                        b = stack.pop()
                        if not stack:
                            return b
                        op = stack.pop()
                        a = stack.pop()
                        if op =='+':
                            val = a + b
                        elif op =='-':
                            val = a - b
                        stack.append(val)
            return stack[-1]


# 第二版（修了 b 的类型和汇总位置；汇总仍从右往左）
class Solution2:
    def calculate(self, s: str) -> int:
        s = s.replace(' ','')
        n = len(s)
        stack = []
        mnd = ['*','/']
        pnm = ['+','-']
        i = 0
        while i < n:
            if s[i].isdigit():
                num = int(s[i])
                while i+1 < n and s[i+1].isdigit():
                    num = num*10 + int(s[i+1])
                    i+=1
                stack.append(num)
                i+=1
            elif s[i] in mnd:
                op = s[i]
                i+=1
                b = int(s[i])
                while i+1 < n and s[i+1].isdigit():
                    b = b*10 + int(s[i+1])
                    i+=1
                i+=1
                a = stack.pop()
                if op =="*":
                    val = a * b
                    stack.append(val)
                elif op == '/':
                    val = int(a/b)
                    stack.append(val)
            elif s[i] in pnm:
                stack.append(s[i])
                i+=1


        while stack:
            b = stack.pop()
            if not stack:
                return b
            op = stack.pop()
            a  = stack.pop()

            if op =="+":
                stack.append(a+b)
            else:
                stack.append(a-b)
        return stack[-1]
