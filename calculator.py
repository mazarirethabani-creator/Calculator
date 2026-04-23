#addition calculator

operator=input("enter an operator(+,-,/,*):")
num1=float(input("enter the 1st num:"))
num2=float(input("enter the 2nd num:"))

def add(num1,num2): 
 if operator=="+":
    result=num1+num2
    print(result)

#subtraction
def subtraction(num1,num2):
 if operator=="-":
    result=num1-num2
    print(result)
    

# multiply
def multiply(num1,num2):
    if operator=="*":
     result=num1*num2
    print(result)
    

#division
def divide(num1,num2):
    if operator=="/":
       result=num1/num2
    print(result)

#check operator and call the right function
if operator=="+":
   result=add(num1,num2)
elif operator=="-":
   result=subtraction(num1,num2)
elif operator=="/":
   result=divide(num1,num2)
elif operator=="*":
   result=multiply(num1,num2)
else:
   result="invalid operator"
   print(f"Result:{result}")

     