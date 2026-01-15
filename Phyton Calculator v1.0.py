
 # Print Introduction And Set Up Math Functions

print("Welcome To Phyton Calculator v1.0")
import math

 # Define Funcution Calculate(calc) 

def calc():
    x = float(input("Enter First Digit "))
    y = float(input("Enter Second Digit "))
    o = input("Enter Operator(Type List/Help For Available Operators) ")


     # If Addition

    if o == "add":

        # Get Result

        print(x + y)

        # Ask For Reuse Of Calculator

        a = input("Would You Like To Use The Calculator Again? ")
        if a == "yes":
            calc()
        if a == "no":
            print("Thank You! For Using Phyton Calculator")
            
            
 
 
     # If Subtraction

    if o == "sub":

        # Get Result

        print(x - y)
        a = input("Would You Like To Use The Calculator Again? ")

        # Ask For Reuse Of Calculator

        if a == "yes":
            calc()
        if a == "no":
            print("Thank You! For Using Phyton Calculator")

      # If Multiplication

    if o == "mul":

        # Get Result
        
        print(x * y)

        # Ask For Reuse Of Calculator

        a = input("Would You Like To Use The Calculator Again? ")
        if a == "yes":
            calc()
        if a == "no":
            print("Thank You! For Using Phyton Calculator")

      # If Division

    if o == "div":

        # Get Result

        print(x / y)


        # Ask For Reuse Of Calculator
        
        a = input("Would You Like To Use The Calculator Again? ")
        if a == "yes":
            calc()
        if a == "no":
            print("Thank You! For Using Phyton Calculator")


   

     # If List/help
 
    if o == "list":
        print("add = Addition")
        print("sub = Subtraction")
        print("mul = Multiplication")
        print("div = Division")
        print("Notes: Make sure to type everything lowercase")
        calc()

    if o == "help":
        print("add = Addition")
        print("sub = Subtraction")
        print("mul = Multiplication")
        print("div = Division")
        print("Notes: Make sure to type everything lowercase")
        calc()

# Call Function To Start Calculator

calc()



