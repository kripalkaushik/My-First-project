print("welcome to the interactive personal data collector!")

Name = (input("please enter your Name: "))
Age  = int(input("please enter your Age: "))
Height = float(input("please enter your Height in meters: "))
Number = int(input("please enter your favouraite number: "))

print("Thank you! Here is the information we collected ")


print(f" Name:{Name}(Type: {type(Name)},Memory Address:{id(Name)})")
print(f" Age:{Age} (Type: {type(Age)},Memory Address:{id(Age)})")
print(f" Height:{Height} (Type:{type(Height)},Memory Address:{id(Height)})")
print(f" Number:(Number) (Type:{type(Number)},Memory Address:{id(Number)})")

birth_year=2025-Age
print(f"your birth year is approximatly : {birth_year}(bashed on your age of {Age})")

print(f"Thank you for using the personal Data collector. Goodbye!")

