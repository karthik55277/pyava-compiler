# pyava Language - Complete Syntax Reference

A comprehensive syntax guide for the pyava programming language. Use this document as a reference for all language features and their correct syntax.

## Table of Contents

1. [Basic Syntax](#basic-syntax)
2. [Variables and Types](#variables-and-types)
3. [Operators](#operators)
4. [Control Flow](#control-flow)
5. [Functions](#functions)
6. [Error Handling](#error-handling)
7. [Imports](#imports)
8. [Comments](#comments)
9. [Complete Examples](#complete-examples)

---

## Basic Syntax

### Statements and Terminators

Every statement must end with a **semicolon** (`;`)

```pyava
int x = 5;           // CORRECT - ends with ;
int y = 10           // ERROR - missing ;
print(x);            // CORRECT
```

### Blocks

Use **curly braces** (`{}`) to group statements

```pyava
{
    int a = 5;
    int b = 10;
    print(a + b);
}
```

### Indentation

Indentation is **optional** (unlike Python) - use it for readability

```pyava
// Both are valid:

// With indentation:
if (x > 5) {
    print("x is large");
}

// Without indentation:
if (x > 5) { print("x is large"); }
```

---

## Variables and Types

### Type Declarations (Java-style)

Declare variable type explicitly:

```pyava
int x = 5;              // Integer variable
float pi = 3.14159;     // Floating-point variable
string name = "Alice";  // String variable
```

### Untyped Variables (Python-style)

Type is inferred from assignment:

```pyava
x = 10;          // inferred as int
y = 3.14;        // inferred as float
name = "Bob";    // inferred as string
```

### Type Inference Rules

```pyava
x = 5;           // int
y = 2.5;         // float
z = "hello";     // string
result = x + y;  // float (int + float = float)
```

### Supported Types

| Type | Example | Notes |
|------|---------|-------|
| `int` | `42`, `-5`, `0` | 32-bit integer |
| `float` | `3.14`, `-2.5`, `0.0` | Floating-point number |
| `string` | `"hello"`, `"world"` | Text string (double quotes) |

### Type Conversion

```pyava
int x = 5;
float y = x;     // OK - int converts to float automatically
float z = 3.14;
int a = z;       // ERROR - float cannot convert to int
```

---

## Operators

### Arithmetic Operators

| Operator | Symbol | Example | Result |
|----------|--------|---------|--------|
| Addition | `+` | `5 + 3` | `8` |
| Subtraction | `-` | `10 - 4` | `6` |
| Multiplication | `*` | `3 * 7` | `21` |
| Division | `/` | `20 / 4` | `5` |
| Modulo | `%` | `17 % 5` | `2` |

```pyava
int a = 10;
int b = 3;

int sum = a + b;         // 13
int diff = a - b;        // 7
int product = a * b;     // 30
int quotient = a / b;    // 3
int remainder = a % b;   // 1
```

### Comparison Operators

Return `true` (1) or `false` (0)

| Operator | Symbol | Example | Description |
|----------|--------|---------|-------------|
| Equal to | `==` | `x == 5` | True if equal |
| Not equal | `!=` | `x != 5` | True if not equal |
| Less than | `<` | `x < 5` | True if less |
| Less or equal | `<=` | `x <= 5` | True if less or equal |
| Greater than | `>` | `x > 5` | True if greater |
| Greater or equal | `>=` | `x >= 5` | True if greater or equal |

```pyava
int age = 25;

if (age == 25) { print("You are 25"); }
if (age != 30) { print("You are not 30"); }
if (age < 30) { print("You are under 30"); }
if (age >= 18) { print("You are an adult"); }
```

### Assignment Operator

```pyava
x = 10;           // Assign 10 to x
y = x + 5;        // Assign x + 5 to y
name = "Alice";   // Assign string to name
```

### Operator Precedence

Operations are evaluated in this order (highest to lowest):

1. **Primary** - Literals, variables, `()`
2. **Unary** - `-x`, `+x`
3. **Multiplicative** - `*`, `/`, `%`
4. **Additive** - `+`, `-`
5. **Comparison** - `<`, `<=`, `>`, `>=`
6. **Equality** - `==`, `!=`
7. **Assignment** - `=`

```pyava
// Examples of precedence:
int a = 2 + 3 * 4;      // 14 (multiply first: 3*4=12, then 2+12)
int b = (2 + 3) * 4;    // 20 (parentheses first: 2+3=5, then 5*4)
int c = 10 - 5 - 2;     // 3 (left-to-right: 10-5=5, then 5-2)
```

---

## Control Flow

### If Statement

Basic conditional execution:

```pyava
if (condition) {
    // Execute if condition is true
}
```

**Example:**

```pyava
int x = 10;

if (x > 5) {
    print("x is greater than 5");
}
```

### If-Else Statement

Choose between two branches:

```pyava
if (condition) {
    // Execute if condition is true
} else {
    // Execute if condition is false
}
```

**Example:**

```pyava
int age = 16;

if (age >= 18) {
    print("You are an adult");
} else {
    print("You are a minor");
}
```

### If-Else-If (Chaining)

Multiple conditions:

```pyava
int score = 85;

if (score >= 90) {
    print("Grade A");
} else if (score >= 80) {
    print("Grade B");
} else if (score >= 70) {
    print("Grade C");
} else {
    print("Grade F");
}
```

### While Loop

Repeat while condition is true:

```pyava
while (condition) {
    // Execute as long as condition is true
}
```

**Example:**

```pyava
int count = 0;

while (count < 5) {
    print(count);
    count = count + 1;
}
// Output: 0 1 2 3 4
```

### For Loop

Loop with initialization, condition, and update:

```pyava
for (initialization; condition; update) {
    // Loop body
}
```

**Example:**

```pyava
for (int i = 0; i < 5; i = i + 1) {
    print(i);
}
// Output: 0 1 2 3 4
```

**For Loop Parts:**

```pyava
for (int i = 0;  // [1] Initialization - runs once at start
     i < 5;      // [2] Condition - checked each iteration
     i = i + 1)  // [3] Update - runs after each iteration
{
    print(i);
}
```

### Loop Examples

**Counting:**

```pyava
for (int i = 1; i <= 3; i = i + 1) {
    print(i);
}
// Output: 1 2 3
```

**Countdown:**

```pyava
int n = 5;
while (n > 0) {
    print(n);
    n = n - 1;
}
// Output: 5 4 3 2 1
```

**Sum Numbers:**

```pyava
int sum = 0;
for (int i = 1; i <= 10; i = i + 1) {
    sum = sum + i;
}
print(sum);  // Output: 55
```

---

## Functions

### Function Declaration

Define a function with `def` keyword:

```pyava
def function_name(parameter1, parameter2) {
    // Function body
    return result;
}
```

**Example:**

```pyava
def add(a, b) {
    return a + b;
}
```

### Function Calls

Call a function by name with arguments:

```pyava
int result = add(5, 3);
print(result);  // Output: 8
```

### Functions with No Parameters

```pyava
def greet() {
    print("Hello!");
}

greet();  // Output: Hello!
```

### Functions with No Return

```pyava
def print_twice(x) {
    print(x);
    print(x);
}

print_twice(10);
// Output: 10
//         10
```

### Functions with Type Annotations

Optional type hints for parameters:

```pyava
def multiply(a: int, b: int) {
    return a * b;
}
```

### Return Statement

Exit function and return value:

```pyava
def get_max(x, y) {
    if (x > y) {
        return x;
    } else {
        return y;
    }
}

int max_value = get_max(10, 20);
print(max_value);  // Output: 20
```

### Function Examples

**Calculate Square:**

```pyava
def square(x) {
    return x * x;
}

print(square(5));  // Output: 25
```

**Check Even:**

```pyava
def is_even(n) {
    if (n % 2 == 0) {
        return 1;  // true (1)
    } else {
        return 0;  // false (0)
    }
}

print(is_even(4));  // Output: 1
print(is_even(7));  // Output: 0
```

**Calculate Factorial:**

```pyava
def factorial(n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

print(factorial(5));  // Output: 120
```

---

## Error Handling

### Try-Catch Statement

Handle exceptions gracefully:

```pyava
try {
    // Code that might cause an error
} catch (ExceptionType exception_var) {
    // Handle the exception
}
```

**Example:**

```pyava
try {
    int x = 10;
    int y = 0;
    int result = x / y;  // Division by zero
    print(result);
} catch (DivisionError error) {
    print("Error: Cannot divide by zero");
}
```

### Multiple Catch Blocks

Handle different exception types:

```pyava
try {
    // Risky code
} catch (DivisionError err) {
    print("Cannot divide by zero");
} catch (ValueError err) {
    print("Invalid value");
} catch (Exception err) {
    print("Unknown error occurred");
}
```

**Example:**

```pyava
try {
    int operation = 3;
    if (operation == 1) {
        throw "Invalid operation";
    }
} catch (ValueError e) {
    print("Value error");
} catch (RuntimeError e) {
    print("Runtime error");
}
```

### Throw Statement

Raise an exception:

```pyava
throw "error message";
```

**Example:**

```pyava
def validate_age(age) {
    if (age < 0) {
        throw "Age cannot be negative";
    }
    if (age > 150) {
        throw "Age unrealistic";
    }
    return 1;
}

try {
    validate_age(-5);
} catch (Exception e) {
    print("Invalid age");
}
```

### Try-Catch-Throw Pattern

```pyava
def divide(a, b) {
    if (b == 0) {
        throw "Division by zero";
    }
    return a / b;
}

try {
    int result = divide(10, 0);
    print(result);
} catch (Exception e) {
    print("Error: Cannot divide");
}
```

---

## Imports

### Simple Import

Import a module:

```pyava
import module_name;
```

**Example:**

```pyava
import math;
import json;
import sys;
```

### Import with Alias

Import with a different name:

```pyava
import module_name as alias;
```

**Example:**

```pyava
import numpy as np;
import pandas as pd;
import json as j;
```

### Specific Import

Import only specific items from a module:

```pyava
from module_name import item_name;
```

**Example:**

```pyava
from math import pi;
from os import path;
from collections import Counter;
```

### Specific Import with Alias

```pyava
from module_name import item_name as alias;
```

**Example:**

```pyava
from collections import Counter as c;
from os import path as p;
from math import sqrt as square_root;
```

### Import Examples

**Python-style imports:**

```pyava
import math;
import random;
import datetime;
```

**With aliases:**

```pyava
import pandas as pd;
import numpy as np;
import matplotlib as plt;
```

**Specific imports:**

```pyava
from collections import defaultdict;
from itertools import combinations;
from pathlib import Path;
```

**Mixed:**

```pyava
import sys;
from os import path as p;
import json as j;
from datetime import datetime as dt;
```

---

## Comments

### Single-Line Comments

Use `//` for comments:

```pyava
// This is a comment
int x = 5;  // Comments can be at the end of lines too

// You can have multiple comment lines
// They all start with //
```

### Comment Examples

```pyava
// Initialize variables
int count = 0;
float total = 0.0;

// Main loop
while (count < 10) {
    total = total + count;
    count = count + 1;  // Increment counter
}

// Print result
print(total);  // Output the total
```

---

## Complete Examples

### Example 1: Simple Program

```pyava
// Calculate the sum of numbers 1 to 10

int sum = 0;

for (int i = 1; i <= 10; i = i + 1) {
    sum = sum + i;
}

print(sum);  // Output: 55
```

### Example 2: Functions

```pyava
// Function to check if number is prime

def is_prime(n) {
    if (n < 2) {
        return 0;
    }
    
    for (int i = 2; i < n; i = i + 1) {
        if (n % i == 0) {
            return 0;  // Not prime
        }
    }
    
    return 1;  // Is prime
}

// Test the function
print(is_prime(7));   // Output: 1 (true)
print(is_prime(10));  // Output: 0 (false)
print(is_prime(17));  // Output: 1 (true)
```

### Example 3: Error Handling

```pyava
// Safe division with error handling

def safe_divide(a, b) {
    if (b == 0) {
        throw "Division by zero";
    }
    return a / b;
}

// Test with error handling
try {
    int result1 = safe_divide(10, 2);
    int result2 = safe_divide(10, 0);  // This will throw
    print(result2);
} catch (Exception e) {
    print("Error: Cannot divide by zero");
}

print(result1);  // Output: 5
```

### Example 4: Complex Logic

```pyava
// Grade calculator with validation

def calculate_grade(score) {
    if (score < 0 || score > 100) {
        throw "Invalid score";
    }
    
    if (score >= 90) {
        return "A";
    } else if (score >= 80) {
        return "B";
    } else if (score >= 70) {
        return "C";
    } else if (score >= 60) {
        return "D";
    } else {
        return "F";
    }
}

// Test with different scores
try {
    print(calculate_grade(95));  // Output: A
    print(calculate_grade(85));  // Output: B
    print(calculate_grade(75));  // Output: C
    print(calculate_grade(150)); // Error: Invalid score
} catch (Exception e) {
    print("Error in grade calculation");
}
```

### Example 5: Imports and Functions

```pyava
// Using imports and functions

import math;
import random;

def circle_area(radius) {
    // Area = π * r²
    return 3.14159 * radius * radius;
}

def square_area(side) {
    return side * side;
}

// Calculate areas
int r = 5;
float area1 = circle_area(r);

int s = 4;
int area2 = square_area(s);

print(area1);  // Output: 78.53975
print(area2);  // Output: 16
```

---

## Quick Reference

### Keywords

```
if          else        while       for         def         return
try         catch       throw       import      from        as
int         float       string      print
```

### Operators

```
+    -    *    /    %      (Arithmetic)
==   !=   <    <=   >   >= (Comparison)
=                          (Assignment)
```

### Delimiters

```
{  }    (Block)
(  )    (Function call, grouping)
[  ]    (Reserved for arrays)
;       (Statement terminator)
,       (Separator)
:       (Type annotation)
```

### Data Types

```
int     (Integer: 42, -5, 0)
float   (Float: 3.14, -2.5)
string  (String: "hello")
```

---

## Common Syntax Errors

| Error | Wrong | Right |
|-------|-------|-------|
| Missing semicolon | `int x = 5` | `int x = 5;` |
| Wrong quotes | `"cannot use 'single quotes'"` | `"use double quotes"` |
| Missing braces | `if (x > 5) print(x);` | `if (x > 5) { print(x); }` |
| Type mismatch | `float x = 5.0; int y = x;` | `float x = 5.0; float y = x;` |
| Wrong operator | `if x = 5` | `if (x == 5)` |
| Unclosed function | `def add(a, b { }` | `def add(a, b) { }` |

---

## Style Guide (Recommended)

### Naming Conventions

```pyava
// Variables: snake_case (lowercase with underscores)
int first_number = 5;
string user_name = "Alice";

// Functions: snake_case
def calculate_total(a, b) {
    return a + b;
}

// Constants: UPPERCASE (if supported)
int MAX_COUNT = 100;
```

### Formatting

```pyava
// Use spaces around operators
int x = 5 + 3;  // Good
int y=5+3;      // Bad

// Use 4 spaces for indentation
if (x > 5) {
    print(x);
}

// One statement per line
int a = 5;
int b = 10;

// Not: int a = 5; int b = 10;
```

### Function Definitions

```pyava
// Function opening brace on same line
def add(a, b) {
    return a + b;
}

// Not on new line:
def add(a, b)
{
    return a + b;
}
```

---

## Summary

This syntax reference covers all features of the pyava language:
- ✓ Variables and types
- ✓ Operators and expressions
- ✓ Control flow (if, while, for)
- ✓ Functions
- ✓ Error handling (try-catch-throw)
- ✓ Imports
- ✓ Comments

For more details, see the [README.md](README.md) or [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md).
