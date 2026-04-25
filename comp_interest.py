principle = 0
rate = 0
time = 0

while True:
    principle=int(input("Enter the principle amount: "))
    if principle<0:
        print("principal can't be less than zero.")
    else:
        break

while True:
    rate=int(input("Enter the rate: "))
    if rate<0:
        print("rate can't be less than zero.")
    else:
        break

while True:
    time=int(input("Enter the time: "))
    if time<0:
        print("time can't be less than zero.")
    else:
        break

total=principle*pow(1+rate/100, time)
print(f"Balance after {time} years/s: ${total:.2f}")