def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def divide(p,q):
    return p/q
def multiply(p,q):
    return p*q

print("please select a choice")
print("1. Add")
print("2. Subtract")
print("3. Divide")
print("4. Multiply")

choice=int(input("enter your choice:"))
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))

if choice==1:
    print(add(num1,num2))
elif choice==2:
    print(subtract(num1,num2))
elif choice==3:
    print(divide(num1,num2))
elif choice==4:
    print(multiply(num1,num2))
else:
    print("invalid choice")

    
