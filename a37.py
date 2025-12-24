divedend = int(input("enter divedend:"))
divisor = int(input("enter divisor:"))

if divisor == 0 :
    print("divison by zero is not allowed")
else:
    qt = 0
   
    for i in range(1, divedend + 1):
        if divisor * i <= divedend:
            qt = i
        else:
            break

    remainder = divedend - (divisor * qt)
    print("quotentent5en =", qt)
    print("reminder =", remainder)
    