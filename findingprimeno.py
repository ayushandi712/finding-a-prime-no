num = int(input("enter the no:"))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num,"it is a composite no")
            break
        else:
            print(num,"its a prime no")
            break
else:
    print(num,"is less than one so its not a prime no")
    
    
