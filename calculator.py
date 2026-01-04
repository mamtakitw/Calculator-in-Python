# create a simple calculator using python

# function for operations
def add(a, b):
    return a+b

def sub(a, b):
    return a-b
    
def mul(a, b):
    return a*b
    
def div(a, b):
    return a/b
    
def mod(a, b):
    return a%b
    
def avg(a, b):
    return (a+b)/2
    
print("Please select a Operation:\n" \
      "1.Addition\n"\
      "2.Substraction\n"\
      "3.Multiplication\n"\
      "4.Division\n"\
      "5.Remainder\n"\
      "6.Average\n")
select = int(input("Select a operation from 1,2,3,4,5,6:"))
a = int(input("Enter the value of first number:  "))
b = int(input("Enter the value of second number: "))

if select==1:
    print("Sum of Two number is: ",a, "+", b, "=", add(a, b))
elif select==2:
    print("Subtract of Two number is: ", a, "-", b, "=", sub(a, b))
elif select==3:
    print("Product of Two number is: ",a, "*", b, "=", mul(a, b))
elif select==4:
    print("Division of Two number is: ",a, "/", b, "=", div(a, b))
elif select==5:
    print("Remainder of Two number is: ",a, "%", b, "=", mod(a, b))
elif select==6:
    print("Average of two numbers:","(", a, "+", b, ")", "/", "2", "=", avg(a,b))
else:
    print("Invalid Operation! plz select again!")
    