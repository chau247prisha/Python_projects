import time

my_time=int(input("Enter the time in seconds: "))
for x in range(my_time, 0, -1):
    seconds=x%60
    minutes=int(x/60)%60
    hours=int(x/3600)
    #print(f"{hours}, {minutes}, {seconds}")
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
#time.sleep(3)
print("TIME'S UP!")
'''
t=int(input("Time in seconds: "))
seconds=t%60
minutes=int(t/60)
print(f"00:{minutes:02}:{seconds:02}") # output will be: 3700%60-->40, int(3700/60)-->61
'''
'''
by the another %60, 61%60 --> 1
thus o/p will be 00:01:40
without %60, it will be 00:61:40 which is not the real format of a clock
'''