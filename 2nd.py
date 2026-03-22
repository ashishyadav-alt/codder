# write the python program palendrome number  using pandas
import pandas as pd
num=int(input("enter the number"))
def palendrome(num):
    temp=num
    rev=0
    while(num>0):
        digit=num%10
        rev=rev*10+digit
        num=num//10
    if(temp==rev):
        return True
    else:
        return False    
result=palendrome(num)
if(result):
    print(f"{num} is palendrome number")
else:
    print(f"{num} is not palendrome number")
