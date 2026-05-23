#calculator 
def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    if y==0:
        return "error! "
    return x/y

def calculator():
    print("SIMPLE PYTHON CALCULATOR")
    print("choose operator:")
    print("1.Addition (+)")
    print("2.Subtraction (-)")
    print("3.Multiplication (*)")
    print("4.Division (/)")
    
    choice=input("enter choice :(1/2/3/4)")
    while choice not in ['1','2','3','4']:
        print("Invalid choice! Please select a valid operator.")
        choice=input("enter choice :(1/2/3/4)")

    if choice in ['1','2','3','4']:
        try:
            num1=float(input("enter first number: "))
            num2=float(input("enter second number: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            return
        
        if choice=='1':
            print(num1,"+",num2,"=",add(num1,num2))
        elif choice=='2':
            print(num1,"-",num2,"=",subtract(num1,num2))
        elif choice=='3':
            print(num1,"*",num2,"=",multiply(num1,num2))
        elif choice=='4':
            print(num1,"/",num2,"=",divide(num1,num2))
    else:
        print("Invalid choice! Please select a valid operator.")
        
    
calculator()






