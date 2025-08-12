#ask for name, age, and set in which year will be 100 years old
import datetime
x=datetime.datetime.now()
print("Insert name")
name=input()
print("Insert age")
age=int(input())
def futAge(fname,fage):
    result=((100-fage)+x.year)
    print(fname+" will be a 100 years old in: "+str(result))
    return result
futAge(name,age)
