divedend = int(input("enter divedend:"))
divisor = int(input("enter divisor:"))

if divisor == 0 :
    print("divison by zero is not allowed")
else:
    count = 0
    temp = divedend

    while temp >= divisor:
        temp = temp - divisor
        count += 1
    
    print("quotentent5en =", count)
    print("reminder =", temp)