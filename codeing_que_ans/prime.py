num=int(input("enter the any number:"))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print("is not a prime number.")
            break
        else:
            print(f'{num} it is a prime number')
