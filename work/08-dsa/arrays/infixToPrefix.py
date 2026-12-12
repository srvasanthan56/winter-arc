infix = "A*B+C*D"

operator_st = []
precendence_chart = {
    '+':1,
    '-':1,
    '*':2,
    '/':2
    }
result = ''
for char in infix[::-1]:
    if char not in precendence_chart:
        result = char + result

    else:
        if char in precendence_chart:
            if operator_st and precendence_chart[operator_st[-1]] > precendence_chart[char]:
                result = operator_st.pop() + result
            operator_st.append(char)
while operator_st:
    result = operator_st.pop() + result

print(result)
# AB*CD

# +*

# +*AB*CD
