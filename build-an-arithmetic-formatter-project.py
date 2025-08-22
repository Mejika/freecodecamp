** start of main.py **

def add_space(amount =1):
 
    return " " * amount

def add_num(num, width):
    return add_space(width - len(num)) + num + add_space(4)


def arithmetic_arranger(problems, show_answers=False):
    if len(problems) > 5:
        return 'Error: Too many problems.'
    result = ""
    first_line = ""
    second_line = ""
    dash_line = ""
    last_line = ""


    for problem in problems:
        operation = problem.split()
        if not(operation[0].isnumeric() and operation[2].isnumeric()):
            return 'Error: Numbers must only contain digits.'
        if operation[1] not in "+-":
            return "Error: Operator must be '+' or '-'."
        if len(operation[0]) >  4 or len(operation[2]) > 4:
            return 'Error: Numbers cannot be more than four digits.'
        
        znak = operation.pop(1)
        width = len(max(operation, key=int)) + 2
        first_line += add_num(operation[0], width)
        second_line += znak
        second_line += add_num(operation[1], width-1)
        dash_line += '-' * width + add_space(4)
        
        
        
        
        if show_answers:
            a, b = int(operation[0]), int(operation[1])
            if znak == '+':
                last_line += add_num(str(a + b), width)
            else:
                last_line += add_num(str(a - b),width)
        
    
    result += first_line.rstrip() +"\n"+ second_line.rstrip() +"\n"+dash_line.rstrip()
    if last_line:
        result += '\n' + last_line.rstrip()




    return result
test = arithmetic_arranger(["3 + 855", "988 + 40"], True)
print(test)
print(repr(test))
print('    3      988\n+ 855    +  40\n-----    -----\n  858     1028' == test)


** end of main.py **

