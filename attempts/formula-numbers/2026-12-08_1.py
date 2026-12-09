# Formula Numbers（变量公式求值，非 LeetCode 题）
# 日期: 2026-12-08 | 章节: 栈与队列 | 结果: C | 用时: 30min（新题，第 3 版，改通）

class Solution:
    def formulaNumbers(self, formulas: list, target: str) -> int:
        expressions = {}
        values = {}

        for formula in formulas:
            var, express = formula.replace(' ', '').split('=')
            expressions[var]  = express           



        def getval(var):
            ops = []
            nums = []
            precedence = {"+":1, "-":1, "*":2, "/":2}

            def cal():
                op = ops.pop()
                b = nums.pop()
                a = nums.pop()
                if op=='+':
                    val = a + b
                elif op=='-':
                    val = a - b
                elif op=='*':
                    val = a * b
                elif op=='/':
                    val = int(a / b)
                nums.append(val)

            if var in values:
                return  values[var]
            express = expressions[var]
            n = len(express)
            i = 0
            while i < n:
                num = 0
                variable = ''
                if express[i] == '(':
                    ops.append(express[i])
                    i+=1
                elif express[i] == ')':
                    while ops and ops[-1]!='(':
                        cal()
                    i+=1
                    ops.pop()
                elif express[i].isdigit():
                    while i < n and express[i].isdigit():
                        num = num*10 + int(express[i])
                        i+=1
                    nums.append(num)
                elif express[i] in precedence:
                    if express[i] =='-':
                        if i==0 or express[i-1] =='(':
                            nums.append(0)
                    while ops and ops[-1]!='(' and precedence[express[i]] <= precedence[ops[-1]]:
                        cal()
                    ops.append(express[i])
                    i+=1
                else:
                    while i < n and express[i] != "(" and express[i] != ")" and express[i] not in precedence:
                        variable +=  express[i] 
                        i+=1
                    value = getval(variable)
                    nums.append(value)
            while ops:
                cal()
            values[var] = nums[-1]
            return values[var] 
                    


        for var, express in expressions.items():
            val = getval(var)
            if var == target:
                return getval(var)
