# Formula Numbers — 2026-12-26 (B, 20min; limit 25min)
# v1 verbatim below (handed in at ~16 min with "自信免手跑"). First run: KeyError on every input.
# Fixes, in order of first failure:
#   1. expressions[var] keeps the trailing space of "a " -> var.replace(" ", "")
#   2. precedence[express[i]] <= ops[-1]            -> <= precedence[ops[-1]]
#   3. i+=1 then ops.append(ops)                    -> ops.append(express[i]) then i+=1
#   4. ')' branch: a single cal()                   -> while ops[-1] != '(': cal(); then ops.pop()
#      (tried `while i+1 < n and express[i+1]!='('`, then `while i+1 < n and ops[-1]!='('`,
#       then `while and ops[-1]!='('` before the final form)
#   5. inner `var = ''` overwrote the layer's var   -> variable
#      (["a = x + y", "x = y * 2", "y = 3"] gave 12, expected 9)
#   6. def evaluate(formulas, target) inside class Solution without self.
# With all fixes: 3000 random formula sets match a reference evaluator.

class Solution:
    def evaluate(formulas: list[str], target: str) -> int:
        values = {}
        expressions = {}

        for formula in formulas:
            var, express = formula.split('=')
            expressions[var] = express.replace(" ", "")
        

        def get_val(var):

            if var in values:
                return values[var]

            nums = []
            ops = []

            precedence = {'+':1, '-':1, '*':2, '/':2}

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


            i = 0
            express = expressions[var]
            n = len(express)

            while i < n:
                if express[i] == '(':
                    ops.append('(')
                    i+=1
                elif express[i] == ')':
                    cal()
                    i+=1
                elif express[i].isdigit():
                    num = 0
                    while i < n and express[i].isdigit():
                        num = num * 10 + int(express[i])
                        i+=1
                    nums.append(num)
                elif express[i] in precedence:
                    if express[i] == '-':
                        if i == 0 or express[i-1] == '(':
                            nums.append(0)
                    while ops and ops[-1]!= '(' and precedence[express[i]] <= ops[-1]:
                        cal()
                    i+=1
                    ops.append(ops)
                else:
                    var = ''
                    while i < n and express[i] not in precedence and express[i] !='(' and express[i] !=')':
                        var += express[i]
                        i+=1
                    value = get_val(var)
                    nums.append(value)
            while ops:
                cal()

            value = nums[-1]
            values[var] = value
            return value

        return get_val(target)
