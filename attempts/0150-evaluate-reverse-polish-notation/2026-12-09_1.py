# LC 150 Evaluate Reverse Polish Notation
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# 日期: 2026-12-09 | 章节: 栈与队列 | 结果: B | 用时: 10min（三刷，两版）
# 第 1 版原样保留（含 bug）：按字符拼数字，把相邻 token 拼成一个数；guard 吞掉错误；负数死循环；if 应 elif。
# 第 2 版循环改为：isdigit → push，else → cal，仍把 "-2" 当运算符；应判断 `in ops`。

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        ops = ['+','-','*','/']
        nums = []
        n = len(tokens)
        i=0

        def cal(op):
            b = nums.pop()
            a = nums.pop()
            if op =='+':
                val = a + b
            elif op =='-':
                val = a - b
            elif op =='*':
                val = a * b
            elif op =='/':
                val = int(a / b)
            nums.append(val)

        while i < n:
            if tokens[i].isdigit():
                num = 0
                while i<n and tokens[i].isdigit():
                    num =num*10+int(tokens[i])
                    i+=1
                nums.append(num)
            if tokens[i] in ops:
                if len(nums)>=2:
                    cal(tokens[i])
                i+=1
        return nums[-1]
