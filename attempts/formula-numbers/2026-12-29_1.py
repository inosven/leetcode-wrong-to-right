def formulaNumbers(self, target, formulas):
        values = {}
        expressions = {}

        for formular in formulas:
            formular = formular.replace(" ","")
            var, expression = formular.split("=")
            expressions[var] = expression
        
        def get_val(var):
            if var in values:
                return values[var]
            express = expressions[var]
            n = len(express)

            ops = []
            nums = []

            precedence = {"+":1, "-":1, "*":2, "/":2}

            def cal():
                b = nums.pop()
                a = nums.pop()
                op = nums.pop()
                if op == "+":
                    val = a + b   
                elif op == "-":
                    val = a - b   
                elif op == "*":
                    val = a * b   
                elif op == "/":
                    val = int(a / b)
                nums.append(val)   
                return


            i = 0
            while i < n:
                if express[i] == "(":
                    ops.append(express[i])
                    i += 1
                elif  express[i] == ")":
                    while ops and ops[-1]!='(':
                        cal()
                    ops.pop()
                    i += 1
                elif express[i].isdigit():
                    num = 0
                    while i < n and express[i].isdigit():
                        num = num * 10 + int(express[i])
                        i += 1
                    nums.append(num)
                elif express[i] in precedence:
                    if express[i] == "-":
                        if i == 0 or express[i-1] == "(":
                            nums.append(0)
                    while ops and ops[-1]!='(' and precedence[express[i]] <= precedence[ops[-1]]:
                        cal()
                    
                    ops.append(express[i])
                    i += 1
                else:
                    variable = ""
                    while i < n and express[i] not in precedence and express[i]!="(" and express[i]!=")":
                        variable += express[i]
                        i+=1
                    value = get_val(variable)
                    nums.append(value)
            
            while ops:
                cal()

            val = nums[-1]
            values[var] = val
            return nums[-1]

        return get_val(target)
