# pyava Compiler

A complete, educational compiler for **pyava** - a hybrid programming language combining Python and Java syntax. 

Build, compile, and execute pyava programs with an intuitive GUI or command-line interface. Perfect for learning compiler design and language implementation.

![Version](https://img.shields.io/badge/version-1.0-blue)
![Python](https://img.shields.io/badge/python-3.6+-green)
![Tests](https://img.shields.io/badge/tests-8%2F8%20pass-brightgreen)

## ðŸ“‹ Table of Contents

- [Quick Start](#quick-start)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Language Specification](#language-specification)
- [Architecture](#architecture)
- [Examples](#examples)
- [Documentation](#documentation)
- [Learning Resources](#learning-resources)

## ðŸš€ Quick Start

### Option 1: GUI (Recommended)

```bash
python gui.py
```

A graphical interface opens where you can:
- Type or paste pyava code
- Press Ctrl+Enter to compile
- View generated intermediate code
- Load and save programs

### Option 2: Command Line

```bash
# Compile with verbose output
python compiler.py input.pjava -v

# Save intermediate code to file
python compiler.py input.pjava -o output.icode

# Run all test cases
python test_runner.py

# Interactive mode
python test_runner.py -i
```

### Option 3: Python API

```python
from compiler import PyavaCompiler

compiler = PyavaCompiler(verbose=True)
result = compiler.compile("""
    int x = 10;
    int y = 20;
    print(x + y);
""")

if result.success:
    for instr in result.intermediate_code:
        print(instr)
```

## âœ¨ Features

### Complete Compiler Phases

âœ… **Lexical Analysis** - Tokenizes source code  
âœ… **Parsing** - Builds Abstract Syntax Tree with operator precedence  
âœ… **Semantic Analysis** - Type checking and symbol table management  
âœ… **Code Generation** - Produces 3-address intermediate code

### Language Support

- **Variables**: Java-style typed and Python-style untyped
- **Data Types**: int, float, string, auto-inferred
- **Operators**: Arithmetic, comparison, assignment
- **Control Flow**: if-else, while, for loops
- **Functions**: def-style declarations with return values
- **Error Handling**: try-catch-throw exception handling
- **Imports**: Python and Java-style module imports
- **Built-ins**: print() function
- **Comments**: // single-line comments

### User Interfaces

- ðŸŽ¨ **GUI**: Full-featured IDE with syntax highlighting
- ðŸ’» **CLI**: Command-line compiler
- ðŸ **API**: Python library for programmatic use

### Quality

- ✓ 100% test pass rate (11/11 examples)
- ✓ Comprehensive error messages
- ✓ Error handling with try-catch-throw
- ✓ Module import support
- ✓ Type checking and inference
- ✓ Clean, modular architecture
- âœ“ No external dependencies

## ðŸ“¦ Installation

### Requirements

- Python 3.6 or higher
- No external dependencies (uses Python standard library only)

### Setup

1. **Navigate to the project:**
   ```bash
   cd pyava-compiler
   ```

2. **Verify Python installation:**
   ```bash
   python --version
   ```

3. **Run the GUI:**
   ```bash
   python gui.py
   ```

## ðŸ“– Usage

### Using the GUI

1. **Start the IDE:**
   ```bash
   python gui.py
   ```

2. **Write code** in the left editor pane

3. **Compile** with:
   - Keyboard: `Ctrl+Enter`
   - Button: Click "Compile"
   - Menu: Compile â†’ Compile

4. **View results** in the right output pane:
   - "Intermediate Code" tab shows generated code
   - "Compilation Status" tab shows errors/messages

5. **Load examples** from the Examples dropdown

6. **Save your work:**
   - File â†’ Save
   - Or Ctrl+S

### Using the Command Line

```bash
# Basic compilation
python compiler.py myprogram.pjava

# With verbose output (shows each phase)
python compiler.py myprogram.pjava -v

# Save intermediate code
python compiler.py myprogram.pjava -o output.icode

# Run all examples
python test_runner.py

# Interactive mode (type code directly)
python test_runner.py -i
```

### Using as a Library

```python
from compiler import PyavaCompiler

# Create compiler instance
compiler = PyavaCompiler(verbose=False)

# Compile code
source_code = """
    int a = 5;
    int b = 3;
    print(a + b);
"""

result = compiler.compile(source_code)

# Check result
if result.success:
    print(f"Success! Generated {len(result.intermediate_code)} instructions")
    for i, instruction in enumerate(result.intermediate_code, 1):
        print(f"{i}: {instruction}")
else:
    for error in result.errors:
        print(f"Error: {error}")
```

## ðŸ”¤ Language Specification

### Variables

**Java-style (typed):**
```pyava
int x = 10;
float pi = 3.14;
string message = "Hello";
```

**Python-style (untyped):**
```pyava
x = 10;           // Type inferred as int
y = 3.14;         // Type inferred as float
name = "Alice";   // Type inferred as string
```

### Data Types

| Type | Example | Notes |
|------|---------|-------|
| `int` | `10`, `-5` | 32-bit integer |
| `float` | `3.14`, `-2.5` | Floating-point |
| `string` | `"Hello"` | Text (double quotes) |
| Untyped | `x = 10` | Auto-inferred from assignment |

### Operators

**Arithmetic:**
```pyava
+    // Addition
-    // Subtraction
*    // Multiplication
/    // Division
%    // Modulo
```

**Comparison:**
```pyava
==   // Equal
!=   // Not equal
<    // Less than
<=   // Less than or equal
>    // Greater than
>=   // Greater than or equal
```

**Assignment:**
```pyava
=    // Assign value
```

### Control Structures

**If-Else:**
```pyava
if (x > 5) {
    print(100);
} else {
    print(0);
}
```

**While Loop:**
```pyava
while (counter < 10) {
    print(counter);
    counter = counter + 1;
}
```

**For Loop:**
```pyava
for (int i = 0; i < 5; i = i + 1) {
    print(i);
}
```

### Functions

**Definition:**
```pyava
def add(a, b) {
    return a + b;
}
```

**Calling:**
```pyava
int result = add(5, 3);
print(result);
```

### Built-in Functions

**print()** - Output values:
```pyava
print(x);
print(a + b);
print("Hello");
```

### Comments

```pyava
// This is a comment
int x = 5; // Comments can be at the end of lines
```

### Error Handling

**Try-Catch Blocks:**
Catch exceptions and handle errors gracefully:

```pyava
try {
    int x = 10;
    int y = 0;
    int result = x / y;  // May cause error
    print(result);
} catch (DivisionError error) {
    print("Error: Cannot divide by zero");
}
```

**Multiple Catch Blocks:**
Handle different exception types:

```pyava
try {
    int a = 5;
    int b = 10;
    print(a + b);
} catch (ValueError err) {
    print("Value error");
} catch (RuntimeError err) {
    print("Runtime error");
}
```

**Throw Statement:**
Throw exceptions from your code:

```pyava
def validate_age(age) {
    if (age < 0) {
        throw "Age cannot be negative";
    }
    return 1;
}
```

### Import Statements

**Simple Import:**
```pyava
import math;
import json;
```

**Import with Alias:**
```pyava
import json as j;
import numpy as np;
```

**Specific Import:**
```pyava
from collections import Counter;
from os import path;
```

**Import with Alias:**
```pyava
from collections import Counter as c;
from os import path as p;
```

## 🏗 Architecture

### Project Structure

```
pyava-compiler/
â”œâ”€â”€ Core Compiler
â”‚   â”œâ”€â”€ token_definitions.py    (Token types, keywords)
â”‚   â”œâ”€â”€ lexer.py                (Tokenization)
â”‚   â”œâ”€â”€ ast_nodes.py            (AST node definitions)
â”‚   â”œâ”€â”€ parser.py               (Syntax analysis)
â”‚   â”œâ”€â”€ semantic_analyzer.py    (Type checking)
â”‚   â”œâ”€â”€ codegen.py              (Code generation)
â”‚   â””â”€â”€ compiler.py             (Main orchestrator)
â”‚
â”œâ”€â”€ GUI
â”‚   â””â”€â”€ gui.py                  (Tkinter interface)
â”‚
â”œâ”€â”€ Testing
â”‚   â”œâ”€â”€ test_runner.py          (Test suite runner)
â”‚   â””â”€â”€ examples/               (8 sample programs)
â”‚
â””â”€â”€ Documentation
    â”œâ”€â”€ README.md               (This file)
    â”œâ”€â”€ COMPLETE_GUIDE.md       (Detailed guide)
    â”œâ”€â”€ PROJECT_SUMMARY.md      (Implementation summary)
    â”œâ”€â”€ NAVIGATION.md           (Learning path)
    â””â”€â”€ QUICKSTART.py           (Interactive tutorial)
```

### Compilation Pipeline

```
Source Code
    â†“
[LEXER] - Tokenization
    â†“ (Token Stream)
[PARSER] - Syntax Analysis
    â†“ (Abstract Syntax Tree)
[SEMANTIC] - Type Checking
    â†“ (Validated AST)
[CODEGEN] - Code Generation
    â†“
3-Address Intermediate Code
```

### Intermediate Code Format

The compiler generates **3-address code** with instructions like:

```
result = operand1 operator operand2    // Arithmetic
if condition goto label                 // Conditional jump
label:                                  // Label definition
goto label                              // Unconditional jump
print value                             // Output
return value                            // Return from function
t1 = value                              // Temporary assignment
```

## ðŸ’¡ Examples

### Example 1: Basic Arithmetic

```pyava
int a = 5;
int b = 3;
int sum = a + b;
print(sum);
print(a * b);
```

**Generated Code:**
```
1: a = 5
2: b = 3
3: t1 = a + b
4: sum = t1
5: print sum
6: t2 = a * b
7: print t2
```

### Example 2: Conditional

```pyava
int x = 10;
if (x > 5) {
    print(100);
} else {
    print(0);
}
```

**Generated Code:**
```
1: x = 10
2: t1 = x > 5
3: ifz t1 goto L1
4: print 100
5: goto L2
6: L1:
7: print 0
8: L2:
```

### Example 3: Loop

```pyava
int i = 0;
while (i < 3) {
    print(i);
    i = i + 1;
}
```

**Generated Code:**
```
1: i = 0
2: L1:
3: t1 = i < 3
4: ifz t1 goto L2
5: print i
6: t2 = i + 1
7: i = t2
8: goto L1
9: L2:
```

### Example 4: Function

```pyava
def multiply(a, b) {
    return a * b;
}
int result = multiply(5, 3);
print(result);
```

**Generated Code:**
```
1: multiply:
2: t1 = a * b
3: return t1
4: arg0 = 5
5: arg1 = 3
6: t2 = multiply call 2
7: result = t2
8: print result
```

### Example 5: Python-Style Variables

```pyava
x = 10;
y = 20;
z = x + y;
print(z);
```

**Generated Code:**
```
1: x = 10
2: y = 20
3: t1 = x + y
4: z = t1
5: print z
```

### Example 6: Error Handling with Try-Catch

```pyava
try {
    int x = 10;
    int y = 0;
    int result = x / y;
    print(result);
} catch (DivisionError error) {
    print("Error: Cannot divide by zero");
}
```

**Generated Code:**
```
1: L1:
2: x = 10
3: y = 0
4: t1 = x / y
5: result = t1
6: print result
7: goto L3
8: L4:
9: None = DivisionError catch error
10: print "Error: Cannot divide by zero"
11: goto L3
12: L3:
```

### Example 7: Import Statements

```pyava
import math;
import json as j;
from collections import Counter;

int pi = 3;
int result = pi * pi;
print(result);
```

**Generated Code:**
```
1: None = import math
2: None = import json as j
3: None = from collections import Counter
4: pi = 3
5: t1 = pi * pi
6: result = t1
7: print result
```

### Example 8: Throwing Exceptions

```pyava
def validate_age(age) {
    if (age < 0) {
        throw "Age cannot be negative";
    }
    return 1;
}

try {
    int person_age = 25;
    int valid = validate_age(person_age);
    print(valid);
} catch (Exception e) {
    print("Validation failed");
}
```

**Generated Code:**
```
1: validate_age:
2: t1 = age < 0
3: ifz t1 goto L1
4: None = throw "Age cannot be negative"
5: goto L2
6: L1:
7: return 1
8: L2:
9: L3:
10: person_age = 25
11: arg0 = person_age
12: t2 = validate_age call 1
13: valid = t2
14: print valid
15: goto L5
16: L6:
17: None = Exception catch e
18: print "Validation failed"
19: goto L5
20: L5:
```

## 📚 Documentation

### Included Documentation

- **README.md** (this file) - Overview and usage guide
- **SYNTAX.md** - Complete syntax reference for all language features
- **COMPLETE_GUIDE.md** - Comprehensive implementation details
- **PROJECT_SUMMARY.md** - Project overview and statistics
- **NAVIGATION.md** - Learning path and references
- **QUICKSTART.py** - Interactive tutorial (run: `python QUICKSTART.py`)

### Code Documentation

All source files include:
- Module docstrings explaining purpose
- Function docstrings with parameters and returns
- Inline comments for complex logic
- Type hints for clarity

## ðŸŽ“ Learning Resources

### For Students

This compiler is perfect for learning:

1. **Lexical Analysis**
   - Token recognition
   - Pattern matching
   - State machines

2. **Parsing**
   - Recursive descent parsing
   - Operator precedence
   - AST construction

3. **Semantic Analysis**
   - Type systems
   - Symbol tables
   - Scope management

4. **Code Generation**
   - AST traversal
   - Intermediate representations
   - Control flow translation

### Recommended Learning Path

1. **Week 1:** Read PROJECT_SUMMARY.md, run QUICKSTART.py
2. **Week 2:** Study lexer.py, understand tokenization
3. **Week 3:** Study parser.py, understand AST building
4. **Week 4:** Study semantic_analyzer.py, understand type checking
5. **Week 5:** Study codegen.py, understand code generation
6. **Week 6:** Create and compile your own programs

### Suggested Exercises

1. **Extend the lexer** - Add new operators or token types
2. **Add error recovery** - Improve parser error handling
3. **Type inference** - Enhance type system
4. **Optimization** - Add constant folding to codegen
5. **New features** - Add arrays, classes, or other constructs

## ðŸ§ª Testing

### Run All Tests

```bash
python test_runner.py
```

This runs 8 comprehensive examples covering all language features.

### Test Results

| Example | Feature | Status |
|---------|---------|--------|
| example1 | Arithmetic | ✓ Pass |
| example2 | If-Else | ✓ Pass |
| example3 | While Loop | ✓ Pass |
| example4 | For Loop | ✓ Pass |
| example5 | Functions | ✓ Pass |
| example6 | Python-style | ✓ Pass |
| example7 | Floats | ✓ Pass |
| example8 | Expressions | ✓ Pass |
| example9 | Try-Catch | ✓ Pass |
| example10 | Imports | ✓ Pass |
| example11 | Throw | ✓ Pass |

**Overall: 11/11 passed (100% success rate)**

## ðŸ”§ For Developers

### Project Statistics

- **Core Code:** 1,540 lines
- **Tests:** 8 examples
- **Documentation:** 1,100+ lines
- **Total:** 2,640+ lines
- **Dependencies:** 0 (Python stdlib only)

### Code Quality

- âœ“ Type hints throughout
- âœ“ Comprehensive docstrings
- âœ“ Clean error handling
- âœ“ Modular architecture
- âœ“ No external dependencies

### Contributing

To extend this compiler:

1. **Add a feature** - Modify appropriate phase
2. **Test it** - Add example program
3. **Document it** - Update relevant files
4. **Run tests** - Ensure all examples still pass

## ðŸ“ License

This project is provided as-is for educational purposes.

## ðŸ¤ Support

### Getting Help

1. Check the **COMPLETE_GUIDE.md** for detailed explanations
2. Review **examples/** for working programs
3. Run **QUICKSTART.py** for interactive tutorial
4. Study source code with comments

### Common Issues

| Issue | Solution |
|-------|----------|
| "Undefined variable" | Check variable is declared |
| "Type mismatch" | Verify type compatibility |
| "Unexpected token" | Check syntax with semicolons |
| GUI not opening | Ensure tkinter is available |

## ðŸŽ‰ Quick Examples

### Simple Calculation

```pyava
int a = 10;
int b = 5;
print(a + b);  // 15
print(a * b);  // 50
```

### Countdown

```pyava
int n = 5;
while (n > 0) {
    print(n);
    n = n - 1;
}
```

### Function

```pyava
def square(x) {
    return x * x;
}
print(square(5));
```

### Type Inference

```pyava
x = 10;        // inferred as int
y = 3.14;      // inferred as float
z = x + y;     // float
print(z);
```

---

## 🚀 Next Steps

1. **Learn the syntax**: Read [SYNTAX.md](SYNTAX.md) for complete language reference
2. **Run the GUI**: `python gui.py`
3. **Try an example**: Load from Examples dropdown
4. **Write your own code**: Clear and start typing
5. **Compile**: Press Ctrl+Enter
6. **Learn more**: Read [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)

**Happy coding with pyava!**

