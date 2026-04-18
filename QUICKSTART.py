#!/usr/bin/env python3
"""
pyava Compiler Quick Start Guide
Run this script to get started with the compiler
"""

import os
import sys
from pathlib import Path


def print_header(text):
    """Print a formatted header"""
    width = 70
    print("\n" + "=" * width)
    print(text.center(width))
    print("=" * width)


def print_section(text):
    """Print a formatted section"""
    print(f"\n--- {text} ---\n")


def show_file_structure():
    """Show the project file structure"""
    print_section("Project Structure")
    
    structure = """
pyava-compiler/
|-- Compiler Core
|   |-- token_definitions.py      (Token types and keywords)
|   |-- lexer.py                  (Lexical analyzer)
|   |-- ast_nodes.py              (AST node definitions)
|   |-- parser.py                 (Parser - recursive descent)
|   |-- semantic_analyzer.py      (Type checking)
|   |-- codegen.py                (Code generator)
|   +-- compiler.py               (Main compiler orchestrator)
|
|-- Testing & Examples
|   |-- test_runner.py            (Run all test cases)
|   +-- examples/                 (Sample pyava programs)
|       |-- example1_arithmetic.pjava
|       |-- example2_ifelse.pjava
|       |-- example3_while.pjava
|       |-- example4_for.pjava
|       |-- example5_function.pjava
|       |-- example6_python_style.pjava
|       |-- example7_floats.pjava
|       +-- example8_expressions.pjava
|
+-- Documentation
    +-- README.md                 (Full documentation)
"""
    print(structure)


def show_compilation_phases():
    """Show the four compilation phases"""
    print_section("Compilation Phases")
    
    phases = """
1. LEXICAL ANALYSIS (Tokenizer)
   Input:   Source code (text)
   Output:  Stream of tokens
   File:    lexer.py
   
   Example:
   Input:  int a = 5;
   Output: [INT, IDENTIFIER('a'), ASSIGN, NUMBER(5), SEMICOLON]

2. PARSING (Syntax Analysis)
   Input:   Token stream
   Output:  Abstract Syntax Tree (AST)
   File:    parser.py
   
   Creates a tree structure representing the program

3. SEMANTIC ANALYSIS (Type Checking)
   Input:   AST
   Output:  Validated AST with symbol tables
   File:    semantic_analyzer.py
   
   - Verifies variable declarations
   - Checks type compatibility
   - Validates function calls
   - Builds symbol tables

4. CODE GENERATION
   Input:   Validated AST
   Output:  Intermediate code (3-address code)
   File:    codegen.py
   
   Example output:
   1: a = 5
   2: t1 = a + 3
   3: print t1
"""
    print(phases)


def show_quick_usage():
    """Show quick usage examples"""
    print_section("Quick Usage")
    
    usage = """
1. Run all test cases:
   $ python test_runner.py

2. Compile a single file:
   $ python compiler.py examples/example1_arithmetic.pjava -v

3. Compile and save output:
   $ python compiler.py input.pjava -o output.icode

4. Interactive mode:
   $ python test_runner.py -i
   Then type your pyava code and press Ctrl+D to compile

5. From Python code:
   from compiler import PyavaCompiler
   
   compiler = PyavaCompiler(verbose=True)
   result = compiler.compile("int x = 10; print(x);")
   print(result.intermediate_code)
"""
    print(usage)


def show_language_features():
    """Show pyava language features"""
    print_section("pyava Language Features")
    
    features = """
VARIABLES:
  int a = 5;           // Java-style typed
  x = 10;              // Python-style untyped

OPERATORS:
  Arithmetic: + - * / %
  Comparison: == != < <= > >=
  Assignment: =

CONTROL STRUCTURES:
  if (x > 5) { ... } else { ... }
  while (x < 10) { ... }
  for (init; cond; update) { ... }

FUNCTIONS:
  def add(a, b) {
      return a + b;
  }

BUILT-IN:
  print(value);        // Print output

DATA TYPES:
  int, float, string, untyped (inferred)
"""
    print(features)


def show_language_features():
    """Show pyava language features"""
    print_section("pyava Language Features")
    
    features = """
VARIABLES:
  int a = 5;           // Java-style typed
  x = 10;              // Python-style untyped

OPERATORS:
  Arithmetic: + - * / %
  Comparison: == != < <= > >=
  Assignment: =

CONTROL STRUCTURES:
  if (x > 5) { ... } else { ... }
  while (x < 10) { ... }
  for (init; cond; update) { ... }

FUNCTIONS:
  def add(a, b) {
      return a + b;
  }

BUILT-IN:
  print(value);        // Print output

DATA TYPES:
  int, float, string, untyped (inferred)
"""
    print(features)


def show_example():
    """Show a simple example"""
    print_section("Simple Example")
    
    example = """pyava Source Code:
====================
int a = 5;
int b = 3;
int sum = a + b;
print(sum);


Compilation Process:
====================
[LEXER]        -> Tokenize source
[PARSER]       -> Build AST
[SEMANTIC]     -> Type checking
[CODEGEN]      -> Generate intermediate code


Intermediate Code Output:
====================
1: a = 5
2: b = 3
3: t1 = a + b
4: sum = t1
5: print sum


Key Concepts:
=============
* t1, t2, etc. are temporary variables
* Operators are normalized to binary form
* Statements are separated into basic blocks
* Labels (L1, L2) mark control flow points
"""
    print(example)


def show_quick_usage():
    """Show quick usage examples"""
    print_section("Quick Usage")
    
    usage = """
1. Run all test cases:
   $ python test_runner.py

2. Compile a single file:
   $ python compiler.py examples/example1_arithmetic.pjava -v

3. Compile and save output:
   $ python compiler.py input.pjava -o output.icode

4. Interactive mode:
   $ python test_runner.py -i
   Then type your pyava code and press Ctrl+D to compile

5. From Python code:
   from compiler import PyavaCompiler
   
   compiler = PyavaCompiler(verbose=True)
   result = compiler.compile("int x = 10; print(x);")
   print(result.intermediate_code)
"""
    print(usage)


def show_learning_outcomes():
    """Show what you learn from this compiler"""
    print_section("Learning Outcomes")
    
    outcomes = """
This compiler implements core compiler concepts:

1. LEXICAL ANALYSIS
   - Finite automata modeling
   - Token recognition
   - Handling comments and strings
   - Tracking line/column positions

2. PARSING
   - Recursive descent parsing
   - Operator precedence climbing
   - Building abstract syntax trees
   - Error recovery

3. SEMANTIC ANALYSIS
   - Symbol table management
   - Scope tracking
   - Type checking and inference
   - Type compatibility rules

4. CODE GENERATION
   - AST traversal
   - Temporaries generation
   - Control flow translation
   - Intermediate representation

All necessary for real-world compilers!
"""
    print(outcomes)


def run_demo():
    """Run a simple demo"""
    print_section("Running Demo")
    
    print("Let's compile example1_arithmetic.pjava...\n")
    
    try:
        from compiler import PyavaCompiler
        
        # Read example file
        example_path = Path(__file__).parent / 'examples' / 'example1_arithmetic.pjava'
        
        if not example_path.exists():
            print(f"Error: {example_path} not found")
            return
        
        with open(example_path) as f:
            source_code = f.read()
        
        # Show source
        print("SOURCE CODE:")
        print("=" * 50)
        print(source_code)
        
        # Compile
        compiler = PyavaCompiler(verbose=False)
        result = compiler.compile(source_code)
        
        if result.success:
            print("\nCOMPILATION: SUCCESS")
            print("=" * 50)
            print("\nINTERMEDIATE CODE:")
            print("=" * 50)
            for i, instr in enumerate(result.intermediate_code, 1):
                print(f"{i:2d}: {str(instr)}")
        else:
            print("\nCOMPILATION: FAILED")
            for error in result.errors:
                print(f"  ERROR: {error}")
    
    except ImportError as e:
        print(f"Error: Could not import compiler: {e}")


def main():
    """Main entry point"""
    os.chdir(Path(__file__).parent)
    
    print_header("pyava Compiler - Quick Start Guide")
    
    show_file_structure()
    show_compilation_phases()
    show_language_features()
    show_example()
    show_quick_usage()
    show_learning_outcomes()
    run_demo()
    
    print_header("Getting Started")
    print("""
To get started:

1. Review the project structure above
2. Run all examples: python test_runner.py
3. Read README.md for detailed documentation
4. Explore the source code:
   - Start with: lexer.py (understand tokens)
   - Then: parser.py (understand AST)
   - Then: semantic_analyzer.py (understand types)
   - Finally: codegen.py (understand code generation)

Good luck with your compiler learning journey!
""")


if __name__ == '__main__':
    main()

