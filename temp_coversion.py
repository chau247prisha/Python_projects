unit = input("Is this temperature in celcius or farenheit (C/F): ")
temp=float(input("Enter the temperature: "))

if unit=='C' or unit=='c':
    temp=round((9*temp)/5 + 32, 2)
    print(f"The temperature in Farenheit is {temp}")
elif unit=='F' or unit=='f':
    temp=round((temp-32)*5/9, 2)
    print(f"The temperature in Celcius is {temp}")
else:
    print(f"{unit} is an invalid unit of measurement.")