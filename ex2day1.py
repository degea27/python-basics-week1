#Determine if a number is odd or even
print("Set number")
num=int(input())
def odd_even(fnum):
    if fnum%2==0:
        print(str(fnum)+" is even")
    else:
        print(str(fnum)+" is odd")
odd_even(num)
