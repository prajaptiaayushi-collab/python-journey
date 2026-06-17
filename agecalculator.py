by= input("Enter ur birth year?")
age= 2026 -int(by)
print(age)

if age%2 == 0 :
    print("Age is even")
else:
    print("Age is odd")
print("Now according to ur current age u will get ur age ka number multiplication table generated for ur use :) " )

for i in range(1,11): # for loop only starrting value is considered ending is excluded
    print(age , " x " ,  i  , "=" ,age*i ) #when we put comma python treats each word as a seperate term for displaying



    