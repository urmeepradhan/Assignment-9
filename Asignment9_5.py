divisibility = lambda a : a%3==0 and a%5==0

a=int(input("Enter number for checking"))
x=divisibility(a)

if x==True:
    print(f" {a} is divisible by 5 and 3")

else:
    print("Not divisible")
        