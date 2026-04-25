operator=input("Enter an operator (+ - * /)")
n1=float(input("Enter the first number: "))
n2=float(input("enter the second number: "))

if operator=='+':
    result=n1+n2
    print(result)
elif operator=='-':
    result=n1-n2
    print(result)
elif operator=='*':
    result=n1*n2
    print(result)
elif operator=='/':
    result=n1/n2
    print(result)
else:
    print(f"{operator} is not valid.")