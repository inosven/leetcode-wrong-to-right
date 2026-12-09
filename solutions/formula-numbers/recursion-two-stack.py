# Formula Numbers（变量公式求值，非 LeetCode 题）
# 先把公式全存进 dict，再从 target 递归 + 记忆化；每层用自己的双栈算表达式（同 LC 772）
# computing 记正在算的变量，再碰到就是循环引用。n = 总字符数，O(n) / O(n)

class Solution:
    def formulaNumbers(self, formulas: list, target: str) -> int:
        expressions = {}
        values = {}
        computing = set()

        for formula in formulas:
            var, express = formula.replace(' ', '').split('=')
            expressions[var]  = express           



        def getval(var):
            if var in values:
                return values[var]
            if var not in expressions:
                raise ValueError("undefined: " + var)
            if var in computing:
                raise ValueError("cycle")
            computing.add(var)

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
            computing.remove(var)
            return values[var]

        return getval(target)
