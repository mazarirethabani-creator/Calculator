Simple Python Calculator

A basic command-line calculator written in Python that performs arithmetic operations based on user input.

📖 Description

This program prompts the user to:

Enter an operator (+, -, *, /)
Enter two numbers

It then performs the selected operation using separate functions for each calculation.

✨ Supported Operations
➕ Addition
➖ Subtraction
✖️ Multiplication
➗ Division
🛠️ Requirements
Python 3.x
▶️ How It Works
The user inputs an operator
The user inputs two numbers
The program checks the operator
It calls the corresponding function
The result is printed to the console
📦 How to Run
Save the code in a file:
calculator.py
Run the program:
python calculator.py
🧾 Example Usage
enter an operator(+,-,/,*): *
enter the 1st num: 4
enter the 2nd num: 5
20
📂 Code Structure
add() → Handles addition
subtraction() → Handles subtraction
multiply() → Handles multiplication
divide() → Handles division
Conditional statements → Decide which function to call
⚠️ Limitations
No validation for invalid number input
Division by zero is not handled
Functions depend on a global variable (operator)
Some indentation issues may affect execution
Functions print results instead of returning values
🔧 Possible Improvements
Return values instead of printing inside functions
Add error handling (e.g., division by zero)
Validate user input
Improve code structure (remove global dependency)
Add loop for multiple calculations
