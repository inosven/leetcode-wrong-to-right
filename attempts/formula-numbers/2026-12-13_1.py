# Formula Numbers（变量公式求值，非 LeetCode 题）
# 日期: 2026-12-13 | 章节: 栈与队列 | 结果: B | 用时: 25min（三刷）
# 第 1 版（交出时）原样保留（含 bug）；之前已自己补了 nums.append(num)。
# bug：少 self；ops/nums 用 {}（dict 没有 append）；运算符分支漏 i+=1；变量分支漏 i+=1 且条件 `or` 应 `and`。

class Solution:

    def formulaNumbers(formulas,target):

        expressions = {}
        values = {}

        precedence = {'+':1,'-':1,'*':2,'/':2}

        for f in formulas:
            var, expression = f.split('=')
            var= var.replace(' ','')
            expression= expression.replace(' ','')
            expressions[var] = expression

        def getval(var):
            if var in values:
                return values[var]
            ops = {}
            nums = {}

            def cal():
                op = ops.pop()
                b = nums.pop()
                a = nums.pop()
                if op =='-':
                    val = a-b
                elif op =='+':
                    val = a+b
                elif op =='*':
                    val = a*b
                elif op =='/':
                    val = int(a/b)
                nums.append(val)
                return

            i = 0
            express = expressions[var]
            n = len(express)

            while i < n:
                if express[i] == "(":
                    ops.append(express[i])
                    i+=1
                elif express[i] == ")":
                    while ops and ops[-1] != "(":
                        cal()
                    i+=1
                    ops.pop()
                elif express[i].isdigit():
                    num = 0
                    while i < n and express[i].isdigit():
                        num = num * 10 + int(express[i])
                        i+=1
                    nums.append(num)
                elif express[i] in precedence:
                    if express[i] =='-':
                        if i ==0 or (i>0 and express[i-1] == "("):
                            nums.append(0)
                    while ops and ops[-1]!='(' and precedence[express[i]] <= precedence[ops[-1]]:
                        cal()
                    ops.append(express[i])
                else:
                    variable = ''
                    while i < n and express[i] not in precedence and express[i]!='(' or express[i]!=')':
                        variable += express[i]
                    value = getval(variable)
                    values[variable] = value
                    nums.append(value)
            while ops:
                cal()
            return nums[-1]

        return getval(target)
