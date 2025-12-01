# 📘 Personal Data Collector --- Detailed README

Welcome to the **Personal Data Collector** project!\
This repository contains a Python program designed to collect personal
input from the user and display detailed information about each input
including its data type and memory address. It also performs a simple
calculation to estimate the user's birth year.

------------------------------------------------------------------------

## 📜 Overview

This project is ideal for **beginners learning Python**, especially
those wanting to understand:

-   How to take user input\
-   How to convert data types\
-   How to display type information\
-   How Python stores variables in memory\
-   Basic arithmetic operations\
-   Simple f-strings formatting

The program interacts with the user in real-time and prints a summary of
the collected data.

------------------------------------------------------------------------

## 🎯 Objectives of This Project

-   Demonstrate Python input/output operations\
-   Show how to use `int()` and `float()` for type conversion\
-   Teach how to access memory addresses using `id()`\
-   Provide a beginner-friendly demonstration of f-strings\
-   Implement a basic calculation (birth year estimation)

------------------------------------------------------------------------

## 🧩 Program Workflow

1.  User is welcomed with a message.\

2.  Script asks for:

    -   Name (string)\
    -   Age (integer)\
    -   Height in meters (float)\
    -   Favourite number (integer)\

3.  After receiving all inputs, the program:

    -   Displays the values\
    -   Shows type and memory address of each variable\

4.  Calculates estimated birth year:

        birth_year = 2025 - Age

5.  Ends with a thank‑you message.

------------------------------------------------------------------------

## 📂 Full Python Code

``` python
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
```

------------------------------------------------------------------------

## ▶️ How to Run the Program

Make sure Python 3 is installed.

``` bash
python file1.py
```

------------------------------------------------------------------------

## 📦 Project Structure

    📁 Personal-Data-Collector
    │── file1.py
    │── README.md

------------------------------------------------------------------------

## 📘 Future Improvements (Optional)

Here are some ideas you can add later:

-   GUI interface using Tkinter\
-   Store data in a file\
-   Add validation for numeric inputs\
-   Improve the birth year calculation using actual current year\
-   Create a web version using Flask

------------------------------------------------------------------------

## 👤 Author

Created by **Kripal K Prajapati**\
Feel free to contribute or request additional features!

------------------------------------------------------------------------
