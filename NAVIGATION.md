# pyava Compiler - Navigation Guide

## Quick Links

### Getting Started
1. **Read First**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Overview of what's been built
2. **Run Demo**: `python QUICKSTART.py` - Interactive quick start guide
3. **Run Tests**: `python test_runner.py` - Execute all 8 test cases
4. **Full Docs**: [README.md](README.md) - Complete language and compiler documentation

## Compiler Architecture

### Phase 1: Lexical Analysis
- **File**: [lexer.py](lexer.py)
- **Token Definitions**: [token_definitions.py](token_definitions.py)
- **Purpose**: Convert source code into tokens
- **You'll learn**: How tokenizers work, pattern matching, state machines
- **Start here for**: Understanding how text becomes tokens

### Phase 2: Parsing
- **File**: [parser.py](parser.py)
- **AST Definitions**: [ast_nodes.py](ast_nodes.py)
- **Purpose**: Build Abstract Syntax Tree from tokens
- **You'll learn**: Recursive descent parsing, operator precedence, grammar rules
- **Start here for**: Understanding how syntax is analyzed

### Phase 3: Semantic Analysis
- **File**: [semantic_analyzer.py](semantic_analyzer.py)
- **Purpose**: Type checking and semantic validation
- **You'll learn**: Type systems, symbol tables, scope management, type inference
- **Start here for**: Understanding type safety and semantic rules

### Phase 4: Code Generation
- **File**: [codegen.py](codegen.py)
- **Purpose**: Generate 3-address intermediate code
- **You'll learn**: Code generation, IR design, control flow translation
- **Start here for**: Understanding intermediate representations

### Main Compiler
- **File**: [compiler.py](compiler.py)
- **Purpose**: Orchestrates all compilation phases
- **You'll learn**: How compiler phases fit together

## Examples

All examples are in [examples/](examples/) directory and compile successfully.

| File | Features Demonstrated | Complexity |
|------|----------------------|------------|
| [example1_arithmetic.pjava](examples/example1_arithmetic.pjava) | Variables, expressions, print | Beginner |
| [example2_ifelse.pjava](examples/example2_ifelse.pjava) | Conditional statements | Beginner |
| [example3_while.pjava](examples/example3_while.pjava) | While loops, control flow | Beginner |
| [example4_for.pjava](examples/example4_for.pjava) | For loops, init/condition/update | Intermediate |
| [example5_function.pjava](examples/example5_function.pjava) | Function definitions, calls | Intermediate |
| [example6_python_style.pjava](examples/example6_python_style.pjava) | Python-style untyped variables | Intermediate |
| [example7_floats.pjava](examples/example7_floats.pjava) | Float arithmetic, type compatibility | Intermediate |
| [example8_expressions.pjava](examples/example8_expressions.pjava) | Complex expressions, precedence | Advanced |

## Running the Compiler

### Run All Tests
```bash
python test_runner.py
```
Output: Compiles all 8 examples with detailed intermediate code

### Interactive Testing
```bash
python test_runner.py -i
```
Type pyava code, press Ctrl+D to compile

### Compile Single File
```bash
python compiler.py examples/example1_arithmetic.pjava -v
```
With `-v` flag for verbose output

### Save Output
```bash
python compiler.py input.pjava -o output.icode
```

## Understanding the Code

### Recommended Learning Path

**Week 1: Basics**
1. Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
2. Run `python QUICKSTART.py`
3. Read [token_definitions.py](token_definitions.py) - understand token types
4. Run `python test_runner.py` - see tokens in output

**Week 2: Tokenization**
1. Study `lexer.py` - how text becomes tokens
2. Try modifying lexer to add new token types
3. Create a simple pyava file and trace tokenization

**Week 3: Parsing**
1. Study `parser.py` - recursive descent parsing
2. Understand `ast_nodes.py` - AST structure
3. Trace through example2_ifelse.pjava compilation
4. Understand operator precedence in `parse_additive`, `parse_multiplicative`

**Week 4: Semantic Analysis**
1. Study `semantic_analyzer.py` - type checking
2. Understand symbol tables and scoping
3. Try writing a pyava program with type errors
4. See how semantic analysis catches them

**Week 5: Code Generation**
1. Study `codegen.py` - 3-address code generation
2. Understand label and temporary generation
3. Trace complex example8_expressions.pjava
4. Understand control flow (labels, gotos)

**Week 6: Integration**
1. Study `compiler.py` - orchestration
2. Add debug output to see all phases
3. Create new test files
4. Experiment with language extensions

## Key Concepts

### 3-Address Code Format
```
result = operand1 operator operand2
```

Examples:
```
t1 = a + b          # Binary operation
t2 = t1 * c         # With temporary
print t2            # Print statement
if x goto L1        # Conditional jump
L1:                 # Label
```

### Symbol Table
Tracks variables and functions with:
- **name** - Variable or function name
- **type** - Data type (int, float, string, or None)
- **kind** - 'variable' or 'function'
- **scope** - Current scope context

### AST (Abstract Syntax Tree)
Represents program structure:
- Expressions: literals, identifiers, operators
- Statements: declarations, assignments, control flow
- Blocks: groups of statements
- Functions: declarations with parameters and body

## Extension Ideas

### Easy
- Add support for `&&` and `||` operators
- Add single-line string concatenation with `+`
- Add `!=` operator support (already partially there)

### Medium
- Add array/list support with `[]` syntax
- Add proper boolean type
- Add more built-in functions (length, type, etc.)

### Hard
- Add class definitions and objects
- Implement garbage collection
- Generate assembly code
- Add optimization passes

## File Size Reference

```
lexer.py                    280 lines
parser.py                   320 lines
semantic_analyzer.py        280 lines
codegen.py                  280 lines
ast_nodes.py                130 lines
token_definitions.py        100 lines
compiler.py                 150 lines
test_runner.py              100 lines
README.md                   450 lines
PROJECT_SUMMARY.md          250 lines
QUICKSTART.py               320 lines
â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
Total                     2,640 lines
```

## Testing & Validation

All code has been tested with:
- âœ“ Lexical analysis of all 8 examples
- âœ“ Parsing of all 8 examples
- âœ“ Semantic analysis validation
- âœ“ Code generation for all 8 examples
- âœ“ 100% test pass rate

## Debugging Tips

### Add Print Statements
```python
print(f"Token: {token}")  # In lexer
print(f"AST: {ast}")      # In parser
print(f"Symbol: {symbol}") # In semantic analyzer
```

### Enable Verbose Mode
```bash
python compiler.py input.pjava -v
```

### Step Through Examples
1. Start with example1_arithmetic.pjava (simplest)
2. Progress through examples in order
3. Create variations to test edge cases

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Undefined variable" | Check declaration scope |
| "Type mismatch" | Verify type compatibility rules |
| "Unexpected token" | Check syntax in pyava file |
| Infinite loop in lexer | Check escape sequence handling |

## References

### Compiler Design Concepts
- Lexical analysis / Tokenization
- Recursive descent parsing
- Operator precedence / Associativity
- Symbol tables / Scope management
- Type systems / Type checking
- Intermediate code representation
- AST (Abstract Syntax Tree)

### Related Languages/Tools
- Python - Syntax inspiration
- Java - Type system inspiration
- Lex/Flex - Lexical analysis tools
- Yacc/Bison - Parser generators
- LLVM - Intermediate code inspiration

## Next Steps

1. **Run everything**: `python test_runner.py`
2. **Understand it**: Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
3. **Explore**: Read source files starting with [lexer.py](lexer.py)
4. **Modify**: Add new features or fix bugs
5. **Learn**: Use as study material for compiler design

---

**Happy compiling!** You now have a fully functional compiler to learn from and extend.

