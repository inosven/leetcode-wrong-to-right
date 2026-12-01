# LC 227 Basic Calculator II
# https://leetcode.com/problems/basic-calculator-ii/
# 符号栈：栈里存 数, 符号, 数, ...；乘除读完右操作数当场与栈顶算；扫完后从左往右做加减。O(n) / O(n)
# 注意：减法不满足结合律，汇总必须从左往右，不能用 pop 从右往左。

class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(' ', '')
        n = len(s)
        stack = []
        i = 0
        while i < n:
            if s[i].isdigit():
                num = int(s[i])
                while i + 1 < n and s[i + 1].isdigit():
                    num = num * 10 + int(s[i + 1])
                    i += 1
                stack.append(num)
                i += 1
            elif s[i] in '*/':
                op = s[i]
                i += 1
                b = int(s[i])
                while i + 1 < n and s[i + 1].isdigit():
                    b = b * 10 + int(s[i + 1])
                    i += 1
                i += 1
                a = stack.pop()
                if op == '*':
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            else:
                stack.append(s[i])
                i += 1

        res = stack[0]
        j = 1
        while j < len(stack):
            op = stack[j]
            num = stack[j + 1]
            if op == '+':
                res = res + num
            else:
                res = res - num
            j += 2
        return res
