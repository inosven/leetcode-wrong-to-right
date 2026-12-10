# Formula Numbers（变量公式求值，非 LeetCode 题）
# 日期: 2026-12-09 | 章节: 栈与队列 | 结果: B | 用时: 20min（二刷）
# 第 1 版 bug：读完数字后多一个 i+=1（跳过下一个字符，"3+4" 得 4）；values 只查不存（记忆化失效）。下面是改后提交版，对拍 2598 组通过。

class Solution:
    def formular(self, formulas: list, target) -> int:

        expressions = {}
        values = {}

        for formula in formulas:
            var, express = formula.split('=')

            var = var.replace(' ','')
            express = express.replace(' ','')
            expressions[var] = express

        def getvalue(var):
            if var in values:
                return values[var]

            ops = []
            nums = []
            def cal():
                b = nums.pop()
                a = nums.pop()
                op = ops.pop()
                if op =='+':
                    val = a + b
                elif op =='-':
                    val = a - b
                elif op =='*':
                    val = a * b
                elif op =='/':
                    val = int(a / b)
                nums.append(val)

            precedence = {'+':1, '-':1, '*':2, '/':2}
            express  = expressions[var]
            n = len(express)
            i = 0
            while i < n:
                if express[i].isdigit():
                    num = 0
                    while i<n and express[i].isdigit():
                        num = num*10 + int(express[i])
                        i+=1
                    nums.append(num)

                elif express[i] == '(':
                    ops.append(express[i])
                    i+=1
                elif express[i] == ')':
                    while ops and ops[-1]!='(':
                        cal()
                    i+=1
                    ops.pop()
                elif express[i].isalpha():
                    variable = ''
                    while i<n and express[i] not in precedence and express[i]!= '(' and express[i]!= ')':
                        variable += express[i]
                        i+=1
                    value = getvalue(variable)
                    nums.append(value)
                elif express[i] in precedence:
                    if express[i] =='-':
                        if i==0 or (i-1>=0 and express[i-1] =='('):
                            nums.append(0)
                    while ops and ops[-1]!='(' and precedence[express[i]] <= precedence[ops[-1]]:
                        cal()
                    ops.append(express[i])
                    i+=1

            while ops:
                cal()
            values[var] = nums[-1]
            return nums[-1]

        return getvalue(target)
