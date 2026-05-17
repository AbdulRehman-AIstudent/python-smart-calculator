while True:

    print ("_____Calculator_____")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    
    z = input("CHOICE OPERATOR:")
    
    if z == "5":
       break

    x = float(input("1st Number:"))
    y = float(input("2nd Number:"))

    if z == "1":
        print("Result:", x + y)
    
    elif z == "2":
        print("Result:", x - y)
    
    elif z == "3":
        print("Result:",x * y)
    
    elif z == "4":
          if y == 0:
            print("Can't divide by zero")
          else:
                print("Result:",x / y)
            
    else:
        print("Invaild Choice operator")


