def formulaNumbers(self,equations):
        values = {}
        experssions = {}
        for equation in equations:
            equation = equation.replace(' ','')
            var, expression = equation.split('=')
            experssions[var] = expression
        
        def getval(var):

            if var in values:
                return values[var]
            
            i = 0
            expression = experssions[var]
            n = len(expression)
            nums = []
            ops = []

            def cal():
                b = nums.pop()
                a = nums.pop()
                op = ops.pop()
                if op == '+':
                    val = a + b
                elif op == '-':
                    val = a - b
                elif op == '*':
                    val = a * b
                elif op == '/':
                    val = int(a / b)
                nums.append(val)

            precedence = {'+':1, '-':1, '*':2, '/':2}

            while i < n:
                if expression[i] == "(":
                    ops.append(expression[i])
                    i+=1
                elif expression[i] == ")":
                    while ops and ops[-1]!="(":
                        cal()
                    ops.pop()
                    i+=1
                elif expression[i].isdigit():
                    num = 0
                    while i < n and expression[i].isdigit():
                        num = num * 10 + int(expression[i])
                        i+=1
                    nums.append(num)
                elif expression[i] in precedence:
                    if expression[i] == '-':
                        if i ==0 or expression[i-1] == "(":
                            nums.append(0)
                    while ops and ops[-1]!="(" and precedence[expression[i]] <= precedence[ops[-1]]:
                        cal()
                    ops.append(expression[i])
                    i+=1
                else:
                    variable = ''
                    while i < n and expression[i] not in precedence and expression[i] != "(" and expression[i] != ")":
                        variable += expression[i]
                        i+=1
                    value = getval(variable)
                    nums.append(value)
            
            while ops:
                cal()
            values[var] = nums[-1]
            return nums[-1]
