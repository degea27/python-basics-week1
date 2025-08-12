#basic calculator (add, subtract, multiply, divide)
print("set first number")
num1=float(input())
print("set second number")
num2=float(input())
print("This is a basic calculator. Select 1 to add, 2 to subtract, 3 to multiply or 4 to divide")
option=int(input())
def Calc(fnum,snum):
    if option==1:
        result=(fnum+snum)
    elif option==2:
        result=(fnum-snum)
    elif option==3:
        result=(fnum*snum)
    elif option==4:
        result=(fnum/snum)
    else:
        print("Invalid option. Please try again")
    print("The result is: "+str(result))
    return result
Calc(num1,num2)
