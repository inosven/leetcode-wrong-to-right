# 第一版（运算符分支漏 i+=1；getnum(var) 返回值丢弃；values 只查不存；多一个括号）
    def formulaNumbers(self, inputs,target):
        expressions = defaultdict(str)
        values = defaultdict(int)
        for eq in inputs:
            var, expression = eq.split('=')
            expression = expression.replace(' ','')
            var = var.replace(' ','')
            if expression.isdigit():
                values[var] = int(expression)
            else:
                expressions[var] = expression
        
        def getnum(var):
            if var in values:
                return values[var]
            expression = expressions[var]
            i = 0 
            n = len(expression)

            ops = []
            nums =[]
            precedence = {'+':1, '-':1, '*':2, '/':2}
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

            while i < n:
                if expression[i] == '(':
                    ops.append(expression[i])
                    i+=1
                elif expression[i] == ')':
                    while ops and ops[-1]!='(':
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
                        if i == 0 or expression[i-1]=='('):
                            nums.append(0)
                    while ops and ops[-1]!='(' and precedence[expression[i]] <= precedence[ops[-1]]:
                        cal()
                    ops.append(expression[i])
                else:
                    var = ''
                    while i < n and expression[i]!= '(' and expression[i]!= ')' and expression[i] not in precedence:
                        var += expression[i]
                        i+=1
                    getnum(var)
            
            while ops:
                cal()
            return nums[-1]

        return getnum(target)

# 第二版改动：运算符分支补 i+=1；子变量改名 name，nums.append(getnum(name))；
#            末尾加 values[name] = nums[-1]（应为 values[var]）；多余的 ')' 仍在
