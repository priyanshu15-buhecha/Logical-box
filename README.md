# Logic Box

A simple Python console application that performs basic logic operations such as generating star patterns and analyzing numbers.

## Features

- Generate a triangle star (`*`) pattern
- Analyze numbers as even or odd
- Calculate the sum between two numbers
- Menu-driven interface for easy interaction

---

## Requirements

- Python 3.x

---

## How to Run

1. Save the file as `Logic Box.py`
2. Open a terminal or command prompt
3. Run the program using:

```bash
python "Logic Box.py"
```

---

## Menu Options

### 1. Generate a Pattern
Creates a right-angled triangle star pattern based on the number of rows entered.

Example:

```text
*
* *
* * *
* * * *
```

---

### 2. Number Analyzer
- Checks whether numbers in a range are even or odd
- Calculates the total sum of all numbers in the range

Example:

```text
2 is an even number.
3 is an odd number.
4 is an even number.
The sum of numbers from 2 to 4 is: 9
```

---

### 3. Exit
Closes the application.

---

## Code Structure

The program uses:
- `while` loop for continuous menu execution
- `if-elif-else` conditions for menu handling
- Nested loops for pattern generation
- Modulus operator `%` for even/odd checking

---

## Example Output

```text
Welcome to the Logic Box!

Select a logic operation:
1. Generate a pattern
2. Number analyzer
3. Exit
```

---

## Author

Created as a beginner-friendly Python logic practice project.
