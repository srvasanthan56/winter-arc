infix = "A+B+C+D"

operator_st = []
precendence_chart = {
    '+':1,
    '-':1,
    '*':2,
    '/':2
    }
result = ''
for char in infix:
    if char not in precendence_chart:
        result = result+char
    elif char in precendence_chart:
        if len(operator_st) == 0:
            operator_st.append(char)
        else:
            while operator_st and precendence_chart[operator_st[-1]] >= precendence_chart[char]:
                result += operator_st.pop()
            operator_st.append(char)

while operator_st:
    result += operator_st.pop()

print(result)

                
# How I thought of this algo was , I was simulating and just trying ot find how the precendence takes over and hwo to take look of it and see, first I made a dry run and just had a clear distincyion between postfix and prefix is 

# so postfix is where we give priority to operands than operators and we evaluat a postfix expresion by moving left to right 

# in prefix we give priority to expressions first thats why we write it first and then we have to move from right to left so to understand it fully 
