num1=float (input("Enter the first number of your choice: "))
num2=float (input("Enter the second number of your choice: "))

operator = input ("choose an operator (+,-,*,/): ")

if operator == "+":
    result=num1 + num2
    print(f"{num1} + {num2} = {result} ")
elif operator == "-":
    result=num1 - num2
    print(f"{num1} - {num2} = {result} ")
elif operator == "*":
    result=num1 * num2
    print(f"{num1} * {num2} = {result} ")
elif operator == "/":
    if num2 !=0:
        result =num1 / num2
        print(f"{num1} / {num2} = {result} ")
    else :
        print(f"Error: cannot divide {num1} by {num2}")
else:
    print("invalid operator. Please choose +,-,* or /")   
  
